"""
W3Schools subsection: Remove List Items

Concepts:
- remove(value) removes first matching value.
- pop(index) removes and returns by index.
- pop() removes and returns last item.
- del list[index] removes by index.
- clear() empties the list.

Replace TODO statements/expressions so all asserts pass.
"""


def run_tests() -> None:
    products = ["cement", "steel", "wood", "steel", "glass"]

    # 1) remove() removes first matching value only.
    products.remove("steel")
    assert products == ["cement", "wood", "steel", "glass"]

    # 2) pop(index) removes and returns item at index.
    removed = products.pop(1)
    assert removed == "wood"
    assert products == ["cement", "steel", "glass"]

    # 3) pop() removes last item.
    last = products.pop()
    assert last == "glass"
    assert products == ["cement", "steel"]

    # 4) del removes by index.
    del products[0]
    assert products == ["steel"]

    # 5) clear empties the list.
    products.clear()
    assert products == []


if __name__ == "__main__":
    run_tests()
    print("ok")
