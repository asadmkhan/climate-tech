"""
W3Schools subsection: Sort Lists

Concepts:
- sort() changes the list in-place.
- sorted(list) returns a new list.
- reverse=True sorts descending.
- key= controls what value to sort by.
- str.lower can make string sorting case-insensitive.

Replace TODO statements/expressions so all asserts pass.
"""


def run_tests() -> None:
    categories = ["steel", "cement", "wood"]
    # 1) Sort in-place alphabetically.
    categories.sort()
    assert categories == ["cement", "steel", "wood"]

    co2_values = [120.5, 98.2, 300.0, 30.0]
    # 2) Return a new sorted list ascending.
    sorted_co2 = sorted(co2_values)
    assert sorted_co2 == [30.0, 98.2, 120.5, 300.0]
    assert co2_values == [120.5, 98.2, 300.0, 30.0]

    # 3) Sort descending.
    high_to_low = sorted(co2_values, reverse=True)
    assert high_to_low == [300.0, 120.5, 98.2, 30.0]

    # 4) Case-insensitive sort.
    names = ["cement", "Steel", "wood", "Brick"]
    names.sort(key=str.lower)
    assert names == ["Brick", "cement", "Steel", "wood"]

    # 5) Sort list of dictionaries by co2.
    products = [
        {"name": "Cement A", "co2": 120.5},
        {"name": "Cement B", "co2": 98.2},
        {"name": "Wood A", "co2": 30.0},
    ]
    sorted_products = sorted(products, key=lambda item: item["co2"])

    assert [p["name"] for p in sorted_products] == ["Wood A", "Cement B", "Cement A"]


if __name__ == "__main__":
    run_tests()
    print("ok")
