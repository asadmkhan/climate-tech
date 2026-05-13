from datetime import date

from models import (
    AlternativeBlocker,
    AlternativeFilters,
    AlternativeSearchResult,
    ProductRecord,
    RejectedCandidate,
    SearchError,
    SearchErrorCode,
)


# | Unit group | Units |
# |---|---|
# | `mass` | `kg`, `g`, `t` |
# | `area` | `m2`, `sqm` |
# | `volume` | `m3` |
# | `item` | `piece`, `unit` |

unit_group = {
    "kg": "mass",
    "g": "mass",
    "t": "mass",
    "m2": "area",
    "sqm": "area",
    "m3": "volume",
    "piece": "piece",
    "unit": "unit",
}


def find_comparable_alternatives(
    base_product_id: str,
    products: list[ProductRecord],
    filters: AlternativeFilters,
    reference_date: date,
) -> AlternativeSearchResult:

    alternativeSearchResult: AlternativeSearchResult = AlternativeSearchResult()
    base_product = next((p for p in products if p.id == base_product_id), None)
    if base_product:
        for prod in products:
            rejected: RejectedCandidate = RejectedCandidate(prod.id, prod.name)
            is_base_cat_matched = (
                base_product.category.strip().lower() == prod.category.strip().lower()
            )

            if not is_base_cat_matched:
                rejected.blockers.append(AlternativeBlocker.CATEGORY_MISMATCH)

            is_intent_matched = (
                base_product.intended_use.strip().lower()
                == prod.intended_use.strip().lower()
            )

            if not is_intent_matched:
                rejected.blockers.append(AlternativeBlocker.INTENDED_USE_MISMATCH)

            is_unit_group_matched = unit_group.get(
                base_product.declared_unit.strip().lower()
            ) == unit_group.get(prod.declared_unit.strip().lower())

            if not is_unit_group_matched:
                rejected.blockers.append(AlternativeBlocker.DECLARED_UNIT_INCOMPATIBLE)

            is_epd_expired = prod.valid_until < reference_date

            if is_epd_expired:
                rejected.blockers.append(AlternativeBlocker.EXPIRED_EPD)

            is_base_gwp_usable = (
                True
                if base_product.gwp is not None and base_product.gwp >= 0.0
                else False
            )
            is_prod_gwp_usable = (
                True if prod.gwp is not None and prod.gwp >= 0.0 else False
            )
            does_prod_include_required_lcs = True if "A1-A3" in prod.stages else False

            should_reject_unverified_cand = filters.include_unverified

            is_region_matched = (
                prod.region.strip().lower() == filters.region.strip().lower()
            )
            is_max_gwp_valid = filters.max_gwp <= prod.gwp

    else:
        search_error = SearchError(
            SearchErrorCode.BASE_PRODUCT_NOT_FOUND, "Base product was not found."
        )
        return AlternativeSearchResult(base_product_id, [], [], [search_error])


#     For each non-base candidate, add blockers for every hard rule that fails:

# 1. Category must match the base category.
# 2. Intended use must match the base intended use.
# 3. Declared unit must be compatible by unit group.
# 4. Candidate EPD is expired when `candidate.valid_until < reference_date`.
# 5. Base and candidate must both have usable GWP values.
# 6. A usable GWP value is not `None` and is not negative. `0.0` is valid.
# 7. Candidate must include the required lifecycle stage `A1-A3`.
# 8. If `filters.include_unverified` is `False`, unverified candidates are rejected.
# 9. If `filters.region` is set, candidate region must match the filter.
# 10. If `filters.max_gwp` is set, candidate GWP must be less than or equal to it.
