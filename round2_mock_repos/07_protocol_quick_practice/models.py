from dataclasses import dataclass, field
from enum import Enum
from typing import Protocol


class ReaderErrorCode(str, Enum):
    READ_FAILED = "read_failed"


@dataclass(frozen=True)
class RawProduct:
    id: str | None
    name: str | None
    gwp: float | None
    verified: bool


class ProductReader(Protocol):
    source_name: str

    def read(self) -> list[RawProduct]:
        ...


@dataclass(frozen=True)
class ProductSummary:
    source_name: str
    product_id: str
    name: str
    gwp: float


@dataclass(frozen=True)
class ReaderError:
    source_name: str
    code: ReaderErrorCode
    message: str


@dataclass(frozen=True)
class ProductSummaryResult:
    products: list[ProductSummary] = field(default_factory=list)
    errors: list[ReaderError] = field(default_factory=list)
    skipped_count: int = 0
