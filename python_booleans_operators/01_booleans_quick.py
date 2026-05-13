"""
W3Schools: Python Booleans

Quick useful concepts:
- comparison returns True/False
- bool(value)
- truthy/falsy values
- if condition
- functions returning bool
- isinstance()
- and/or/not

Replace TODO expressions so all asserts pass.
"""


def is_number(value) -> bool:
    # TODO: return True only for int/float, but not bool.

    return isinstance(value, (int, float)) and not isinstance(value, bool)


def is_bool(value) -> bool:
    # TODO: return True only for int/float, but not bool.

    return isinstance(value, bool)


def is_valid_product(product: dict) -> bool:
    # TODO:
    # A product is valid when:
    # - name is not empty
    # - co2 is a number
    # - verified is exactly True
    has_name = product.get("name")
    is_co2_number = is_number(product.get("co2"))
    is_verified_bool = is_bool(product.get("verified"))
    is_verified = is_verified_bool and product.get("verified") is True

    if bool(has_name) and is_co2_number and is_verified:
        return True

    return False


def run_tests() -> None:
    co2 = 120.5
    name = "Cement A"
    empty_name = ""

    # 1) Comparisons return booleans.
    is_low = co2 < 50
    is_named_cement = "Cement" in name
    assert is_low is False
    assert is_named_cement is True

    # 2) bool(value): non-empty strings are True, empty strings are False.
    assert bool(name) is True
    assert bool(empty_name) is False

    # 3) Common falsy values.
    assert bool(0) is False
    assert bool(None) is False
    assert bool([]) is False
    assert bool({}) is False

    # 4) and/or/not.
    verified = True
    has_co2 = co2 is not None
    can_publish = verified and has_co2
    cannot_publish = verified is False and co2 > 50

    assert can_publish is True
    assert cannot_publish is False

    # 5) isinstance().
    assert is_number(120.5) is True
    assert is_number(10) is True
    assert is_number(True) is False
    assert is_number("120.5") is False

    # 6) Function returning bool.
    valid_product = {"name": "Cement A", "co2": 120.5, "verified": True}
    invalid_product = {"name": "", "co2": None, "verified": "yes"}
    invalid_product_2 = {"name": "Cement A", "co2": 120.5, "verified": False}

    assert is_valid_product(valid_product) is True
    assert is_valid_product(invalid_product) is False
    assert is_valid_product(invalid_product_2) is False


if __name__ == "__main__":
    run_tests()
    print("ok")
