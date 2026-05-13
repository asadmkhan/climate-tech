# Engineering Challenge: Competitor Product Matching

## Context

Emidat helps building material manufacturers turn verified environmental product data into business value.

One customer manufactures a construction product and wants to understand how it compares against competing products in the market. Your task is to select which competitor products are fair to compare against the customer's base product.

This is not only a CO2 sorting problem. A product with a lower GWP value is not useful for comparison if it is not technically comparable.

## Task

Implement `find_competitor_matches` in `matcher.py`.

The function receives:

- one base `Product`
- a list of candidate `Product` records
- a `reference_date`

It should return a list of `MatchResult` objects.

## Matching Rules

A candidate must pass all hard comparability checks:

1. Same `category`
2. Same `intended_use`
3. Compatible `declared_unit`
4. Candidate EPD is not expired
5. Candidate has a usable `gwp`

If a candidate fails any hard check, exclude it from the result.

## Unit Compatibility

The following declared units are compatible:

| Unit group | Units |
|---|---|
| mass | `kg`, `g`, `t` |
| area | `m2` |
| volume | `m3` |
| item | `piece`, `unit` |

Examples:

- `kg` and `g` are compatible
- `kg` and `m2` are not compatible
- unknown units are not compatible

## Expiry Rule

An EPD is expired only if `valid_until` is before `reference_date`.

If `valid_until == reference_date`, it is still valid.

## Warnings

Return warnings for candidates that are still comparable but less ideal:

| Warning | Meaning |
|---|---|
| `different_region` | Candidate region differs from base region |
| `old_reference_year` | Candidate reference year differs from base by more than 5 years |
| `different_pcr` | Candidate PCR differs from base PCR |

The reference-year check must work in both directions.

For example, if base year is `2024`, both `2018` and `2030` should trigger the warning.

## Match Score

Each included candidate should have a `score`.

Start from `100`.

Subtract:

- `10` for different region
- `15` for old reference year
- `20` for different PCR
- `1` point for every full 10 percent GWP difference from the base product

The score cannot go below `0`.

## Sorting

Return matches sorted by:

1. Highest score first
2. Lowest candidate GWP second
3. Candidate name alphabetically third

## Important Edge Cases

Your solution should not crash when:

- the candidate list is empty
- a candidate has `gwp=None`
- a candidate has an unknown declared unit
- a candidate has `valid_until` equal to the reference date
- a candidate is more than 5 years newer than the base product

## What We Are Looking For

- clear domain reasoning
- simple, readable Python
- safe handling of missing/unknown data
- focused helper functions where useful
- passing tests

