from dataclasses import dataclass, field
from datetime import date
from enum import Enum


class AlternativeBlocker(str, Enum):
    CATEGORY_MISMATCH = "category_mismatch"
    INTENDED_USE_MISMATCH = "intended_use_mismatch"
    DECLARED_UNIT_INCOMPATIBLE = "declared_unit_incompatible"
    EXPIRED_EPD = "expired_epd"
    MISSING_GWP = "missing_gwp"
    MISSING_REQUIRED_STAGE = "missing_required_stage"
    UNVERIFIED_PRODUCT = "unverified_product"
    REGION_FILTER_MISMATCH = "region_filter_mismatch"
    EXCEEDS_MAX_GWP = "exceeds_max_gwp"


class AlternativeWarning(str, Enum):
    DIFFERENT_REGION = "different_region"
    DIFFERENT_PCR = "different_pcr"
    OLD_REFERENCE_YEAR = "old_reference_year"
    STAGE_SCOPE_DIFFERS = "stage_scope_differs"
    UNVERIFIED_PRODUCT = "unverified_product"


class SearchErrorCode(str, Enum):
    BASE_PRODUCT_NOT_FOUND = "base_product_not_found"


@dataclass(frozen=True)
class ProductRecord:
    id: str
    name: str
    manufacturer: str
    category: str
    intended_use: str
    declared_unit: str
    gwp: float | None
    valid_until: date
    reference_year: int
    region: str
    pcr: str | None
    stages: frozenset[str] = field(default_factory=frozenset)
    verified: bool = True


@dataclass(frozen=True)
class AlternativeFilters:
    region: str | None = None
    max_gwp: float | None = None
    include_unverified: bool = False
    limit: int = 10


@dataclass(frozen=True)
class ComparableAlternative:
    product_id: str
    name: str
    manufacturer: str
    gwp: float
    score: int
    warnings: list[AlternativeWarning] = field(default_factory=list)


@dataclass(frozen=True)
class RejectedCandidate:
    product_id: str
    name: str
    blockers: list[AlternativeBlocker] = field(default_factory=list)


@dataclass(frozen=True)
class SearchError:
    code: SearchErrorCode
    message: str


@dataclass(frozen=True)
class AlternativeSearchResult:
    base_product_id: str
    alternatives: list[ComparableAlternative] = field(default_factory=list)
    rejected: list[RejectedCandidate] = field(default_factory=list)
    errors: list[SearchError] = field(default_factory=list)
