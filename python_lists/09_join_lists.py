"""
W3Schools subsection: Join Lists

Concepts:
- + joins lists and creates a new list.
- append in a loop can add items one by one.
- extend adds all items from another iterable.

Replace TODO statements/expressions so all asserts pass.
"""


def run_tests() -> None:
    list_a = ["cement", "steel"]
    list_b = ["wood", "glass"]

    # 1) Join with +.
    joined = list_a + list_b
    assert joined == ["cement", "steel", "wood", "glass"]
    assert list_a == ["cement", "steel"]

    # 2) Join with append loop.
    result = ["cement", "steel"]
    for item in list_b:
        result.append(item)
    assert result == ["cement", "steel", "wood", "glass"]

    # 3) Join with extend.
    result = ["cement", "steel"]
    result.extend(list_b)
    assert result == ["cement", "steel", "wood", "glass"]


if __name__ == "__main__":
    run_tests()
    print("ok")
