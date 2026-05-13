# Engineering Challenge: Comparability V2

## Context

Emidat works with verified environmental product data from many sources. Users often want to compare a base product with alternative products, but not every product is safe to compare.

Some differences are hard blockers:

- different product category
- different intended use
- incompatible declared unit
- expired EPD
- missing environmental impact value
- missing required lifecycle stage

Other differences are softer signals. They do not prevent comparison, but they should reduce confidence or appear as warnings:

- different region
- different PCR
- old reference year
- different lifecycle stage scope

This challenge focuses on turning product data into an explainable comparability result.

## Task

Implement `compare_products()` in `comparability.py`.

The function receives:

- one base `ProductEPD`
- a list of candidate `ProductEPD`
- a `reference_date`

It should return one `ComparabilityResult` per candidate.

## Comparability Rules

For each candidate:

1. Return exactly one result per candidate.
2. Keep results in the same order as the input candidates.
3. Compare string fields after stripping whitespace and lowercasing.
4. Category must match the base category.
5. Intended use must match the base intended use.
6. Declared units must be compatible by unit group, not exact text.
7. Candidate EPD is expired when `candidate.valid_until < reference_date`.
8. Base and candidate must both have usable GWP values.
9. A usable GWP value is not `None` and is not negative. `0.0` is valid.
10. Candidate must include all required lifecycle stages.

## Required Lifecycle Stages

For this challenge, the required stage set is:

```python
{"A1-A3"}
```

The candidate can include extra stages, but it must include `A1-A3`.

## Unit Groups

Declared units are compatible when both units map to the same group.

| Unit group | Units |
|---|---|
| `mass` | `kg`, `g`, `t` |
| `area` | `m2`, `sqm` |
| `volume` | `m3` |
| `item` | `piece`, `unit` |

If either unit is unknown, the units are not compatible.

## Blockers

If any hard rule fails, add the matching blocker:

- `CATEGORY_MISMATCH`
- `INTENDED_USE_MISMATCH`
- `DECLARED_UNIT_INCOMPATIBLE`
- `EXPIRED_EPD`
- `MISSING_GWP`
- `MISSING_REQUIRED_STAGE`

If blockers exist:

- `is_comparable` should be `False`
- `score` should be `0`
- warnings do not need to be calculated

## Warnings

If there are no blockers, calculate warnings:

- `DIFFERENT_REGION` when regions differ
- `DIFFERENT_PCR` when PCR values differ
- `OLD_REFERENCE_YEAR` when absolute reference year difference is greater than `5`
- `STAGE_SCOPE_DIFFERS` when lifecycle stages are not exactly the same

## Score

Comparable products start with a score of `100`.

Deduct:

- `5` points for `DIFFERENT_REGION`
- `10` points for `DIFFERENT_PCR`
- `10` points for `OLD_REFERENCE_YEAR`
- `5` points for `STAGE_SCOPE_DIFFERS`
- GWP difference penalty: subtract `1` point for every full `10%` difference from the base GWP

Example:

```python
base.gwp = 100
candidate.gwp = 135
percent difference = 35%
full 10% blocks = 3
penalty = 3
```

The final score should never be below `0`.

## Important Edge Cases

Your solution should not crash when:

- the candidates list is empty
- string fields contain extra spaces or different casing
- declared unit is unknown
- base GWP is `0.0`
- candidate GWP is `0.0`
- GWP is `None`
- candidate has extra lifecycle stages
- candidate has no lifecycle stages

## What We Are Looking For

- clean hard-filter vs soft-warning separation
- safe string handling
- safe numeric handling
- explainable output
- no dependency on test fixtures inside production code
- readable Python
- focused tests
