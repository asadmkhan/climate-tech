from datetime import date

from models import (
    AlternativeBlocker,
    AlternativeFilters,
    AlternativeSearchResult,
    AlternativeWarning,
    ComparableAlternative,
    ProductRecord,
    RejectedCandidate,
    SearchError,
    SearchErrorCode,
)


REFERENCE_DATE = date(2026, 5, 5)

BASE_PRODUCT = ProductRecord(
    id="base-001",
    name="Base Ready-Mix Concrete",
    manufacturer="Base Materials",
    category="concrete",
    intended_use="structural concrete",
    declared_unit="m3",
    gwp=100.0,
    valid_until=date(2028, 12, 31),
    reference_year=2024,
    region="DE",
    pcr="PCR-CONCRETE-2021",
    stages=frozenset({"A1-A3", "A4"}),
    verified=True,
)

ALT_PERFECT = ProductRecord(
    id="alt-001",
    name="Regional Concrete A",
    manufacturer="Alpha Cement",
    category=" Concrete ",
    intended_use="Structural Concrete",
    declared_unit=" M3 ",
    gwp=110.0,
    valid_until=date(2028, 6, 30),
    reference_year=2023,
    region="DE",
    pcr="PCR-CONCRETE-2021",
    stages=frozenset({"A1-A3", "A4"}),
    verified=True,
)

ALT_WARNINGS = ProductRecord(
    id="alt-002",
    name="EU Concrete Different PCR",
    manufacturer="Beta Materials",
    category="concrete",
    intended_use="structural concrete",
    declared_unit="m3",
    gwp=140.0,
    valid_until=date(2027, 1, 1),
    reference_year=2017,
    region="EU",
    pcr="PCR-CONCRETE-2018",
    stages=frozenset({"A1-A3", "A4", "A5"}),
    verified=True,
)

ALT_CATEGORY_MISMATCH = ProductRecord(
    id="alt-003",
    name="Insulation Board",
    manufacturer="Gamma Insulation",
    category="insulation",
    intended_use="thermal insulation",
    declared_unit="m2",
    gwp=25.0,
    valid_until=date(2029, 1, 1),
    reference_year=2024,
    region="DE",
    pcr="PCR-INSULATION-2022",
    stages=frozenset({"A1-A3"}),
    verified=True,
)

ALT_UNIT_MISMATCH = ProductRecord(
    id="alt-004",
    name="Concrete Per Square Meter",
    manufacturer="Delta Concrete",
    category="concrete",
    intended_use="structural concrete",
    declared_unit="m2",
    gwp=90.0,
    valid_until=date(2028, 1, 1),
    reference_year=2024,
    region="DE",
    pcr="PCR-CONCRETE-2021",
    stages=frozenset({"A1-A3"}),
    verified=True,
)

ALT_EXPIRED = ProductRecord(
    id="alt-005",
    name="Expired Concrete",
    manufacturer="Old Mix GmbH",
    category="concrete",
    intended_use="structural concrete",
    declared_unit="m3",
    gwp=95.0,
    valid_until=date(2026, 5, 4),
    reference_year=2023,
    region="DE",
    pcr="PCR-CONCRETE-2021",
    stages=frozenset({"A1-A3"}),
    verified=True,
)

ALT_MISSING_GWP = ProductRecord(
    id="alt-006",
    name="Concrete Missing GWP",
    manufacturer="No Data AG",
    category="concrete",
    intended_use="structural concrete",
    declared_unit="m3",
    gwp=None,
    valid_until=date(2028, 1, 1),
    reference_year=2024,
    region="DE",
    pcr="PCR-CONCRETE-2021",
    stages=frozenset({"A1-A3"}),
    verified=True,
)

ALT_MISSING_STAGE = ProductRecord(
    id="alt-007",
    name="Concrete Without A1-A3",
    manufacturer="Stage Gap Ltd",
    category="concrete",
    intended_use="structural concrete",
    declared_unit="m3",
    gwp=105.0,
    valid_until=date(2028, 1, 1),
    reference_year=2024,
    region="DE",
    pcr="PCR-CONCRETE-2021",
    stages=frozenset({"A4"}),
    verified=True,
)

ALT_UNVERIFIED = ProductRecord(
    id="alt-008",
    name="Unverified Concrete",
    manufacturer="Preview Products",
    category="concrete",
    intended_use="structural concrete",
    declared_unit="m3",
    gwp=105.0,
    valid_until=date(2028, 1, 1),
    reference_year=2024,
    region="DE",
    pcr="PCR-CONCRETE-2021",
    stages=frozenset({"A1-A3", "A4"}),
    verified=False,
)

CATALOG = [
    BASE_PRODUCT,
    ALT_PERFECT,
    ALT_WARNINGS,
    ALT_CATEGORY_MISMATCH,
    ALT_UNIT_MISMATCH,
    ALT_EXPIRED,
    ALT_MISSING_GWP,
    ALT_MISSING_STAGE,
    ALT_UNVERIFIED,
]

EXPECTED_DEFAULT_RESULT = AlternativeSearchResult(
    base_product_id="base-001",
    alternatives=[
        ComparableAlternative(
            product_id="alt-001",
            name="Regional Concrete A",
            manufacturer="Alpha Cement",
            gwp=110.0,
            score=99,
            warnings=[],
        ),
        ComparableAlternative(
            product_id="alt-002",
            name="EU Concrete Different PCR",
            manufacturer="Beta Materials",
            gwp=140.0,
            score=66,
            warnings=[
                AlternativeWarning.DIFFERENT_REGION,
                AlternativeWarning.DIFFERENT_PCR,
                AlternativeWarning.OLD_REFERENCE_YEAR,
                AlternativeWarning.STAGE_SCOPE_DIFFERS,
            ],
        ),
    ],
    rejected=[
        RejectedCandidate(
            product_id="alt-003",
            name="Insulation Board",
            blockers=[
                AlternativeBlocker.CATEGORY_MISMATCH,
                AlternativeBlocker.INTENDED_USE_MISMATCH,
                AlternativeBlocker.DECLARED_UNIT_INCOMPATIBLE,
            ],
        ),
        RejectedCandidate(
            product_id="alt-004",
            name="Concrete Per Square Meter",
            blockers=[AlternativeBlocker.DECLARED_UNIT_INCOMPATIBLE],
        ),
        RejectedCandidate(
            product_id="alt-005",
            name="Expired Concrete",
            blockers=[AlternativeBlocker.EXPIRED_EPD],
        ),
        RejectedCandidate(
            product_id="alt-006",
            name="Concrete Missing GWP",
            blockers=[AlternativeBlocker.MISSING_GWP],
        ),
        RejectedCandidate(
            product_id="alt-007",
            name="Concrete Without A1-A3",
            blockers=[AlternativeBlocker.MISSING_REQUIRED_STAGE],
        ),
        RejectedCandidate(
            product_id="alt-008",
            name="Unverified Concrete",
            blockers=[AlternativeBlocker.UNVERIFIED_PRODUCT],
        ),
    ],
    errors=[],
)

EXPECTED_INCLUDE_UNVERIFIED_RESULT = AlternativeSearchResult(
    base_product_id="base-001",
    alternatives=[
        ComparableAlternative(
            product_id="alt-008",
            name="Unverified Concrete",
            manufacturer="Preview Products",
            gwp=105.0,
            score=85,
            warnings=[AlternativeWarning.UNVERIFIED_PRODUCT],
        )
    ],
    rejected=[],
    errors=[],
)

EXPECTED_BASE_MISSING_RESULT = AlternativeSearchResult(
    base_product_id="missing-base",
    alternatives=[],
    rejected=[],
    errors=[
        SearchError(
            code=SearchErrorCode.BASE_PRODUCT_NOT_FOUND,
            message="Base product was not found.",
        )
    ],
)

CASES: list[
    tuple[
        str,
        str,
        list[ProductRecord],
        AlternativeFilters,
        date,
        AlternativeSearchResult,
    ]
] = [
    (
        "mixed catalog returns sorted alternatives and rejected candidates",
        "base-001",
        CATALOG,
        AlternativeFilters(),
        REFERENCE_DATE,
        EXPECTED_DEFAULT_RESULT,
    ),
    (
        "include unverified allows unverified candidates with warning",
        "base-001",
        [BASE_PRODUCT, ALT_UNVERIFIED],
        AlternativeFilters(include_unverified=True),
        REFERENCE_DATE,
        EXPECTED_INCLUDE_UNVERIFIED_RESULT,
    ),
    (
        "missing base product returns search error",
        "missing-base",
        CATALOG,
        AlternativeFilters(),
        REFERENCE_DATE,
        EXPECTED_BASE_MISSING_RESULT,
    ),
]
