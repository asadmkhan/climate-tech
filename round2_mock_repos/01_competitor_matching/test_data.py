from datetime import date

from models import MatchResult, MatchWarning, Product


REFERENCE_DATE = date(2026, 5, 4)

BASE_PRODUCT = Product(
    id="base-001",
    name="Portland Cement CEM I",
    manufacturer="Base Materials GmbH",
    category="cement",
    intended_use="structural concrete",
    declared_unit="kg",
    gwp=100.0,
    region="DE",
    reference_year=2024,
    pcr="EN 15804+A2",
    valid_until=date(2030, 1, 1),
)

COMPETITOR_SAME = Product(
    id="cand-001",
    name="Cement Alpha",
    manufacturer="Alpha Materials",
    category="cement",
    intended_use="structural concrete",
    declared_unit="kg",
    gwp=90.0,
    region="DE",
    reference_year=2024,
    pcr="EN 15804+A2",
    valid_until=date(2030, 1, 1),
)

COMPETITOR_GRAMS = Product(
    id="cand-002",
    name="Cement Beta",
    manufacturer="Beta Materials",
    category="cement",
    intended_use="structural concrete",
    declared_unit="g",
    gwp=95.0,
    region="DE",
    reference_year=2024,
    pcr="EN 15804+A2",
    valid_until=date(2030, 1, 1),
)

COMPETITOR_WITH_WARNINGS = Product(
    id="cand-003",
    name="Cement Gamma",
    manufacturer="Gamma Materials",
    category="cement",
    intended_use="structural concrete",
    declared_unit="kg",
    gwp=130.0,
    region="FR",
    reference_year=2018,
    pcr="EN 15804+A1",
    valid_until=date(2029, 1, 1),
)

DIFFERENT_CATEGORY = Product(
    id="cand-004",
    name="Facade Board A",
    manufacturer="BoardCo",
    category="facade board",
    intended_use="facade cladding",
    declared_unit="m2",
    gwp=80.0,
    region="DE",
    reference_year=2024,
    pcr="EN 15804+A2",
    valid_until=date(2030, 1, 1),
)

DIFFERENT_USE = Product(
    id="cand-005",
    name="Cement Decorative",
    manufacturer="Decor Materials",
    category="cement",
    intended_use="decorative finish",
    declared_unit="kg",
    gwp=75.0,
    region="DE",
    reference_year=2024,
    pcr="EN 15804+A2",
    valid_until=date(2030, 1, 1),
)

INCOMPATIBLE_UNIT = Product(
    id="cand-006",
    name="Cement Area Dataset",
    manufacturer="Area Materials",
    category="cement",
    intended_use="structural concrete",
    declared_unit="m2",
    gwp=60.0,
    region="DE",
    reference_year=2024,
    pcr="EN 15804+A2",
    valid_until=date(2030, 1, 1),
)

EXPIRED = Product(
    id="cand-007",
    name="Expired Cement",
    manufacturer="Old Materials",
    category="cement",
    intended_use="structural concrete",
    declared_unit="kg",
    gwp=50.0,
    region="DE",
    reference_year=2024,
    pcr="EN 15804+A2",
    valid_until=date(2026, 5, 2),
)

VALID_TODAY = Product(
    id="cand-008",
    name="Valid Today Cement",
    manufacturer="Today Materials",
    category="cement",
    intended_use="structural concrete",
    declared_unit="kg",
    gwp=110.0,
    region="DE",
    reference_year=2024,
    pcr="EN 15804+A2",
    valid_until=REFERENCE_DATE,
)

MISSING_GWP = Product(
    id="cand-009",
    name="Missing GWP Cement",
    manufacturer="Missing Data GmbH",
    category="cement",
    intended_use="structural concrete",
    declared_unit="kg",
    gwp=None,
    region="DE",
    reference_year=2024,
    pcr="EN 15804+A2",
    valid_until=date(2030, 1, 1),
)

UNKNOWN_UNIT = Product(
    id="cand-011",
    name="Unknown Unit Cement",
    manufacturer="Unknown Materials",
    category="cement",
    intended_use="structural concrete",
    declared_unit="lb",
    gwp=100.0,
    region="DE",
    reference_year=2024,
    pcr="EN 15804+A2",
    valid_until=date(2030, 1, 1),
)

FUTURE_REFERENCE_YEAR = Product(
    id="cand-010",
    name="Future Cement",
    manufacturer="Future Materials",
    category="cement",
    intended_use="structural concrete",
    declared_unit="kg",
    gwp=100.0,
    region="DE",
    reference_year=2030,
    pcr="EN 15804+A2",
    valid_until=date(2031, 1, 1),
)

ALL_CANDIDATES = [
    COMPETITOR_SAME,
    COMPETITOR_GRAMS,
    COMPETITOR_WITH_WARNINGS,
    DIFFERENT_CATEGORY,
    DIFFERENT_USE,
    INCOMPATIBLE_UNIT,
    EXPIRED,
    VALID_TODAY,
    MISSING_GWP,
    FUTURE_REFERENCE_YEAR,
    UNKNOWN_UNIT,
]

EXPECTED_MATCHES = [
    MatchResult(product=COMPETITOR_GRAMS, score=100, warnings=[]),
    MatchResult(product=COMPETITOR_SAME, score=99, warnings=[]),
    MatchResult(product=VALID_TODAY, score=99, warnings=[]),
    MatchResult(
        product=FUTURE_REFERENCE_YEAR,
        score=85,
        warnings=[MatchWarning.OLD_REFERENCE_YEAR],
    ),
    MatchResult(
        product=COMPETITOR_WITH_WARNINGS,
        score=52,
        warnings=[
            MatchWarning.DIFFERENT_REGION,
            MatchWarning.OLD_REFERENCE_YEAR,
            MatchWarning.DIFFERENT_PCR,
        ],
    ),
]

CASES: list[tuple[str, Product, list[Product], date, list[MatchResult]]] = [
    (
        "mixed candidate list returns only valid comparable competitors sorted by score",
        BASE_PRODUCT,
        ALL_CANDIDATES,
        REFERENCE_DATE,
        EXPECTED_MATCHES,
    ),
    (
        "empty candidate list returns empty list",
        BASE_PRODUCT,
        [],
        REFERENCE_DATE,
        [],
    ),
    (
        "valid_until equal to reference date is still valid",
        BASE_PRODUCT,
        [VALID_TODAY],
        REFERENCE_DATE,
        [MatchResult(product=VALID_TODAY, score=99, warnings=[])],
    ),
    (
        "future reference year more than 5 years apart receives warning",
        BASE_PRODUCT,
        [FUTURE_REFERENCE_YEAR],
        REFERENCE_DATE,
        [
            MatchResult(
                product=FUTURE_REFERENCE_YEAR,
                score=85,
                warnings=[MatchWarning.OLD_REFERENCE_YEAR],
            )
        ],
    ),
    (
        "unknown candidate declared unit is excluded",
        BASE_PRODUCT,
        [UNKNOWN_UNIT],
        REFERENCE_DATE,
        [],
    ),
]
