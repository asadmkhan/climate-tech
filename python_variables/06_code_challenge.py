"""
W3Schools-style Code Challenge for Python Variables

This combines the whole Python Variables section:
- variable creation
- naming
- casting
- type()
- quotes
- case sensitivity
- multiple assignment
- unpacking
- output variables
- global variables

Challenge:
Complete the mini product report.
"""

DEFAULT_REGION = "DE"


def create_product_report(raw_count: str) -> dict:
    # 1) Create variables using clear snake_case names.
    # product_id should be "p1"
    # product_name should be "Cement A"
    # manufacturer should be "BuildCo"
    product_id, product_name, manufacturer = "p1", "Cement A", "BuildCo"

    # 2) Assign multiple values in one line.
    # category = "cement", declared_unit = "kg", co2 = 120.5
    category, declared_unit, co2 = "cement", "kg", 120.5

    # 3) Cast raw_count to int.
    product_count = int(raw_count)

    # 4) Build a label string:
    # "Cement A by BuildCo has 120.5 kgCO2e per kg"
    label = f"{product_name} by {manufacturer} has {co2} kgCO2e per {declared_unit}"

    # 5) Return the report.
    return {
        "id": product_id,
        "name": product_name,
        "manufacturer": manufacturer,
        "category": category,
        "declared_unit": declared_unit,
        "co2": co2,
        "region": DEFAULT_REGION,
        "count": product_count,
        "count_type": type(product_count),
        "label": label,
    }


def run_tests() -> None:
    report = create_product_report("4")

    assert report["id"] == "p1"
    assert report["name"] == "Cement A"
    assert report["manufacturer"] == "BuildCo"
    assert report["category"] == "cement"
    assert report["declared_unit"] == "kg"
    assert report["co2"] == 120.5
    assert report["region"] == "DE"
    assert report["count"] == 4
    assert report["count_type"] is int
    assert report["label"] == "Cement A by BuildCo has 120.5 kgCO2e per kg"


if __name__ == "__main__":
    run_tests()
    print("ok")
