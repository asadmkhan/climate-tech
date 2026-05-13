from dataclasses import dataclass, field


@dataclass(frozen=True)
class ImportedProduct:
    source_name: str
    id: str
    name: str
    category: str
    gwp: float


@dataclass(frozen=True)
class SourceError:
    source_name: str
    message: str


@dataclass(frozen=True)
class ImportSummary:
    products: list[ImportedProduct] = field(default_factory=list)
    errors: list[SourceError] = field(default_factory=list)
    skipped_count: int = 0
