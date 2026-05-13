from dataclasses import dataclass, field
from enum import Enum
from typing import Protocol


class UnitWarning(str, Enum):
    USED_FALLBACK = "used_fallback"
    EMPTY_RAW_UNIT = "empty_raw_unit"
    UNKNOWN_UNIT = "unknown_unit"


class UnitMapper(Protocol):
    def map(self, value: str) -> str | None:
        ...


@dataclass(frozen=True)
class RawUnitRecord:
    id: str
    source: str
    raw_unit: str | None
    fallback_unit: str | None = None


@dataclass(frozen=True)
class NormalizedUnitRecord:
    id: str
    source: str
    raw_unit: str | None
    normalized_unit: str | None
    unit_group: str | None
    warnings: list[UnitWarning] = field(default_factory=list)

