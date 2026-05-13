from dataclasses import dataclass, field
from enum import Enum
from typing import Protocol


class CategoryWarning(str, Enum):
    USED_FALLBACK = "used_fallback"
    EMPTY_CATEGORY = "empty_category"
    UNKNOWN_CATEGORY = "unknown_category"
    LOW_CONFIDENCE = "low_confidence"


@dataclass(frozen=True)
class CategoryMatch:
    canonical_category: str
    confidence: float


class CategoryMapper(Protocol):
    def map(self, value: str) -> CategoryMatch | None:
        ...


@dataclass(frozen=True)
class RawProductCategory:
    id: str
    source: str
    product_name: str
    raw_category: str | None
    fallback_category: str | None = None


@dataclass(frozen=True)
class MappedProductCategory:
    id: str
    source: str
    product_name: str
    raw_category: str | None
    canonical_category: str | None
    category_group: str | None
    confidence: float
    warnings: list[CategoryWarning] = field(default_factory=list)
