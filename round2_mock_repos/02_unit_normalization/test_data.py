from models import NormalizedUnitRecord, RawUnitRecord, UnitWarning


class FixtureUnitMapper:
    DATABASE = {
        "kg": "kg",
        "kilogram": "kg",
        "g": "g",
        "t": "t",
        "m2": "m2",
        "sqm": "m2",
        "m3": "m3",
        "piece": "piece",
        "unit": "unit",
        "kg co2 eq": "kgCO2e",
        "kgco2e": "kgCO2e",
        "t co2 eq": "tCO2e",
        "kg so2 eq": "kgSO2e",
        "kg po4 eq": "kgPO4e",
        "1ebf3012-d0db-4de2-aefd-ef30cedb0be1": "kgCO2e",
        "custom-provider-unit": "strangeUnit",
    }

    def map(self, value: str) -> str | None:
        return self.DATABASE.get(value.strip().lower())


MAPPER = FixtureUnitMapper()

MIXED_RECORDS = [
    RawUnitRecord(
        id="r-001",
        source="provider-a",
        raw_unit=" kg ",
    ),
    RawUnitRecord(
        id="r-002",
        source="provider-a",
        raw_unit="kilogram",
    ),
    RawUnitRecord(
        id="r-003",
        source="provider-b",
        raw_unit="1ebf3012-d0db-4de2-aefd-ef30cedb0be1",
    ),
    RawUnitRecord(
        id="r-004",
        source="provider-c",
        raw_unit="square meter",
        fallback_unit="m2",
    ),
    RawUnitRecord(
        id="r-005",
        source="provider-c",
        raw_unit="lb",
    ),
    RawUnitRecord(
        id="r-006",
        source="provider-d",
        raw_unit=None,
        fallback_unit="piece",
    ),
    RawUnitRecord(
        id="r-007",
        source="provider-e",
        raw_unit="   ",
    ),
    RawUnitRecord(
        id="r-008",
        source="provider-f",
        raw_unit="custom-provider-unit",
    ),
]

EXPECTED_MIXED_RECORDS = [
    NormalizedUnitRecord(
        id="r-001",
        source="provider-a",
        raw_unit=" kg ",
        normalized_unit="kg",
        unit_group="mass",
        warnings=[],
    ),
    NormalizedUnitRecord(
        id="r-002",
        source="provider-a",
        raw_unit="kilogram",
        normalized_unit="kg",
        unit_group="mass",
        warnings=[],
    ),
    NormalizedUnitRecord(
        id="r-003",
        source="provider-b",
        raw_unit="1ebf3012-d0db-4de2-aefd-ef30cedb0be1",
        normalized_unit="kgCO2e",
        unit_group="impact",
        warnings=[],
    ),
    NormalizedUnitRecord(
        id="r-004",
        source="provider-c",
        raw_unit="square meter",
        normalized_unit="m2",
        unit_group="area",
        warnings=[UnitWarning.USED_FALLBACK],
    ),
    NormalizedUnitRecord(
        id="r-005",
        source="provider-c",
        raw_unit="lb",
        normalized_unit=None,
        unit_group=None,
        warnings=[UnitWarning.UNKNOWN_UNIT],
    ),
    NormalizedUnitRecord(
        id="r-006",
        source="provider-d",
        raw_unit=None,
        normalized_unit="piece",
        unit_group="item",
        warnings=[UnitWarning.EMPTY_RAW_UNIT, UnitWarning.USED_FALLBACK],
    ),
    NormalizedUnitRecord(
        id="r-007",
        source="provider-e",
        raw_unit="   ",
        normalized_unit=None,
        unit_group=None,
        warnings=[UnitWarning.EMPTY_RAW_UNIT, UnitWarning.UNKNOWN_UNIT],
    ),
    NormalizedUnitRecord(
        id="r-008",
        source="provider-f",
        raw_unit="custom-provider-unit",
        normalized_unit="strangeUnit",
        unit_group=None,
        warnings=[UnitWarning.UNKNOWN_UNIT],
    ),
]

CASES: list[
    tuple[
        str,
        list[RawUnitRecord],
        FixtureUnitMapper,
        list[NormalizedUnitRecord],
    ]
] = [
    (
        "mixed raw units are normalized with warnings and fallback behavior",
        MIXED_RECORDS,
        MAPPER,
        EXPECTED_MIXED_RECORDS,
    ),
    (
        "empty input returns empty output",
        [],
        MAPPER,
        [],
    ),
    (
        "empty raw unit without fallback returns empty and unknown warnings",
        [RawUnitRecord(id="r-empty", source="provider-x", raw_unit="")],
        MAPPER,
        [
            NormalizedUnitRecord(
                id="r-empty",
                source="provider-x",
                raw_unit="",
                normalized_unit=None,
                unit_group=None,
                warnings=[UnitWarning.EMPTY_RAW_UNIT, UnitWarning.UNKNOWN_UNIT],
            )
        ],
    ),
]

