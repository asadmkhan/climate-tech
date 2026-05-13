from dataclasses import dataclass, field
from enum import Enum
from typing import Protocol


class ProductWarning(str, Enum):
    UNKNOWN_UNIT = "unknown_unit"
    MISSING_SOURCE = "missing_source"


class ImportErrorCode(str, Enum):
    MISSING_REQUIRED_FIELD = "missing_required_field"
    INVALID_GWP = "invalid_gwp"


@dataclass(frozen=True)
class RawProductRecord:
    id: str | None
    name: str | None
    category: str | None
    declared_unit: str | None
    gwp: float | None
    source: str | None = None


class ProductReader(Protocol):
    def read(self) -> list[RawProductRecord]:
        ...


@dataclass(frozen=True)
class ImportedProduct:
    id: str
    name: str
    category: str
    declared_unit: str
    unit_group: str | None
    gwp: float
    source: str
    warnings: list[ProductWarning] = field(default_factory=list)


@dataclass(frozen=True)
class ImportErrorRecord:
    raw_id: str | None
    code: ImportErrorCode
    details: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class ImportResult:
    products: list[ImportedProduct] = field(default_factory=list)
    errors: list[ImportErrorRecord] = field(default_factory=list)
