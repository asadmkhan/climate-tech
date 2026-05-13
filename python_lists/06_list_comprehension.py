"""
W3Schools subsection: List Comprehension

Concepts:
- new_list = [expression for item in iterable if condition]
- condition filters items.
- expression transforms items.
- inline if/else chooses values.
- range() can be used as the iterable.

Replace TODO expressions so all asserts pass.
"""


def run_tests() -> None:
    products = [
        {"name": "Cement A", "category": "cement", "co2": 120.5, "verified": True},
        {"name": "Cement B", "category": "cement", "co2": 98.2, "verified": True},
        {"name": "Steel A", "category": "steel", "co2": 300.0, "verified": False},
        {"name": "Wood A", "category": "wood", "co2": 30.0, "verified": True},
    ]

    # 1) Extract all names.
    names = [p["name"] for p in products]
    assert names == ["Cement A", "Cement B", "Steel A", "Wood A"]

    # 2) Filter verified products.
    verified_names = [p["name"] for p in products if p["verified"] is True]
    assert verified_names == ["Cement A", "Cement B", "Wood A"]

    # 3) Filter low CO2 products.
    low_co2_names = [p["name"] for p in products if p["co2"] < 100]
    assert low_co2_names == ["Cement B", "Wood A"]

    # 4) Transform to uppercase names.
    upper_names = [p["name"].upper() for p in products]
    assert upper_names == ["CEMENT A", "CEMENT B", "STEEL A", "WOOD A"]

    # 5) Inline if/else value.
    co2_labels = ["high" if p["co2"] > 100 else "low" for p in products]
    assert co2_labels == ["high", "low", "high", "low"]

    # 6) Use range().
    numbers = [p for p in range((len(products) + 1))]
    assert numbers == [0, 1, 2, 3, 4]


if __name__ == "__main__":
    run_tests()
    print("ok")
