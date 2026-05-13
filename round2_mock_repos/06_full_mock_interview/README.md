# Engineering Challenge: Comparable Alternatives Search

## Context

Emidat helps building material manufacturers turn verified environmental product data into useful workflows.

One application-layer workflow is finding comparable lower-impact alternatives for a selected product. The system should not only return products. It should explain why products are comparable, why some products were rejected, and what soft warnings still apply.

This challenge combines several themes:

- product search
- comparability rules
- unit compatibility
- environmental impact scoring
- filters
- explainable warnings and blockers

## Task

Implement `find_comparable_alternatives()` in `alternatives.py`.

The function receives:

- a `base_product_id`
- a list of `ProductRecord`
- an `AlternativeFilters`
- a `reference_date`

It should return an `AlternativeSearchResult`.

## Result Shape

The result contains:

- `alternatives`: comparable products, sorted for display
- `rejected`: products that were considered but failed hard rules
- `errors`: search-level errors, such as base product not found

The base product itself should never appear as an alternative or rejected candidate.

## Base Product

Find the base product by exact `id`.

If the base product cannot be found:

- return no alternatives
- return no rejected products
- add a `SearchError` with `SearchErrorCode.BASE_PRODUCT_NOT_FOUND`

## Hard Comparability Rules

For each non-base candidate, add blockers for every hard rule that fails:

1. Category must match the base category.
2. Intended use must match the base intended use.
3. Declared unit must be compatible by unit group.
4. Candidate EPD is expired when `candidate.valid_until < reference_date`.
5. Base and candidate must both have usable GWP values.
6. A usable GWP value is not `None` and is not negative. `0.0` is valid.
7. Candidate must include the required lifecycle stage `A1-A3`.
8. If `filters.include_unverified` is `False`, unverified candidates are rejected.
9. If `filters.region` is set, candidate region must match the filter.
10. If `filters.max_gwp` is set, candidate GWP must be less than or equal to it.

If a candidate has blockers:

- add it to `rejected`
- do not calculate warnings
- do not add it to `alternatives`

## String Rules

Compare string fields after stripping whitespace and lowercasing.

This applies to:

- category
- intended use
- declared unit
- region
- PCR

Output display strings should keep the original product strings.

## Unit Groups

Declared units are compatible when both units map to the same group.

| Unit group | Units |
|---|---|
| `mass` | `kg`, `g`, `t` |
| `area` | `m2`, `sqm` |
| `volume` | `m3` |
| `item` | `piece`, `unit` |

If either unit is unknown, the units are not compatible.

## Warnings

For comparable candidates, calculate warnings:

- `DIFFERENT_REGION` when candidate region differs from base region
- `DIFFERENT_PCR` when candidate PCR differs from base PCR
- `OLD_REFERENCE_YEAR` when absolute reference year difference is greater than `5`
- `STAGE_SCOPE_DIFFERS` when lifecycle stages are not exactly the same
- `UNVERIFIED_PRODUCT` when the candidate is unverified but `filters.include_unverified` is `True`

## Score

Comparable candidates start with a score of `100`.

Deduct:

- `5` points for `DIFFERENT_REGION`
- `10` points for `DIFFERENT_PCR`
- `10` points for `OLD_REFERENCE_YEAR`
- `5` points for `STAGE_SCOPE_DIFFERS`
- `15` points for `UNVERIFIED_PRODUCT`
- GWP difference penalty: subtract `1` point for every full `10%` difference from the base GWP

Example:

```python
base.gwp = 100
candidate.gwp = 135
percent difference = 35%
full 10% blocks = 3
penalty = 3
```

If base GWP is `0.0`:

- candidate GWP `0.0` has no GWP penalty
- any candidate GWP greater than `0.0` gets a GWP penalty of `100`

The final score should be an integer and should never be below `0`.

## Sorting And Limit

Sort alternatives by:

1. highest score
2. lowest GWP
3. product name alphabetically

Then apply `filters.limit`.

Rejected products should keep the same order as the input catalog.

## Important Edge Cases

Your solution should not crash when:

- product list is empty
- base product is missing
- candidate list has unknown units
- string fields contain extra spaces or different casing
- GWP is `0.0`
- GWP is `None`
- GWP is negative
- candidate has extra lifecycle stages
- candidate has no lifecycle stages
- limit is larger than the number of alternatives

## What We Are Looking For

- clean hard blocker vs soft warning separation
- safe string handling
- safe numeric handling
- explainable result objects
- stable sorting
- no dependency on test fixtures inside production code
- readable Python
- focused tests
