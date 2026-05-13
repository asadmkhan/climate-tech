"""
Exercise 01: Unit mapper Protocol.

Emidat-style idea:
EPD data can contain units in different forms:
- "kg"
- "kilogram"
- "kg CO2 eq"
- "1ebf3012-d0db-4de2-aefd-ef30cedb0be1"  # UUID for kgCO2e in real mappings

We want one function that can work with different mapper implementations.
"""

from typing import Protocol


class UnitMapper(Protocol):
    def map(self, unit: str) -> str | None: ...


class DictionaryUnitMapper:
    def __init__(self, mapping: dict[str, str]):
        self.mapping = mapping

    def map(self, unit: str) -> str | None:
        """
        TODO:
        Return mapping value by exact key.
        Example: "kilogram" -> "kg"
        If not found, return None.
        """
        dict_value = self.mapping.get(unit)
        final_value = None if dict_value is None else dict_value
        return final_value


class ContainsUnitMapper:
    def map(self, unit: str) -> str | None:
        """
        TODO:
        Use simple string checks:
        - if cleaned unit contains "co2", return "kgCO2e"
        - if cleaned unit contains "kilogram", return "kg"
        - otherwise return None

        Hint:
        cleaned = unit.strip().lower()
        """
        cleaned = unit.strip().lower()
        final_value: str | None = None
        if "co2" in cleaned:
            final_value = "kgCO2e"
        elif "kilogram" in cleaned:
            final_value = "kg"
        else:
            final_value = None

        return final_value


def normalize_unit(unit: str, mapper: UnitMapper, default: str = "unknown") -> str:
    """
    TODO:
    Common logic:
    1. Strip spaces from unit.
    2. Ask mapper.map(cleaned_unit).
    3. If mapper returns None, return default.
    4. Otherwise return mapped unit.
    """
    cleaned_unit = unit.strip()
    mapped_unit = mapper.map(cleaned_unit)
    final_result = default if mapped_unit is None else mapped_unit
    return final_result


if __name__ == "__main__":
    dictionary_mapper = DictionaryUnitMapper(
        {
            "kg": "kg",
            "kilogram": "kg",
            "m2": "m2",
        }
    )
    contains_mapper = ContainsUnitMapper()

    assert normalize_unit(" kilogram ", dictionary_mapper) == "kg"
    assert normalize_unit("kg CO2 eq", contains_mapper) == "kgCO2e"
    assert normalize_unit("unknown unit", dictionary_mapper) == "unknown"

    print("01_unit_mapper_protocol passed")
