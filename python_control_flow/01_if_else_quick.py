"""
W3Schools: Python If...Else

Quick useful concepts:
- if / elif / else
- comparison operators
- and / or / not
- short-hand if
- ternary expression: A if condition else B

Replace TODO code/expressions so all asserts pass.
"""


def co2_label(co2: float) -> str:
    # low: < 100
    # medium: 100 to 199.99
    # high: >= 200
    if co2 < 100:
        return "low"
    elif co2 > 100 and co2 < 200:
        return "medium"
    else:
        return "high"


def can_publish(product: dict) -> bool:
    # Product can publish when verified is exactly True and co2 is not None.
    return product["co2"] is not None and product["verified"] is True


def review_reason(product: dict) -> str:
    # Return:
    # "missing co2" if co2 is None
    # "not verified" if verified is not True
    # "ok" otherwise
    if product["co2"] is None:
        return "missing co2"
    elif product["verified"] is not True:
        return "not verified"
    else:
        return "ok"


def run_tests() -> None:
    assert co2_label(30.0) == "low"
    assert co2_label(120.5) == "medium"
    assert co2_label(300.0) == "high"

    assert can_publish({"co2": 120.5, "verified": True}) is True
    assert can_publish({"co2": None, "verified": True}) is False
    assert can_publish({"co2": 120.5, "verified": "yes"}) is False

    assert review_reason({"co2": None, "verified": True}) == "missing co2"
    assert review_reason({"co2": 120.5, "verified": False}) == "not verified"
    assert review_reason({"co2": 120.5, "verified": True}) == "ok"

    # Ternary expression.
    co2 = 98.2
    label = "low" if co2 < 100 else "high"
    assert label == "low"


if __name__ == "__main__":
    run_tests()
    print("ok")
