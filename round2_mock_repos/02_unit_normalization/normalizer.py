from models import NormalizedUnitRecord, RawUnitRecord, UnitMapper, UnitWarning

unit_group = {
    "kg": "mass",
    "kilogram": "mass",
    "g": "mass",
    "t": "mass",
    "m2": "area",
    "sqm": "area",
    "m3": "volume",
    "piece": "item",
    "unit": "item",
    "kg co2 eq": "impact",
    "kgco2e": "impact",
    "kgCO2e": "impact",
    "t co2 eq": "impact",
    "kg so2 eq": "impact",
    "kg po4 eq": "impact",
    "1ebf3012-d0db-4de2-aefd-ef30cedb0be1": "impact",
}


def normalize_unit_records(
    records: list[RawUnitRecord],
    mapper: UnitMapper,
) -> list[NormalizedUnitRecord]:

    normalize_record_list: list[NormalizedUnitRecord] = []
    for record in records:
        warnings: list[UnitWarning] = []
        mapped_unit: str | None = None

        stripped_raw_unit = (record.raw_unit or "").strip()

        if not stripped_raw_unit:
            warnings.append(UnitWarning.EMPTY_RAW_UNIT)

        else:
            mapped_unit = mapper.map(stripped_raw_unit)

        mapped_unit_group = unit_group.get(mapped_unit)

        if mapped_unit and mapped_unit_group:
            normalize_record = NormalizedUnitRecord(
                record.id,
                record.source,
                record.raw_unit,
                mapped_unit,
                mapped_unit_group,
                warnings,
            )
            normalize_record_list.append(normalize_record)
        elif not mapped_unit and record.fallback_unit:
            warnings.append(UnitWarning.USED_FALLBACK)
            mapped_unit = mapper.map(record.fallback_unit)
            mapped_unit_group = unit_group.get(mapped_unit)
            normalize_record = NormalizedUnitRecord(
                record.id,
                record.source,
                record.raw_unit,
                mapped_unit,
                mapped_unit_group,
                warnings,
            )
            normalize_record_list.append(normalize_record)

        elif not record.fallback_unit:
            warnings.append(UnitWarning.UNKNOWN_UNIT)
            normalize_record = NormalizedUnitRecord(
                record.id,
                record.source,
                record.raw_unit,
                mapped_unit,
                mapped_unit_group,
                warnings,
            )
            normalize_record_list.append(normalize_record)

    return normalize_record_list
