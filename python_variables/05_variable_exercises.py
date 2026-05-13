"""
W3Schools subsection: Variable Exercises

This file mixes the variable concepts:
- create variables
- valid names
- casting
- multiple assignment
- unpacking
- output strings
- type checks

Your task:
Complete all TODOs.
"""


def build_product_summary() -> dict:
    # TODO: create variables with these values:
    # product_id = "p1"
    # product_name = "Cement A"
    # co2 = 120.5
    # verified = True

    product_id, product_name, co2, verified = "p1", "Cement A", 120.5, bool("verified")

    return {
        "id": product_id,
        "name": product_name,
        "co2": co2,
        "verified": verified,
    }


def unpack_product() -> tuple[str, str, float]:
    product_row = ["p2", "Steel A", 300.0]
    product_id, product_name, co2 = product_row

    return product_id, product_name, co2


def cast_product_count(value: str) -> int:
    # TODO: cast text input to int.
    return int(value)


def make_label(name: str, co2: float) -> str:
    # TODO: return "Cement A: 120.5 kgCO2e".
    return f"{name}: {co2} kgCO2e"


def run_tests() -> None:
    product = build_product_summary()
    assert product["id"] == "p1"
    assert product["name"] == "Cement A"
    assert product["co2"] == 120.5
    assert product["verified"] is True

    assert unpack_product() == ("p2", "Steel A", 300.0)
    assert cast_product_count("4") == 4
    assert type(cast_product_count("4")) is int
    assert make_label("Cement A", 120.5) == "Cement A: 120.5 kgCO2e"


if __name__ == "__main__":
    run_tests()
    print("ok")
