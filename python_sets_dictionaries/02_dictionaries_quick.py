"""
W3Schools: Python Dictionaries

Quick useful concepts:
- dictionaries store key-value pairs
- access with [] and get()
- change/update values
- add/remove keys
- keys(), values(), items()
- loop through dictionary
- dictionary comprehension

Replace TODO values/expressions/statements so all asserts pass.
"""


def run_tests() -> None:
    # 1) Create dictionary.
    product = {"id": "p1", "name": "Cement A", "co2": 120.5}
    assert product["id"] == "p1"
    assert product["name"] == "Cement A"
    assert product["co2"] == 120.5

    # 2) Access with [] and get().
    name = product.get("name")
    region = product.get("region", "DE")
    missing_value = product.get("missing_value", "unknown")

    assert name == "Cement A"
    assert region == "DE"
    assert missing_value == "unknown"

    # 3) Change value.
    product["co2"] = 98.2
    assert product["co2"] == 98.2

    # 4) Add new key.
    product["verified"] = True
    assert product["verified"] is True

    # 5) Update multiple keys.
    product.update({"category": "cement", "declared_unit": "kg"})
    assert product["category"] == "cement"
    assert product["declared_unit"] == "kg"

    # 6) Remove key with pop().
    removed = product.pop("declared_unit")
    assert removed == "kg"
    assert "declared_unit" not in product

    # 7) keys(), values(), items().
    keys = product.keys()
    values = product.values()
    items = product.items()
    assert "id" in keys
    assert "Cement A" in values
    assert ("category", "cement") in items

    # 8) Loop through items and create labels.
    labels = []
    for key, value in product.items():
        labels.append(f"{key}={value}")

    assert "id=p1" in labels
    assert "category=cement" in labels

    # 9) Dict comprehension: id -> name.
    products = [
        {"id": "p1", "name": "Cement A"},
        {"id": "p2", "name": "Steel A"},
    ]

    id_to_name = {p["id"]: p["name"] for p in products}
    assert id_to_name == {"p1": "Cement A", "p2": "Steel A"}


if __name__ == "__main__":
    run_tests()
    print("ok")
