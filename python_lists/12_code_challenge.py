"""
Python Lists Code Challenge

Scenario:
You receive product names and product records from an environmental product
dataset. Use list operations to clean, filter, sort, and summarize them.

Requirements:
1. Clean product names by trimming whitespace.
2. Remove empty product names.
3. Add a new product name.
4. Return verified product records only.
5. Sort verified products by co2 ascending.
6. Return a report dictionary.

Replace TODO code so all asserts pass.
"""


def build_product_report(product_names: list[str], products: list[dict]) -> dict:
    # 1) Clean names with strip().
    cleaned_names = [n.strip() for n in product_names]

    # 2) Remove empty names.
    cleaned_names = [n for n in cleaned_names if n]

    # 3) Add "Glass A" to the end.
    cleaned_names.append("Glass A")

    # 4) Keep verified products only.
    verified_products = [p for p in products if p["verified"]]

    # 5) Sort verified products by co2 ascending.
    sorted_verified_products = sorted(verified_products, key=lambda prod: prod["co2"])

    # 6) Extract sorted verified names.
    sorted_verified_names = [s["name"] for s in sorted_verified_products]

    return {
        "cleaned_names": cleaned_names,
        "verified_count": len(verified_products),
        "sorted_verified_names": sorted_verified_names,
    }


def run_tests() -> None:
    product_names = [" Cement A ", "", "Steel A", " Wood A "]
    products = [
        {"name": "Cement A", "co2": 120.5, "verified": True},
        {"name": "Steel A", "co2": 300.0, "verified": False},
        {"name": "Wood A", "co2": 30.0, "verified": True},
    ]

    report = build_product_report(product_names, products)

    assert report["cleaned_names"] == ["Cement A", "Steel A", "Wood A", "Glass A"]
    assert report["verified_count"] == 2
    assert report["sorted_verified_names"] == ["Wood A", "Cement A"]


if __name__ == "__main__":
    run_tests()
    print("ok")
