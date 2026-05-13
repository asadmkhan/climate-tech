from models import ImportedProduct, ImportSummary, SourceError
from sources import ProductSource


def import_products_from_sources(
    sources: list[ProductSource],
) -> ImportSummary:
    products: list[ImportedProduct] = []
    errors: list[SourceError] = []
    skipped_count = 0

    for source in sources:
        try:
            records = source.read()
        except Exception as exc:
            errors.append(
                SourceError(
                    source_name=source.source_name,
                    message=str(exc),
                )
            )
            continue

        for record in records:
            product_id = (record.get("id") or "").strip()
            name = (record.get("name") or "").strip()
            category = (record.get("category") or "").strip()
            gwp = record.get("gwp")
            verified = record.get("verified") is True

            has_required_fields = bool(product_id and name and category)
            has_valid_gwp = gwp is not None and gwp >= 0.0

            if not has_required_fields or not has_valid_gwp or not verified:
                skipped_count += 1
                continue

            products.append(
                ImportedProduct(
                    source_name=source.source_name,
                    id=product_id,
                    name=name,
                    category=category,
                    gwp=gwp,
                )
            )

    return ImportSummary(
        products=products,
        errors=errors,
        skipped_count=skipped_count,
    )
