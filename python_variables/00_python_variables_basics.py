"""
W3Schools section: Python Variables

Concepts covered:
- A variable is created when you assign a value.
- Python variables do not need declared types.
- A variable can later hold a value of another type.
- You can cast values with str(), int(), float().
- type(value) shows the data type.
- Strings can use single or double quotes.
- Variable names are case-sensitive.

Your task:
Replace the TODO values so all asserts pass.
"""


def run_tests() -> None:
    # 1) Create variables with basic values.
    product_name = "Cement A"
    co2 = 120.5
    verified = True

    assert product_name == "Cement A"
    assert co2 == 120.5
    assert verified is True

    # 2) Reassign a variable to a different type.
    product_count = 100
    assert type(product_count) is int

    product_count = "four"
    assert type(product_count) is str
    assert product_count == "four"

    # 3) Casting.
    as_text = "3"
    as_int = 3
    as_float = 3.0

    assert as_text == "3"
    assert as_int == 3
    assert as_float == 3.0

    # 4) Single and double quotes both create strings.
    manufacturer_a = "BuildCo"
    manufacturer_b = "BuildCo"

    assert manufacturer_a == "BuildCo"
    assert manufacturer_b == "BuildCo"

    # 5) Case sensitivity: these should be two different variables.
    region = "DE"
    Region = "FR"

    assert region == "DE"
    assert Region == "FR"


if __name__ == "__main__":
    run_tests()
    print("ok")
