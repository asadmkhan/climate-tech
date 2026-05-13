"""
Exercise 02: EPD reader Protocol.

Emidat-style idea:
Product data can come from XML, API, database, or a test fake.
The comparison function should not care where the data came from.
It only needs a reader that can provide product fields.
"""

from typing import Protocol


class EpdReader(Protocol):
    def get_product_name(self) -> str | None: ...

    def get_declared_unit(self) -> str | None: ...

    def get_gwp(self) -> float | None: ...


class DictEpdReader:
    def __init__(self, data: dict):
        self.data = data

    def get_product_name(self) -> str | None:
        return self.data.get("name")

    def get_declared_unit(self) -> str | None:
        return self.data.get("declared_unit")

    def get_gwp(self) -> float | None:
        return self.data.get("gwp")


class FakeApiEpdReader:
    def __init__(self, name: str, unit: str, gwp: float):
        self.name = name
        self.unit = unit
        self.gwp = gwp

    def get_product_name(self) -> str | None:
        return self.name

    def get_declared_unit(self) -> str | None:
        return self.unit

    def get_gwp(self) -> float | None:
        return self.gwp


def build_epd_summary(reader: EpdReader) -> dict:
    """
    TODO:
    Return a dictionary:

    {
        "name": product name or "unknown",
        "declared_unit": declared unit or "unknown",
        "gwp": gwp,
        "status": "complete" if name, unit, and gwp are present else "incomplete",
    }
    """
    prod_name = reader.get_product_name()
    declared_unit = reader.get_declared_unit()
    gwp = reader.get_gwp()
    status = "complete" if prod_name and declared_unit and gwp else "incomplete"

    obj = {
        "name": prod_name or "unknown",
        "declared_unit": declared_unit or "unknown",
        "gwp": gwp,
        "status": status,
    }

    return obj


if __name__ == "__main__":
    dict_reader = DictEpdReader(
        {
            "name": "Cement A",
            "declared_unit": "kg",
            "gwp": 120.5,
        }
    )
    api_reader = FakeApiEpdReader("Steel A", "kg", 300.0)
    incomplete_reader = DictEpdReader({"name": "Wood A"})

    assert build_epd_summary(dict_reader) == {
        "name": "Cement A",
        "declared_unit": "kg",
        "gwp": 120.5,
        "status": "complete",
    }
    assert build_epd_summary(api_reader)["status"] == "complete"
    assert build_epd_summary(incomplete_reader)["status"] == "incomplete"

    print("02_epd_reader_protocol passed")
