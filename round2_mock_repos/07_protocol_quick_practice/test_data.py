from models import (
    ProductSummary,
    ProductSummaryResult,
    RawProduct,
    ReaderError,
    ReaderErrorCode,
)


class FixtureJsonReader:
    source_name = "json-export"

    def __init__(self):
        self.read_count = 0

    def read(self) -> list[RawProduct]:
        self.read_count += 1
        return [
            RawProduct(id=" p-001 ", name=" Ready Mix Concrete ", gwp=120.0, verified=True),
            RawProduct(id="p-002", name="Zero Carbon Product", gwp=0.0, verified=True),
            RawProduct(id="p-003", name="Unverified Preview", gwp=80.0, verified=False),
            RawProduct(id=" ", name="Missing Id", gwp=10.0, verified=True),
            RawProduct(id="p-005", name="Negative GWP", gwp=-1.0, verified=True),
        ]


class FixtureApiReader:
    source_name = "api"

    def __init__(self):
        self.read_count = 0

    def read(self) -> list[RawProduct]:
        self.read_count += 1
        return [
            RawProduct(id="p-010", name="API Concrete", gwp=95.0, verified=True),
        ]


class FailingReader:
    source_name = "broken-reader"

    def __init__(self):
        self.read_count = 0

    def read(self) -> list[RawProduct]:
        self.read_count += 1
        raise ValueError("could not parse source")


JSON_READER = FixtureJsonReader()
API_READER = FixtureApiReader()
BROKEN_READER = FailingReader()

EXPECTED_RESULT = ProductSummaryResult(
    products=[
        ProductSummary(
            source_name="json-export",
            product_id="p-001",
            name="Ready Mix Concrete",
            gwp=120.0,
        ),
        ProductSummary(
            source_name="json-export",
            product_id="p-002",
            name="Zero Carbon Product",
            gwp=0.0,
        ),
        ProductSummary(
            source_name="api",
            product_id="p-010",
            name="API Concrete",
            gwp=95.0,
        ),
    ],
    errors=[
        ReaderError(
            source_name="broken-reader",
            code=ReaderErrorCode.READ_FAILED,
            message="could not parse source",
        )
    ],
    skipped_count=3,
)

CASES = [
    (
        "multiple readers are summarized through the protocol",
        [JSON_READER, BROKEN_READER, API_READER],
        EXPECTED_RESULT,
    ),
    (
        "empty readers return empty result",
        [],
        ProductSummaryResult(),
    ),
]
