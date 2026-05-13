"""
W3Schools: Python Operators

Quick useful concepts:
- arithmetic: +, -, *, /, //, %, **
- assignment shortcuts: +=, -=
- comparison: ==, !=, >, >=, <, <=
- logical: and, or, not
- membership: in, not in
- identity: is, is not

Replace TODO expressions/statements so all asserts pass.
"""


def run_tests() -> None:
    # 1) Arithmetic operators.
    total = 5 + 10
    difference = 10 - 5
    product = 5 * 10
    division = 10 / 4
    floor_division = 10 // 5
    remainder = 15 % 14
    power = 2**3

    assert total == 15
    assert difference == 5
    assert product == 50
    assert division == 2.5
    assert floor_division == 2
    assert remainder == 1
    assert power == 8

    # 2) Assignment operators.
    count = 4
    # TODO: increase count by 3 using +=
    count += 3
    assert count == 7

    # TODO: decrease count by 2 using -=
    count -= 2
    assert count == 5

    # 3) Comparison operators.
    co2 = 98.2
    is_low = co2 < 100
    is_not_zero = co2 != 0
    assert is_low is True
    assert is_not_zero is True

    # 4) Logical operators.
    verified = True
    region = "DE"
    can_use_in_report = region == "DE" and verified
    needs_review = region != "DE" or not verified

    assert can_use_in_report is True
    assert needs_review is False

    # 5) Membership operators.
    categories = ["cement", "steel", "wood"]
    has_cement = "cement" in categories
    has_glass = "glass" not in categories

    assert has_cement is True
    assert has_glass is True

    # 6) Identity operators.
    missing_co2 = None
    has_missing_co2 = missing_co2 is None
    has_real_co2 = missing_co2 is not None

    assert has_missing_co2 is True
    assert has_real_co2 is False


if __name__ == "__main__":
    run_tests()
    print("ok")
