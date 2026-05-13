"""
W3Schools: Python Sets

Quick useful concepts:
- sets store unique items
- sets are unordered
- membership with in / not in
- add(), update(), remove(), discard()
- union, intersection, difference
- set comprehension

Replace TODO values/expressions/statements so all asserts pass.
"""


def run_tests() -> None:
    # 1) Create set with duplicates removed.
    categories = {"cement", "steel", "cement", "wood"}
    assert categories == {"cement", "steel", "wood"}

    # 2) Membership.
    has_cement = "cement" in categories
    has_glass = "glass" in categories
    assert has_cement is True
    assert has_glass is False

    # 3) Add one item.
    categories.add("glass")
    assert "glass" in categories

    # 4) Add many items with update().
    cat_2 = {"brick", "tile"}
    categories.update(cat_2)
    assert "brick" in categories
    assert "tile" in categories

    # 5) remove() removes item but errors if missing.
    categories.remove("tile")
    assert "tile" not in categories

    # 6) discard() does not error if item is missing.
    categories.discard("plastic")
    categories.discard("plastic")
    assert "plastic" not in categories

    # 7) Set math.
    atlas_categories = {"cement", "steel", "wood"}
    customer_categories = {"cement", "glass", "wood"}

    all_categories = atlas_categories.union(customer_categories)
    common_categories = atlas_categories.intersection(customer_categories)
    only_in_atlas = atlas_categories - customer_categories

    assert all_categories == {"cement", "steel", "wood", "glass"}
    assert common_categories == {"cement", "wood"}
    assert only_in_atlas == {"steel"}

    # 8) Set comprehension for unique regions.
    products = [
        {"name": "Cement A", "region": "DE"},
        {"name": "Cement B", "region": "FR"},
        {"name": "Wood A", "region": "DE"},
    ]

    unique_regions = {r["region"] for r in products}
    assert unique_regions == {"DE", "FR"}


if __name__ == "__main__":
    run_tests()
    print("ok")
