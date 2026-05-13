"""
W3Schools subsection: Copy Lists

Concepts:
- Do not use list_b = list_a when you need an independent copy.
- copy() creates a shallow copy.
- list(old_list) creates a shallow copy.
- old_list[:] creates a shallow copy.
- Shallow copy does not copy nested dictionaries/lists deeply.

Replace TODO statements/expressions so all asserts pass.
"""

from copy import deepcopy


def run_tests() -> None:
    products = ["cement", "steel", "wood"]

    copy_a = products.copy()
    copy_b = list(products)
    copy_c = products[:]

    products.append("glass")

    assert copy_a == ["cement", "steel", "wood"]
    assert copy_b == ["cement", "steel", "wood"]
    assert copy_c == ["cement", "steel", "wood"]
    assert products == ["cement", "steel", "wood", "glass"]

    # Assignment is not a copy.
    original = ["cement", "steel"]
    alias = original
    alias.append("wood")
    assert original == ["cement", "steel", "wood"]

    # Shallow copy note with nested dictionaries.
    nested = [{"name": "Cement A", "co2": 120.5}]
    shallow = nested.copy()
    shallow[0]["co2"] = 98.2
    assert nested[0]["co2"] == 98.2

    dc = deepcopy(nested)
    shallow[0]["co2"] = 100
    print(dc)


if __name__ == "__main__":
    run_tests()
    print("ok")
