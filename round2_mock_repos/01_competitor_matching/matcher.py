from datetime import date
from operator import attrgetter

from models import MatchResult, MatchWarning, Product


# | Unit group | Units |
# |---|---|
# | mass | `kg`, `g`, `t` |
# | area | `m2` |
# | volume | `m3` |
# | item | `piece`, `unit` |

unit_group = {
    "kg": "mass",
    "g": "mass",
    "t": "mass",
    "m2": "area",
    "m3": "volume",
    "piece": "item",
    "unit": "item",
}


def find_competitor_matches(
    base: Product,
    candidates: list[Product],
    reference_date: date,
) -> list[MatchResult]:

    match_result_list: list[MatchResult] = []

    for prod in candidates:
        warings: list[MatchWarning] = []
        score = 100
        is_cat_same = prod.category == base.category

        is_same_indended_use = prod.intended_use == base.intended_use

        is_declared_unit_compatible = is_product_same_unit_group(base, prod)

        is_epd_not_exp = prod.valid_until >= reference_date

        is_gwp_valid = prod.gwp is not None

        is_different_region = prod.region != base.region
        is_old_reference_year = abs(prod.reference_year - base.reference_year) > 5
        is_diff_pcr = prod.pcr != base.pcr
        is_base_gwp_valid = True if prod.gwp is not None else False

        if is_different_region:
            warings.append(MatchWarning.DIFFERENT_REGION)
            score -= 10
        if is_old_reference_year:
            warings.append(MatchWarning.OLD_REFERENCE_YEAR)
            score -= 15
        if is_diff_pcr:
            warings.append(MatchWarning.DIFFERENT_PCR)
            score -= 20
        if is_base_gwp_valid:
            try:
                if prod.gwp is None:
                    score = 0
                else:
                    score -= get_gwp_difference_point(base, prod)
            except Exception as ex:
                print(f"Error calculating GWP difference: {ex}")

        if (
            is_cat_same
            and is_same_indended_use
            and is_declared_unit_compatible
            and is_epd_not_exp
            and is_gwp_valid
        ):
            match: MatchResult = MatchResult(prod, score, warings)
            match_result_list.append(match)

    match_result_list = sorted(
        match_result_list,
        key=lambda item: (
            -item.score or 0,
            item.product.gwp or 0,
            item.product.name or "",
        ),
    )
    return match_result_list


def is_product_same_unit_group(base: Product, candidate: Product) -> bool:
    base_cat = unit_group.get(base.declared_unit)
    cand_cat = unit_group.get(candidate.declared_unit)
    return base_cat is not None and base_cat == cand_cat


def get_gwp_difference_point(base: Product, candidate: Product) -> int:
    point: int = 0
    diff = abs(base.gwp - candidate.gwp)
    perc_diff = (diff / base.gwp) * 100

    point = int(perc_diff // 10)

    return point


# Subtract:

# - `10` for different region
# - `15` for old reference year
# - `20` for different PCR
# - `1` point for every full 10 percent GWP difference from the base product


# | Warning | Meaning |
# |---|---|
# | `different_region` | Candidate region differs from base region |
# | `old_reference_year` | Candidate reference year differs from base by more than 5 years |
# | `different_pcr` | Candidate PCR differs from base PCR |

# 1. Same `category`
# 2. Same `intended_use`
# 3. Compatible `declared_unit`
# 4. Candidate EPD is not expired
# 5. Candidate has a usable `gwp`
