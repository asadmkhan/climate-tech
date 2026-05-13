# "id"
# "name"
# "manufacturer"
# "category"
# "declared_unit"
# "standard"
# "lifecycle_boundary"
# "program_operator"

# co2 is required
# co2 must be numeric
# co2 must be >= 0
# verified must be boolean

# p1 -> valid True, errors []
# p2 -> name is required
# p3 -> co2 is required, co2 must be numeric, verified must be boolean, program_operator is required
# p4 -> co2 must be >= 0

# Rules

# Return a list of validation result dictionaries.
# Do not stop at the first error. Collect all errors per record.
# Use helper function if useful.
# Add at least 3 asserts.
# Do not use AI while solving.


from dataclasses import dataclass


@dataclass
class validateion_rule:
    id: str
    valid: bool
    error: list[str]


def validate_passports(records: list[dict]):
    dicError: list[validateion_rule] = []

    for rec in records:
        id = rec.get("id")
        name = rec.get("name")
        manufacturer = rec.get("manufacturer")
        category = rec.get("category")
        declared_unit = rec.get("declared_unit")
        standard = rec.get("standard")
        lifecycle_boundary = rec.get("lifecycle_boundary")
        program_operator = rec.get("program_operator")
        co2 = rec.get("co2")
        verified = rec.get("verified")

        validation: validateion_rule = validateion_rule(id, True, [])

        if id is None or id == "":
            err = {"id": "id is required"}
            validation.error.append(err)

        if name is None or name == "":
            err = {"id": "id is required"}
            validation.error.append(err)

        if co2 is None or co2 == "":
            err = {"id": "co2 is required"}
            validation.error.append(err)

        if program_operator is None or co2 == "":
            err = {"id": "program_operator is required"}
            validation.error.append(err)

        if not is_number(co2):
            err = {"id": "co2 must be a number"}
            validation.error.append(err)

        if not is_number(co2) and is_number(co2) < 0:
            err = {"id": "co2 must be >= 0"}
            validation.error.append(err)

        if not is_bool(verified):
            err = {"id": "verified must be boolean"}
            validation.error.append(err)

        if len(validation.error) > 0:
            validation.valid = False

        dicError.append(validation)

    print(dicError)


# Prefer verified == True
# Prefer records with numeric co2
# Prefer latest published_at
# If still tied, prefer lower co2


def normalize_products(products: list[dict]):

    keys = set([p["name"].strip().lower() for p in products])
    final_list: list[dict] = []

    for key in keys:
        dup_items = [p for p in products if p["name"].strip().lower() == key]
        if len(dup_items) > 1:
            ver_item = [
                item
                for item in dup_items
                if item["verified"] and is_number(item["co2"])
            ]
            latest_item = get_latest_date(ver_item)
            low_co2 = get_low_co2(latest_item)
            final_list.append(low_co2[0]["name"])
        else:
            final_list.append(dup_items[0]["name"])


def is_number(value) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def is_bool(value) -> bool:
    return isinstance(value, bool)


def get_latest_date(products: list[dict]) -> dict:
    latest = max(products, key=lambda item: item["published_at"])
    return latest


def get_low_co2(products: list[dict]) -> dict:
    products = [p for p in products if p["co2"] is not None]
    latest = min(
        products, key=lambda item: item["co2"] is not None and is_number(item["co2"])
    )
    return latest


def normalize_text(value) -> str:
    if value is None:
        return ""
    return str(value).strip().lower()


def duplicate_key(product: dict) -> tuple:
    return (
        normalize_text(product.get("name")),
        normalize_text(product.get("manufacturer")),
        normalize_text(product.get("region")),
    )


def record_rank(product: dict) -> tuple:
    co2 = product.get("co2")

    return (
        product.get("verified") is True,
        is_number(co2),
        product.get("published_at") or "",
        -co2 if is_number(co2) else float("-inf"),
    )


def deduplicate_products(products: list[dict]) -> list[dict]:
    best_by_key = {}

    for product in products:
        key = duplicate_key(product)

        if key not in best_by_key:
            best_by_key[key] = product
            continue

        current_best = best_by_key[key]

        if record_rank(product) > record_rank(current_best):
            best_by_key[key] = product

    return list(best_by_key.values())
