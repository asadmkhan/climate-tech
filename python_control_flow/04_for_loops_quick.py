"""
W3Schools: Python For Loops

Quick useful concepts:
- for item in list
- break
- continue
- range()
- else after loop
- nested loops

Replace TODO code/expressions so all asserts pass.
"""


def verified_names(products: list[dict]) -> list[str]:
    result = []
    for product in products:
        if product["verified"]:
            result.append(product["name"])
    return result


def first_high_co2_product(products: list[dict]) -> str | None:
    for product in products:
        if product["co2"] > 200:
            return product["name"]
    return None


def numbers_from_range(limit: int) -> list[int]:
    result = []
    for number in range(limit):
        result.append(number)
    return result


def pair_materials_with_regions(materials: list[str], regions: list[str]) -> list[str]:
    result = []

    for material in materials:
        for region in regions:
            pair = f"{material}-{region}"
            result.append(pair)

    return result


def find_product_name(products: list[dict], product_id: str) -> str:
    for product in products:
        if product["id"] == product_id:
            return product["name"]
    else:
        return "not found"


def run_tests() -> None:
    products = [
        {"id": "p1", "name": "Cement A", "co2": 120.5, "verified": True},
        {"id": "p2", "name": "Steel A", "co2": 300.0, "verified": False},
        {"id": "p3", "name": "Wood A", "co2": 30.0, "verified": True},
    ]

    assert verified_names(products) == ["Cement A", "Wood A"]
    assert first_high_co2_product(products) == "Steel A"
    assert numbers_from_range(4) == [0, 1, 2, 3]
    assert pair_materials_with_regions(["cement", "wood"], ["DE", "FR"]) == [
        "cement-DE",
        "cement-FR",
        "wood-DE",
        "wood-FR",
    ]
    assert find_product_name(products, "p1") == "Cement A"
    assert find_product_name(products, "missing") == "not found"


if __name__ == "__main__":
    run_tests()
    print("ok")
