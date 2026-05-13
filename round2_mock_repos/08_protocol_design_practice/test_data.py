from models import ImportedProduct, ImportSummary, SourceError


LIST_RECORDS = [
    {
        "id": " p-001 ",
        "name": " Ready Mix Concrete ",
        "category": " Concrete ",
        "gwp": 120.0,
        "verified": True,
    },
    {
        "id": "p-002",
        "name": "Zero GWP Product",
        "category": "concrete",
        "gwp": 0.0,
        "verified": True,
    },
    {
        "id": "p-003",
        "name": "Unverified Product",
        "category": "concrete",
        "gwp": 50.0,
        "verified": False,
    },
    {
        "id": " ",
        "name": "Missing ID Product",
        "category": "concrete",
        "gwp": 20.0,
        "verified": True,
    },
]

SINGLE_RECORD = {
    "id": "p-010",
    "name": "API Cement",
    "category": "cement",
    "gwp": 95.0,
    "verified": True,
}

EXPECTED_RESULT = ImportSummary(
    products=[
        ImportedProduct(
            source_name="json-export",
            id="p-001",
            name="Ready Mix Concrete",
            category="Concrete",
            gwp=120.0,
        ),
        ImportedProduct(
            source_name="json-export",
            id="p-002",
            name="Zero GWP Product",
            category="concrete",
            gwp=0.0,
        ),
        ImportedProduct(
            source_name="manual-entry",
            id="p-010",
            name="API Cement",
            category="cement",
            gwp=95.0,
        ),
    ],
    errors=[
        SourceError(
            source_name="broken-api",
            message="API unavailable",
        )
    ],
    skipped_count=2,
)
