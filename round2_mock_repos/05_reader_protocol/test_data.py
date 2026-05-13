from models import (
    ImportedProduct,
    ImportErrorCode,
    ImportErrorRecord,
    ImportResult,
    ProductWarning,
    RawProductRecord,
)


class FixtureJsonReader:
    def __init__(self, records: list[RawProductRecord]):
        self.records = records
        self.read_count = 0

    def read(self) -> list[RawProductRecord]:
        self.read_count += 1
        return self.records


MIXED_RECORDS = [
    RawProductRecord(
        id=" p-001 ",
        name=" Ready Mix Concrete ",
        category=" Concrete ",
        declared_unit=" M3 ",
        gwp=120.0,
        source=" provider-a ",
    ),
    RawProductRecord(
        id="p-002",
        name="Insulation Board",
        category="insulation",
        declared_unit="sqm",
        gwp=0.0,
        source="provider-b",
    ),
    RawProductRecord(
        id="p-003",
        name="Experimental Panel",
        category="panel",
        declared_unit="custom-unit",
        gwp=15.5,
        source=None,
    ),
    RawProductRecord(
        id="p-004",
        name="Missing Category",
        category=" ",
        declared_unit="kg",
        gwp=8.0,
        source="provider-c",
    ),
    RawProductRecord(
        id="p-005",
        name="Negative GWP",
        category="steel",
        declared_unit="kg",
        gwp=-1.0,
        source="provider-d",
    ),
    RawProductRecord(
        id=None,
        name="Missing Id",
        category="concrete",
        declared_unit="m3",
        gwp=50.0,
        source="provider-e",
    ),
]

EXPECTED_MIXED_RESULT = ImportResult(
    products=[
        ImportedProduct(
            id="p-001",
            name="Ready Mix Concrete",
            category="Concrete",
            declared_unit="M3",
            unit_group="volume",
            gwp=120.0,
            source="provider-a",
            warnings=[],
        ),
        ImportedProduct(
            id="p-002",
            name="Insulation Board",
            category="insulation",
            declared_unit="sqm",
            unit_group="area",
            gwp=0.0,
            source="provider-b",
            warnings=[],
        ),
        ImportedProduct(
            id="p-003",
            name="Experimental Panel",
            category="panel",
            declared_unit="custom-unit",
            unit_group=None,
            gwp=15.5,
            source="unknown",
            warnings=[
                ProductWarning.UNKNOWN_UNIT,
                ProductWarning.MISSING_SOURCE,
            ],
        ),
    ],
    errors=[
        ImportErrorRecord(
            raw_id="p-004",
            code=ImportErrorCode.MISSING_REQUIRED_FIELD,
            details=["category"],
        ),
        ImportErrorRecord(
            raw_id="p-005",
            code=ImportErrorCode.INVALID_GWP,
            details=["gwp"],
        ),
        ImportErrorRecord(
            raw_id=None,
            code=ImportErrorCode.MISSING_REQUIRED_FIELD,
            details=["id"],
        ),
    ],
)

EMPTY_READER = FixtureJsonReader([])
MIXED_READER = FixtureJsonReader(MIXED_RECORDS)

CASES: list[
    tuple[
        str,
        FixtureJsonReader,
        ImportResult,
    ]
] = [
    (
        "mixed reader output imports valid products and collects errors",
        MIXED_READER,
        EXPECTED_MIXED_RESULT,
    ),
    (
        "empty reader returns empty import result",
        EMPTY_READER,
        ImportResult(),
    ),
]
