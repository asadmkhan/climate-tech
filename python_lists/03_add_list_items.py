"""
W3Schools subsection: Add List Items

Concepts:
- append(value) adds to the end.
- insert(index, value) adds at a position.
- extend(iterable) adds all items from another iterable.

Replace TODO statements so all asserts pass.
"""


def run_tests() -> None:
    products = ["cement", "steel"]

    # 1) Append "wood".
    products.append("wood")
    assert products == ["cement", "steel", "wood"]

    # 2) Insert "glass" at index 1.
    products.insert(1, "glass")
    assert products == ["cement", "glass", "steel", "wood"]

    # 3) Extend with another list.
    more_products = ["brick", "tile"]
    products.extend(more_products)
    assert products == ["cement", "glass", "steel", "wood", "brick", "tile"]

    # 4) Extend with a tuple.
    extra_products = ("sand", "gravel")
    products.extend(extra_products)
    assert products[-2:] == ["sand", "gravel"]


if __name__ == "__main__":
    run_tests()
    print("ok")
