"""
W3Schools section: Python Lists

Concepts:
- Lists store multiple items in one variable.
- Lists are ordered, changeable, and allow duplicates.
- len(list) returns number of items.
- List items can have any data type.
- list() can create a list from an iterable.

Replace TODO values/expressions so all asserts pass.
"""


def run_tests() -> None:
    # 1) Create a list.
    products = list(("cement", "steel", "wood"))
    assert products == ["cement", "steel", "wood"]

    # 2) Lists allow duplicates.
    categories = ["cement", "steel", "cement"]
    assert categories == ["cement", "steel", "cement"]
    assert len(categories) == 3

    # 3) Lists are ordered.
    assert categories[0] == "cement"
    assert categories[1] == "steel"

    # 4) Lists can hold different data types.
    product = ["p1", "Cement A", 120.5, True]
    assert product == ["p1", "Cement A", 120.5, True]

    # 5) Check the type.
    assert type(products) is list

    # 6) Use list() constructor.
    letters = list(("A", "B", "C"))
    assert letters == ["A", "B", "C"]


if __name__ == "__main__":
    run_tests()
    print("ok")
