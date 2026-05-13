from dataclasses import dataclass
from typing import Protocol


class ProductSource(Protocol):
    source_name: str

    def read(self) -> list[dict]:
        ...


@dataclass
class ListProductSource:
    source_name: str
    records: list[dict]

    def read(self) -> list[dict]:
        return self.records


@dataclass
class SingleProductSource:
    source_name: str
    record: dict

    def read(self) -> list[dict]:
        return [self.record]


@dataclass
class FailingProductSource:
    source_name: str
    message: str

    def read(self) -> list[dict]:
        raise ValueError(self.message)
