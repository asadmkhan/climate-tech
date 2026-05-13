from dataclasses import dataclass, field
from datetime import date
from enum import Enum


class ComparabilityBlocker(str, Enum):
    CATEGORY_MISMATCH = "category_mismatch"
    INTENDED_USE_MISMATCH = "intended_use_mismatch"
    DECLARED_UNIT_INCOMPATIBLE = "declared_unit_incompatible"
    EXPIRED_EPD = "expired_epd"
    MISSING_GWP = "missing_gwp"
    MISSING_REQUIRED_STAGE = "missing_required_stage"


class ComparabilityWarning(str, Enum):
    DIFFERENT_REGION = "different_region"
    DIFFERENT_PCR = "different_pcr"
    OLD_REFERENCE_YEAR = "old_reference_year"
    STAGE_SCOPE_DIFFERS = "stage_scope_differs"


@dataclass(frozen=True)
class ProductEPD:
    id: str
    name: str
    category: str
    intended_use: str
    declared_unit: str
    gwp: float | None
    valid_until: date
    reference_year: int
    region: str
    pcr: str | None
    stages: frozenset[str] = field(default_factory=frozenset)


@dataclass(frozen=True)
class ComparabilityResult:
    candidate_id: str
    candidate_name: str
    is_comparable: bool
    score: int
    blockers: list[ComparabilityBlocker] = field(default_factory=list)
    warnings: list[ComparabilityWarning] = field(default_factory=list)
