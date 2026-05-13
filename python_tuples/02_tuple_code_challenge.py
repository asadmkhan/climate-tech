"""
Tuple Code Challenge

Scenario:
For deduplication, a tuple is useful as a stable dictionary key.

Challenge:
Build a lookup where the key is:
(normalized manufacturer, normalized product name, region)

Replace TODO code so all asserts pass.
"""


def normalize_text(value: str) -> str:
    # TODO: trim whitespace and lowercase text.
    return value.lower().strip()


def duplicate_key(product: dict) -> tuple[str, str, str]:
    # TODO:
    # Return tuple:
    # (normalized manufacturer, normalized product name, region)
    #  "id": "p1",
    #         "name": " Cement A ",
    #         "manufacturer": "BuildCo",
    #         "region": "DE",
    #         "co2": 120.5,
    lst = list([])
    lst.append(product["manufacturer"].lower().strip())
    lst.append(product["name"].lower().strip())
    lst.append(product["region"])
    t = tuple(lst)
    return t


def build_product_lookup(products: list[dict]) -> dict[tuple[str, str, str], dict]:
    lookup = {}

    for product in products:
        key = duplicate_key(product)
        lookup[key] = product

    return lookup


def run_tests() -> None:
    products = [
        {
            "id": "p1",
            "name": " Cement A ",
            "manufacturer": "BuildCo",
            "region": "DE",
            "co2": 120.5,
        },
        {
            "id": "p2",
            "name": "Steel A",
            "manufacturer": "SteelWorks",
            "region": "DE",
            "co2": 300.0,
        },
    ]

    assert normalize_text(" Cement A ") == "cement a"

    key = duplicate_key(products[0])
    assert key == ("buildco", "cement a", "DE")

    lookup = build_product_lookup(products)
    assert lookup[("buildco", "cement a", "DE")]["id"] == "p1"
    assert lookup[("steelworks", "steel a", "DE")]["co2"] == 300.0


if __name__ == "__main__":
    run_tests()
    print("ok")
