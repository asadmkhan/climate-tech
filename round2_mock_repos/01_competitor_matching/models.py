from dataclasses import dataclass, field
from datetime import date
from enum import Enum


class MatchWarning(str, Enum):
    DIFFERENT_REGION = "different_region"
    OLD_REFERENCE_YEAR = "old_reference_year"
    DIFFERENT_PCR = "different_pcr"


@dataclass(frozen=True)
class Product:
    id: str
    name: str
    manufacturer: str
    category: str
    intended_use: str
    declared_unit: str
    gwp: float | None
    region: str
    reference_year: int
    pcr: str
    valid_until: date


@dataclass(frozen=True)
class MatchResult:
    product: Product
    score: int
    warnings: list[MatchWarning] = field(default_factory=list)

