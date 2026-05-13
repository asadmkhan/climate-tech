"""
Sets + Dictionaries Code Challenge

Scenario:
You receive product records from an environmental product dataset.

Challenge:
1. Return unique categories.
2. Build an id -> product lookup.
3. Count products per category using a dictionary.
4. Find categories present in customer data but missing from atlas data.

Replace TODO code so all asserts pass.
"""


def unique_categories(products: list[dict]) -> set[str]:
    return TODO


def build_product_lookup(products: list[dict]) -> dict[str, dict]:
    return TODO


def count_by_category(products: list[dict]) -> dict[str, int]:
    counts = {}

    for product in products:
        category = TODO
        if category not in counts:
            TODO
        else:
            TODO

    return counts


def missing_categories(customer_products: list[dict], atlas_products: list[dict]) -> set[str]:
    customer_categories = TODO
    atlas_categories = TODO
    return TODO


def run_tests() -> None:
    products = [
        {"id": "p1", "name": "Cement A", "category": "cement"},
        {"id": "p2", "name": "Steel A", "category": "steel"},
        {"id": "p3", "name": "Cement B", "category": "cement"},
    ]

    atlas_products = [
        {"id": "a1", "name": "Cement X", "category": "cement"},
        {"id": "a2", "name": "Wood X", "category": "wood"},
    ]

    assert unique_categories(products) == {"cement", "steel"}

    lookup = build_product_lookup(products)
    assert lookup["p1"]["name"] == "Cement A"
    assert lookup["p2"]["category"] == "steel"

    assert count_by_category(products) == {"cement": 2, "steel": 1}
    assert missing_categories(products, atlas_products) == {"steel"}


if __name__ == "__main__":
    run_tests()
    print("ok")

