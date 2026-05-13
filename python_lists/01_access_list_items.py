"""
W3Schools subsection: Access List Items

Concepts:
- Positive index starts at 0.
- Negative index starts from the end.
- Slicing uses start included, end excluded.
- You can omit start or end in a slice.
- `in` checks if an item exists.

Replace TODO values/expressions so all asserts pass.
"""


def run_tests() -> None:
    products = ["cement", "steel", "wood", "glass", "brick"]

    first = products[0]
    last = products[-1]
    second_last = products[-2]

    assert first == "cement"
    assert last == "brick"
    assert second_last == "glass"

    # Range from index 1 to 3, not including 4.
    middle = products[1:4]
    assert middle == ["steel", "wood", "glass"]

    # From start to index 2, not including 3.
    first_three = products[:3]
    assert first_three == ["cement", "steel", "wood"]

    # From index 2 to the end.
    index_of_wood = products.index("wood")
    from_wood = products[index_of_wood:]
    assert from_wood == ["wood", "glass", "brick"]

    # Everything except last item.
    without_last = products[:-1]
    assert without_last == ["cement", "steel", "wood", "glass"]

    # Check if item exists.
    has_steel = "steel" in products
    has_plastic = "plastic" in products
    assert has_steel is True
    assert has_plastic is False


if __name__ == "__main__":
    run_tests()
    print("ok")
