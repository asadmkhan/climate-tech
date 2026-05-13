"""
W3Schools subsection: Loop Lists

Concepts:
- Loop through items directly.
- Loop through index numbers with range(len()).
- Loop using while.
- Build new lists while looping.

Replace TODO code so all asserts pass.
"""


def names_with_for(products: list[dict]) -> list[str]:
    names = []
    for product in products:
        names.append(product["name"])
    return names


def names_with_index(products: list[dict]) -> list[str]:
    names = []
    for index in range(len(products)):
        names.append(products[index]["name"])
    return names


def names_with_while(products: list[dict]) -> list[str]:
    names = []
    index = 0
    while index < len(products):
        names.append(products[index]["name"])
        index += 1
    return names


def run_tests() -> None:
    products = [
        {"id": "p1", "name": "Cement A"},
        {"id": "p2", "name": "Steel A"},
        {"id": "p3", "name": "Wood A"},
    ]

    expected = ["Cement A", "Steel A", "Wood A"]

    assert names_with_for(products) == expected
    assert names_with_index(products) == expected
    assert names_with_while(products) == expected


if __name__ == "__main__":
    run_tests()
    print("ok")
