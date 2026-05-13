"""
W3Schools subsection: Change List Items

Concepts:
- Change one item by index.
- Change a range of items.
- Range replacement can insert more/fewer items than replaced.
- insert(index, value) inserts without replacing existing item.

Replace TODO statements so all asserts pass.
"""


def run_tests() -> None:
    products = ["cement", "steel", "wood"]

    # 1) Change "steel" to "rebar".
    products[1] = "rebar"
    assert products == ["cement", "rebar", "wood"]

    # 2) Change a range.
    products = ["cement", "steel", "wood", "glass"]
    products[1:3] = ["rebar", "timber"]
    assert products == ["cement", "rebar", "timber", "glass"]

    # 3) Replace one item with two items.
    products = ["cement", "steel", "wood"]
    products[1:2] = ["rebar", "beam"]
    assert products == ["cement", "rebar", "beam", "wood"]

    # 4) Use insert() to add without replacing.
    products = ["cement", "wood"]
    products.insert(1, "steel")
    assert products == ["cement", "steel", "wood"]


if __name__ == "__main__":
    run_tests()
    print("ok")
