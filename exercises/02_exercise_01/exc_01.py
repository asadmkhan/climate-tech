from collections import Counter, defaultdict
from itertools import groupby
from operator import attrgetter, itemgetter
from copy import deepcopy


products = [
    {
        "id": "p1",
        "name": "Cement A",
        "category": "cement",
        "region": "DE",
        "co2": 120.5,
        "verified": True,
    },
    {
        "id": "p2",
        "name": "Cement B",
        "category": "cement",
        "region": "FR",
        "co2": 98.2,
        "verified": True,
    },
    {
        "id": "p3",
        "name": "Steel A",
        "category": "steel",
        "region": "DE",
        "co2": 300.0,
        "verified": False,
    },
    {
        "id": "p4",
        "name": "Wood A",
        "category": "wood",
        "region": "AT",
        "co2": 30.0,
        "verified": True,
    },
    {
        "id": "p5",
        "name": "Broken Product",
        "category": "cement",
        "region": "DE",
        "co2": None,
        "verified": True,
    },
]


def group_by_category():

    final_group: dict[str, list[object]] = defaultdict(list)

    for prod in products:
        key = prod["category"]
        if prod["co2"] is not None:
            final_group[key].append(prod)

    final_result: list = []

    for key, val in final_group.items():
        count = len(val)
        sm = sum(p["co2"] for p in val)
        lowest = min(val, key=lambda p: p["co2"])

        new_obj = {
            "category": key,
            "average_co2": sm / count,
            "count": count,
            "lowest_product": lowest["name"],
        }
        final_result.append(new_obj)

    print(final_result)


def mut_example():
    team_a = [
        {
            "name": "alice",
            "age": 30,
        },
        {
            "name": "bob",
            "age": 20,
        },
    ]

    team_b = [person for person in team_a]
    team_b[0]["age"] += 1
    print(team_a[0]["age"])


def deep_copy():
    team_a = [
        {
            "name": "alice",
            "age": 30,
        },
        {
            "name": "bob",
            "age": 20,
        },
    ]

    team_b = [person for person in team_a]

    team_a_deep_copy: list = []
    team_b_deep_copy = deepcopy(team_b)

    for person in team_a:
        d_c = {"name": person["name"], "age": person["age"]}
        team_a_deep_copy.append(d_c)

    team_b[0]["age"] += 1
    print(team_a[0]["age"])
    print(team_b[0]["age"])
    print(team_a_deep_copy[0]["age"])
    print(team_b_deep_copy[0]["age"])


def sorting_example():
    team_a = [
        {
            "name": "alice",
            "age": 30,
        },
        {
            "name": "bob",
            "age": 20,
        },
    ]

    srt1 = sorted(team_a, key=itemgetter("age"))
    srt_lambda = sorted(team_a, key=lambda item: item["age"])
    print(srt1)
    print(srt_lambda)


def lambda_filter():
    lam_filter = list(filter(lambda item: item["verified"], products))
    non_lam_filter = [p for p in products if p["verified"]]

    lam_slc = list(map(lambda item: item["name"], products))

    cond = {p["id"]: "ver" if p["verified"] else "not verified" for p in products}

    p = {"name": "asad", "age": 12}
    pr = p.get("name")
    print(pr)
    print(lam_filter)
    print(non_lam_filter)
    print(lam_slc)
    print(cond)
