"""
W3Schools-style List Exercises

This mixes:
- create lists
- access
- change
- add
- remove
- loop
- list comprehension
- sort

Replace TODO code so all asserts pass.
"""


def get_verified_names(products: list[dict]) -> list[str]:
    # TODO: return names of verified products only.
    verified_products = [p["name"] for p in products if p["verified"]]
    return verified_products


def add_product_name(names: list[str], name: str) -> list[str]:
    # TODO: append name and return the same list.
    names.append(name)
    return names


def remove_invalid_names(names: list[str]) -> list[str]:
    # TODO: return a new list without empty strings.
    non_empy = [p for p in names if p != ""]
    return non_empy


def sort_by_co2(products: list[dict]) -> list[dict]:
    # TODO: return products sorted by co2 ascending.
    srt = sorted(products, key=lambda item: item["co2"])
    return srt


def run_tests() -> None:
    products = [
        {"name": "Cement A", "co2": 120.5, "verified": True},
        {"name": "Steel A", "co2": 300.0, "verified": False},
        {"name": "Wood A", "co2": 30.0, "verified": True},
    ]

    assert get_verified_names(products) == ["Cement A", "Wood A"]
    assert add_product_name(["cement"], "steel") == ["cement", "steel"]
    assert remove_invalid_names(["cement", "", "steel", ""]) == ["cement", "steel"]
    assert [p["name"] for p in sort_by_co2(products)] == [
        "Wood A",
        "Cement A",
        "Steel A",
    ]


if __name__ == "__main__":
    run_tests()
    print("ok")
