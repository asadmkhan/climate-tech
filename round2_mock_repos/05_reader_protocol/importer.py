from models import (
    ImportErrorCode,
    ImportErrorRecord,
    ImportResult,
    ImportedProduct,
    ProductReader,
    ProductWarning,
    RawProductRecord,
)

unit_group = {
    "kg": "mass",
    "g": "mass",
    "t": "mass",
    "m2": "area",
    "sqm": "area",
    "m3": "volume",
    "piece": "item",
    "unit": "item",
}


def import_products(reader: ProductReader) -> ImportResult:
    products: list[RawProductRecord] = reader.read()

    import_result: ImportResult = ImportResult([], [])

    for product in products:
        warnings: list[ProductWarning] = []
        prod_id = (product.id or "").strip()
        prod_name = (product.name or "").strip()
        prod_cat = (product.category or "").strip()

        prod_unit = (product.declared_unit or "").strip().lower()
        prod_source = (product.source or "").strip()

        is_gwp_usable = (
            True if product.gwp is not None and product.gwp >= 0.0 else False
        )
        declared_unit_group = unit_group.get(prod_unit)

        if not prod_id:
            import_error = ImportErrorRecord(
                raw_id=None,
                code=ImportErrorCode.MISSING_REQUIRED_FIELD,
                details=["id"],
            )
            import_result.errors.append(import_error)

        elif not prod_name:
            import_error = ImportErrorRecord(
                raw_id=prod_id,
                code=ImportErrorCode.MISSING_REQUIRED_FIELD,
                details=["name"],
            )
            import_result.errors.append(import_error)

        elif not prod_cat:
            import_error = ImportErrorRecord(
                raw_id=prod_id,
                code=ImportErrorCode.MISSING_REQUIRED_FIELD,
                details=["category"],
            )
            import_result.errors.append(import_error)

        elif not prod_unit:
            import_error = ImportErrorRecord(
                raw_id=prod_id,
                code=ImportErrorCode.MISSING_REQUIRED_FIELD,
                details=["unit"],
            )
            import_result.errors.append(import_error)

        else:
            if declared_unit_group is None or not declared_unit_group:
                warnings.append(ProductWarning.UNKNOWN_UNIT)
            if not prod_source:
                warnings.append(ProductWarning.MISSING_SOURCE)

        if not is_gwp_usable:
            import_error = ImportErrorRecord(
                raw_id=prod_id,
                code=ImportErrorCode.INVALID_GWP,
                details=["gwp"],
            )
            import_result.errors.append(import_error)
        elif len(import_result.errors) == 0:
            imported_product = ImportedProduct(
                prod_id,
                prod_name,
                prod_cat,
                product.declared_unit.strip(),
                declared_unit_group,
                product.gwp,
                prod_source or "unknown",
                warnings,
            )
            import_result.products.append(imported_product)
    return import_result


# 1. Call `reader.read()` exactly once.
# 2. Preserve input order for successfully imported products.
# 3. Strip whitespace from string fields before validation and output.
# 4. `id`, `name`, `category`, and `declared_unit` are required.
# 5. If any required field is missing, skip that product and add an `ImportErrorRecord`.
# 6. GWP is usable when it is not `None` and is not negative. `0.0` is valid.
# 7. If GWP is missing or negative, skip that product and add an `ImportErrorRecord`.
# 8. Normalize the declared unit into a unit group.
# 9. Unknown declared units should not skip the product, but should add `ProductWarning.UNKNOWN_UNIT`.
# 10. If `source` is `None` or empty after stripping, use `"unknown"` and add `ProductWarning.MISSING_SOURCE`.
# 11. Return imported products and errors in an `ImportResult`.
