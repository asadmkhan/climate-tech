"""
W3Schools: Python Tuples

Quick useful concepts:
- tuple creation
- tuple items are ordered and allow duplicates
- tuples are immutable
- one-item tuple needs a trailing comma
- access by index and slicing
- unpacking
- converting tuple <-> list to update
- joining tuples
- tuple as a dictionary key

Replace TODO values/expressions so all asserts pass.
"""


def run_tests() -> None:
    # 1) Create a tuple.
    product = ("p1", "Cement A", 120.5)
    assert product == ("p1", "Cement A", 120.5)
    assert type(product) is tuple

    # 2) One-item tuple needs a comma.
    one_item_tuple = ("cement",)
    not_tuple = "cement"

    assert type(one_item_tuple) is tuple
    assert one_item_tuple == ("cement",)
    assert type(not_tuple) is str

    # 3) Access by index and negative index.
    product_id = product[0]
    co2 = product[2]
    assert product_id == "p1"
    assert co2 == 120.5

    # 4) Slicing.
    product_info = product[1:]
    assert product_info == ("Cement A", 120.5)

    # 5) Unpacking.
    product_id, product_name, product_co2 = product
    assert product_id == "p1"
    assert product_name == "Cement A"
    assert product_co2 == 120.5

    # 6) Tuples are immutable, so convert to list if you need to change.
    editable_product = list(product)
    editable_product[1] = "Low Carbon Cement A"
    updated_product = tuple(editable_product)
    assert updated_product == ("p1", "Low Carbon Cement A", 120.5)

    # 7) Join tuples.
    categories_a = ("cement", "steel")
    categories_b = ("wood", "glass")
    all_categories = categories_a + categories_b
    assert all_categories == ("cement", "steel", "wood", "glass")

    # 8) Tuple can be used as a dictionary key.
    product_key = ("buildco", "cement", "DE")
    product_lookup = {
        product_key: "Cement A",
    }
    assert product_lookup[("buildco", "cement", "DE")] == "Cement A"


if __name__ == "__main__":
    run_tests()
    print("ok")
