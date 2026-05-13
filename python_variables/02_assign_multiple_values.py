"""
W3Schools subsection: Assign Multiple Values

Concepts covered:
- Many values to many variables.
- One value to many variables.
- Unpacking a collection into variables.
- Number of variables must match number of values when unpacking.

Your task:
Replace TODO lines with assignment statements.
"""


def run_tests() -> None:
    # 1) Assign three different values in one line.
    # TODO: product_a, product_b, product_c should become the three strings below.
    product_a, product_b, product_c = "Cement A", "Steel A", "Wood A"

    assert product_a == "Cement A"
    assert product_b == "Steel A"
    assert product_c == "Wood A"

    # 2) Assign one value to three variables in one line.
    # TODO: region_a, region_b, region_c should all be "DE".
    region_a, region_b, region_c = "DE", "DE", "DE"

    assert region_a == "DE"
    assert region_b == "DE"
    assert region_c == "DE"

    # 3) Unpack a list into variables.
    product_fields = ["id", "name", "co2"]
    # TODO: unpack product_fields into field_1, field_2, field_3.
    field_1, field_2, field_3 = product_fields

    assert field_1 == "id"
    assert field_2 == "name"
    assert field_3 == "co2"

    # 4) Unpack a product row into meaningful variables.
    product_row = ["p1", "Cement A", 120.5]
    # TODO: unpack into product_id, product_name, product_co2.
    product_id, product_name, product_co2 = product_row

    assert product_id == "p1"
    assert product_name == "Cement A"
    assert product_co2 == 120.5


if __name__ == "__main__":
    run_tests()
    print("ok")
