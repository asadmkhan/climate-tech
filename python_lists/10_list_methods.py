"""
W3Schools subsection: List Methods

Concepts:
- append, clear, copy, count, extend, index, insert,
  pop, remove, reverse, sort

Replace TODO statements/expressions so all asserts pass.
"""

from copy import deepcopy


def run_tests() -> None:
    products = ["cement", "steel", "wood"]

    # append
    products.append("glass")
    assert products == ["cement", "steel", "wood", "glass"]

    # count
    products.append("steel")
    steel_count = products.count("steel")
    assert steel_count == 2

    # index
    steel_index = products.index("steel")
    assert steel_index == 1

    # insert
    products.insert(1, "brick")
    assert products[1] == "brick"

    # remove first matching value
    products.remove("brick")
    assert "brick" not in products

    # pop last
    removed = products.pop()
    assert removed == "steel"

    # reverse
    products.reverse()
    assert products == ["glass", "wood", "steel", "cement"]

    # sort
    products.sort()
    assert products == ["cement", "glass", "steel", "wood"]

    # copy
    products_copy = products.copy()
    assert products_copy == products
    assert products_copy is not products

    # extend
    products.extend(["sand", "gravel"])
    assert products[-2:] == ["sand", "gravel"]

    # clear
    products.clear()
    assert products == []


if __name__ == "__main__":
    run_tests()
    print("ok")
