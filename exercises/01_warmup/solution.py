from collections import defaultdict
from dataclasses import dataclass
from itertools import groupby
from operator import attrgetter


@dataclass
class Product:
    name: str
    category: str
    gwp: float


def group_by_category(product: list[Product]) -> dict[str, list[Product]]:
    grp: dict[str, list[Product]] = defaultdict(list)

    for p in product:
        grp[p.category].append(p)

    return grp


def group_by_category_agg(product: list[Product]) -> dict[str, dict[str, float]]:
    dic_prod: dict[str, dict[str, float]] = {}
    group = group_by_category(product)

    for grp in group:
        obj: dict[str, float] = {}
        count = len(group[grp])
        s = sum(g.gwp for g in group[grp])
        avg = s / count
        obj["count"] = count
        obj["total_gwp"] = s
        obj["avg_gwp"] = avg

        dic_prod[grp] = obj

    return dic_prod


def test_method():
    products = [
        {
            "id": "p1",
            "name": "Cement A",
            "manufacturer": "BuildCo",
            "region": "DE",
            "co2": 120.5,
            "verified": True,
            "published_at": "2024-01-10",
        },
        {
            "id": "p2",
            "name": " cement a ",
            "manufacturer": "buildco",
            "region": "DE",
            "co2": 110.0,
            "verified": True,
            "published_at": "2025-03-12",
        },
        {
            "id": "p3",
            "name": "Steel A",
            "manufacturer": "SteelWorks",
            "region": "DE",
            "co2": 300.0,
            "verified": False,
            "published_at": "2025-01-01",
        },
        {
            "id": "p4",
            "name": "Steel A",
            "manufacturer": "SteelWorks",
            "region": "DE",
            "co2": 280.0,
            "verified": True,
            "published_at": "2024-12-01",
        },
        {
            "id": "p5",
            "name": "Wood A",
            "manufacturer": "Timber GmbH",
            "region": "AT",
            "co2": None,
            "verified": True,
            "published_at": "2025-02-20",
        },
    ]

    res = [p for p in products if p["verified"] == True]
    dict_ = {p["id"]: p["name"] for p in products if p["verified"] == True}
    print(dict_)
