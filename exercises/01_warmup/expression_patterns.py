products = [
    {
        "id": "p1",
        "name": "Cement A",
        "category": "cement",
        "co2": 120.5,
        "verified": True,
    },
    {
        "id": "p2",
        "name": "Cement B",
        "category": "cement",
        "co2": 98.2,
        "verified": True,
    },
    {
        "id": "p3",
        "name": "Steel A",
        "category": "steel",
        "co2": 300.0,
        "verified": False,
    },
    {"id": "p4", "name": "Wood A", "category": "wood", "co2": 30.0, "verified": True},
]

products_for_group = [
    {
        "id": "p1",
        "name": "Cement A",
        "category": "cement",
        "co2": 120.5,
        "verified": True,
    },
    {
        "id": "p2",
        "name": "Cement B",
        "category": "cement",
        "co2": 98.2,
        "verified": True,
    },
    {
        "id": "p3",
        "name": "Steel A",
        "category": "steel",
        "co2": 300.0,
        "verified": False,
    },
    {"id": "p4", "name": "Wood A", "category": "wood", "co2": 30.0, "verified": True},
]

products_dictionary_comprehension = [
    {
        "id": "p1",
        "name": "Cement A",
        "category": "cement",
        "co2": 120.5,
        "verified": True,
    },
    {
        "id": "p2",
        "name": "Cement B",
        "category": "cement",
        "co2": 98.2,
        "verified": True,
    },
    {
        "id": "p3",
        "name": "Steel A",
        "category": "steel",
        "co2": 300.0,
        "verified": False,
    },
    {"id": "p4", "name": "Wood A", "category": "wood", "co2": 30.0, "verified": True},
]

sum_products = [
    {
        "id": "p1",
        "name": "Cement A",
        "category": "cement",
        "co2": 120.5,
        "verified": True,
    },
    {
        "id": "p2",
        "name": "Cement B",
        "category": "cement",
        "co2": 98.2,
        "verified": True,
    },
    {
        "id": "p3",
        "name": "Steel A",
        "category": "steel",
        "co2": 300.0,
        "verified": False,
    },
    {"id": "p4", "name": "Wood A", "category": "wood", "co2": 30.0, "verified": True},
]

products_filter = [
    {"id": "p1", "name": "Cement A", "co2": 120.5, "verified": True},
    {"id": "p2", "name": "Cement B", "co2": 98.2, "verified": True},
    {"id": "p3", "name": "Steel A", "co2": 300.0, "verified": False},
    {"id": "p4", "name": "Wood A", "co2": 30.0, "verified": True},
]


def show_verified():
    verified_products = [product["name"] for product in products if product["verified"]]
    print(verified_products)


def unique_categories():
    unique_cat = set([cat["category"] for cat in products_for_group])
    # unique_cat = {cat["category"] for cat in products_for_group} better version
    print(unique_cat)


def dictionary_comprehension():
    dict_comp_final: dict[str, str] = {
        cat["id"]: cat["name"] for cat in products_dictionary_comprehension
    }
    print(dict_comp_final)


def gen_expression():
    sum_co2 = sum(prod["co2"] for prod in sum_products if prod["verified"])
    print(sum_co2)


def product_filter():
    filtered_product = {p["id"]: p["name"] for p in products_filter if p["co2"] < 100}
    print(filtered_product)


def product_filter_status():
    filtered_product = {
        p["id"]: "low" if p["co2"] < 100 else "high" for p in products_filter
    }
    print(filtered_product)
