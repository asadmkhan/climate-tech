from models import (
    CategoryMatch,
    CategoryWarning,
    MappedProductCategory,
    RawProductCategory,
)


class FixtureCategoryMapper:
    DATABASE = {
        "ready-mix concrete": CategoryMatch("concrete", 0.96),
        "concrete / c30/37": CategoryMatch("concrete", 0.94),
        "cement": CategoryMatch("cement", 0.95),
        "masonry mortar": CategoryMatch("mortar", 0.9),
        "thermal insulation board": CategoryMatch("insulation", 0.93),
        "mineral wool": CategoryMatch("insulation", 0.91),
        "gypsum plasterboard": CategoryMatch("gypsum_board", 0.92),
        "rebar steel": CategoryMatch("steel", 0.97),
        "aluminium profile": CategoryMatch("aluminum", 0.94),
        "timber beam": CategoryMatch("timber", 0.9),
        "clt panel": CategoryMatch("clt", 0.95),
        "interior wall paint": CategoryMatch("paint", 0.89),
        "construction adhesive": CategoryMatch("adhesive", 0.88),
        "building material": CategoryMatch("concrete", 0.62),
        "provider-special-category": CategoryMatch("experimental_panel", 0.82),
    }

    def map(self, value: str) -> CategoryMatch | None:
        return self.DATABASE.get(value.strip().lower())


MAPPER = FixtureCategoryMapper()

MIXED_PRODUCTS = [
    RawProductCategory(
        id="p-001",
        source="provider-a",
        product_name="C30/37 Ready Mix",
        raw_category=" Ready-mix concrete ",
    ),
    RawProductCategory(
        id="p-002",
        source="provider-a",
        product_name="External Insulation Board",
        raw_category="thermal insulation board",
    ),
    RawProductCategory(
        id="p-003",
        source="provider-b",
        product_name="Steel Rebar 12mm",
        raw_category="rebar steel",
    ),
    RawProductCategory(
        id="p-004",
        source="provider-c",
        product_name="Generic Product",
        raw_category="unknown provider label",
        fallback_category="gypsum plasterboard",
    ),
    RawProductCategory(
        id="p-005",
        source="provider-c",
        product_name="Missing Category With Fallback",
        raw_category=None,
        fallback_category="clt panel",
    ),
    RawProductCategory(
        id="p-006",
        source="provider-d",
        product_name="Blank Category",
        raw_category="   ",
    ),
    RawProductCategory(
        id="p-007",
        source="provider-e",
        product_name="Ambiguous Material",
        raw_category="building material",
    ),
    RawProductCategory(
        id="p-008",
        source="provider-f",
        product_name="Experimental Panel",
        raw_category="provider-special-category",
    ),
]

EXPECTED_MIXED_PRODUCTS = [
    MappedProductCategory(
        id="p-001",
        source="provider-a",
        product_name="C30/37 Ready Mix",
        raw_category=" Ready-mix concrete ",
        canonical_category="concrete",
        category_group="mineral",
        confidence=0.96,
        warnings=[],
    ),
    MappedProductCategory(
        id="p-002",
        source="provider-a",
        product_name="External Insulation Board",
        raw_category="thermal insulation board",
        canonical_category="insulation",
        category_group="envelope",
        confidence=0.93,
        warnings=[],
    ),
    MappedProductCategory(
        id="p-003",
        source="provider-b",
        product_name="Steel Rebar 12mm",
        raw_category="rebar steel",
        canonical_category="steel",
        category_group="metal",
        confidence=0.97,
        warnings=[],
    ),
    MappedProductCategory(
        id="p-004",
        source="provider-c",
        product_name="Generic Product",
        raw_category="unknown provider label",
        canonical_category="gypsum_board",
        category_group="envelope",
        confidence=0.92,
        warnings=[CategoryWarning.USED_FALLBACK],
    ),
    MappedProductCategory(
        id="p-005",
        source="provider-c",
        product_name="Missing Category With Fallback",
        raw_category=None,
        canonical_category="clt",
        category_group="bio_based",
        confidence=0.95,
        warnings=[CategoryWarning.EMPTY_CATEGORY, CategoryWarning.USED_FALLBACK],
    ),
    MappedProductCategory(
        id="p-006",
        source="provider-d",
        product_name="Blank Category",
        raw_category="   ",
        canonical_category=None,
        category_group=None,
        confidence=0.0,
        warnings=[CategoryWarning.EMPTY_CATEGORY, CategoryWarning.UNKNOWN_CATEGORY],
    ),
    MappedProductCategory(
        id="p-007",
        source="provider-e",
        product_name="Ambiguous Material",
        raw_category="building material",
        canonical_category="concrete",
        category_group="mineral",
        confidence=0.62,
        warnings=[CategoryWarning.LOW_CONFIDENCE],
    ),
    MappedProductCategory(
        id="p-008",
        source="provider-f",
        product_name="Experimental Panel",
        raw_category="provider-special-category",
        canonical_category="experimental_panel",
        category_group=None,
        confidence=0.82,
        warnings=[CategoryWarning.UNKNOWN_CATEGORY],
    ),
]

CASES: list[
    tuple[
        str,
        list[RawProductCategory],
        FixtureCategoryMapper,
        list[MappedProductCategory],
    ]
] = [
    (
        "mixed products are mapped with groups, confidence, and warnings",
        MIXED_PRODUCTS,
        MAPPER,
        EXPECTED_MIXED_PRODUCTS,
    ),
    (
        "empty input returns empty output",
        [],
        MAPPER,
        [],
    ),
    (
        "unknown category without fallback returns unknown warning",
        [
            RawProductCategory(
                id="p-unknown",
                source="provider-x",
                product_name="Unknown Product",
                raw_category="not in mapper",
            )
        ],
        MAPPER,
        [
            MappedProductCategory(
                id="p-unknown",
                source="provider-x",
                product_name="Unknown Product",
                raw_category="not in mapper",
                canonical_category=None,
                category_group=None,
                confidence=0.0,
                warnings=[CategoryWarning.UNKNOWN_CATEGORY],
            )
        ],
    ),
]
