from datetime import date

from models import (
    ComparabilityBlocker,
    ComparabilityResult,
    ComparabilityWarning,
    ProductEPD,
)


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
    "piece": "item",
    "unit": "item",
}


def compare_products(
    base: ProductEPD,
    candidates: list[ProductEPD],
    reference_date: date,
) -> list[ComparabilityResult]:

    comparabilityResult: list[ComparabilityResult] = []
    for candidate in candidates:
        blockers: list[ComparabilityBlocker] = []
        warnings: list[ComparabilityWarning] = []
        is_comparable: bool = True
        score: float = 100

        is_base_category_same = (
            candidate.category.strip().lower() == base.category.strip().lower()
        )

        if not is_base_category_same:
            blockers.append(ComparabilityBlocker.CATEGORY_MISMATCH)
            is_comparable = False

        is_intent_use_same = (
            candidate.intended_use.strip().lower() == base.intended_use.strip().lower()
        )

        if not is_intent_use_same:
            blockers.append(ComparabilityBlocker.INTENDED_USE_MISMATCH)
            is_comparable = False

        is_same_unit_group = check_unit_group(
            base.declared_unit, candidate.declared_unit
        )

        if not is_same_unit_group:
            blockers.append(ComparabilityBlocker.DECLARED_UNIT_INCOMPATIBLE)
            is_comparable = False

        is_candiate_epd_expired = candidate.valid_until < reference_date

        if is_candiate_epd_expired:
            blockers.append(ComparabilityBlocker.EXPIRED_EPD)
            is_comparable = False

        is_base_gwp_usable = base.gwp is not None and base.gwp > 0.0
        is_cand_gwp_usable = candidate.gwp is not None and candidate.gwp > 0.0
        is_gwp_usable = is_base_gwp_usable and is_cand_gwp_usable

        if not is_gwp_usable:
            blockers.append(ComparabilityBlocker.MISSING_GWP)
            is_comparable = False

        is_valid_stages = True if "A1-A3" in candidate.stages else False

        if not is_valid_stages:
            blockers.append(ComparabilityBlocker.MISSING_REQUIRED_STAGE)
            is_comparable = False

        if not is_comparable:
            score = 0.0
            comp_result: ComparabilityResult = ComparabilityResult(
                candidate.id, candidate.name, is_comparable, score, blockers, []
            )
            comparabilityResult.append(comp_result)
        else:
            is_same_region = candidate.region == base.region

            if not is_same_region:
                warnings.append(ComparabilityWarning.DIFFERENT_REGION)
                score -= 5

            is_same_pcr = candidate.pcr == base.pcr

            if not is_same_pcr:
                warnings.append(ComparabilityWarning.DIFFERENT_PCR)
                score -= 10

            is_ref_year_valid = abs(candidate.reference_year - base.reference_year) <= 5

            if not is_ref_year_valid:
                warnings.append(ComparabilityWarning.OLD_REFERENCE_YEAR)
                score -= 10

            is_stage_scope_same = candidate.stages == base.stages

            if not is_stage_scope_same:
                warnings.append(ComparabilityWarning.STAGE_SCOPE_DIFFERS)
                score -= 5

            gwp_diff_perc = (abs(candidate.gwp - base.gwp) / base.gwp) * 100
            gwp_to_deduct = gwp_diff_perc // 10
            score -= gwp_to_deduct
            comp_result: ComparabilityResult = ComparabilityResult(
                candidate.id, candidate.name, is_comparable, score, blockers, warnings
            )
            comparabilityResult.append(comp_result)

    return comparabilityResult


def check_unit_group(base_unit: str, cand_unit: str) -> bool:
    base_unit_group = unit_group.get(base_unit)
    cand_unit_group = unit_group.get(cand_unit)
    return base_unit_group == cand_unit_group
