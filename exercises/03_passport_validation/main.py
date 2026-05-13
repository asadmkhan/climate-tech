from passport_validation import (
    validate_passports,
    normalize_products,
    deduplicate_products,
)

records = [
    {
        "id": "p1",
        "name": "Cement A",
        "manufacturer": "BuildCo",
        "category": "cement",
        "declared_unit": "kg",
        "standard": "EN15804+A2",
        "lifecycle_boundary": "A1-A3",
        "co2": 120.5,
        "verified": True,
        "program_operator": "IBU",
    },
    {
        "id": "p2",
        "name": "",
        "manufacturer": "BuildCo",
        "category": "cement",
        "declared_unit": "kg",
        "standard": "EN15804+A2",
        "lifecycle_boundary": "A1-A3",
        "co2": 98.2,
        "verified": True,
        "program_operator": "INIES",
    },
    {
        "id": "p3",
        "name": "Steel A",
        "manufacturer": "SteelWorks",
        "category": "steel",
        "declared_unit": "kg",
        "standard": "EN15804+A2",
        "lifecycle_boundary": "A1-A3",
        "co2": None,
        "verified": "yes",
        "program_operator": "",
    },
    {
        "id": "p4",
        "name": "Wood A",
        "manufacturer": "Timber GmbH",
        "category": "wood",
        "declared_unit": "kg",
        "standard": "EN15804+A2",
        "lifecycle_boundary": "A1-A3",
        "co2": -10,
        "verified": True,
        "program_operator": "EPD Norge",
    },
]


validate_passports(records)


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

# normalize_products(products)
deduplicate_products(products)
