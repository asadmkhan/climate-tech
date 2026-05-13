"""
Control Flow Code Challenge

Scenario:
Classify and filter environmental product records.

Requirements:
1. Use if/elif/else to classify co2.
2. Use match to convert region code to label.
3. Use for loop to process product records.
4. Use continue to skip invalid products.
5. Use break to stop when product id is "STOP".

Replace TODO code so all asserts pass.
"""


def co2_label(co2: float) -> str:
    if co2 < 100:
        return "low"
    elif co2 > 100 and co2 < 200:
        return "medium"
    return "high"


def region_label(region: str) -> str:
    match region:
        case "DE":
            return "Germany"
        case "FR":
            return "France"
        case _:
            return "Other"


def build_report(products: list[dict]) -> list[dict]:
    report = []

    for product in products:
        if product["id"] == "STOP":
            break

        if product["verified"] is False:
            continue

        report.append(
            {
                "name": product["name"],
                "region": region_label(product["region"]),
                "co2_label": co2_label(product["co2"]),
            }
        )

    return report


def run_tests() -> None:
    products = [
        {
            "id": "p1",
            "name": "Cement A",
            "region": "DE",
            "co2": 120.5,
            "verified": True,
        },
        {
            "id": "p2",
            "name": "Steel A",
            "region": "FR",
            "co2": 300.0,
            "verified": False,
        },
        {"id": "p3", "name": "Wood A", "region": "AT", "co2": 30.0, "verified": True},
        {
            "id": "STOP",
            "name": "Stop Marker",
            "region": "DE",
            "co2": 0,
            "verified": True,
        },
        {"id": "p4", "name": "Glass A", "region": "DE", "co2": 50.0, "verified": True},
    ]

    assert build_report(products) == [
        {"name": "Cement A", "region": "Germany", "co2_label": "medium"},
        {"name": "Wood A", "region": "Other", "co2_label": "low"},
    ]


if __name__ == "__main__":
    run_tests()
    print("ok")
