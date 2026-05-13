# Engineering Challenge: Category Mapping

## Context

Emidat receives construction product data from many sources. Product categories often arrive as provider-specific labels:

- `Ready-mix concrete`
- `Concrete / C30/37`
- `Thermal insulation board`
- `rebar steel`
- `CLT panel`
- empty values
- vague values like `building material`

Before products can be searched, benchmarked, or compared, these labels need to be mapped into canonical internal categories.

This challenge focuses on a small part of that process.

## Task

Implement `map_product_categories()` in `category_mapper.py`.

The function receives:

- a list of `RawProductCategory`
- a `CategoryMapper`

It should return a list of `MappedProductCategory`.

## Protocol

The mapper follows this protocol:

```python
class CategoryMapper(Protocol):
    def map(self, value: str) -> CategoryMatch | None:
        ...
```

The implementation should not care what concrete mapper class it receives.

It only relies on the mapper having a compatible `map()` method.

## Mapping Rules

For each input product:

1. Strip whitespace from `raw_category` before mapping.
2. Ask the mapper to map the cleaned raw category.
3. If the raw category cannot be mapped and `fallback_category` exists, try the fallback category.
4. If the fallback category is used, add `CategoryWarning.USED_FALLBACK`.
5. If `raw_category` is `None` or empty after stripping, add `CategoryWarning.EMPTY_CATEGORY`.
6. If no mapped category can be found, add `CategoryWarning.UNKNOWN_CATEGORY`.
7. If the mapper returns a category that has no known group, set `category_group` to `None` and add `CategoryWarning.UNKNOWN_CATEGORY`.
8. If the mapped confidence is below `0.75`, keep the mapped category but add `CategoryWarning.LOW_CONFIDENCE`.
9. Return one output record per input product.
10. Keep output records in the same order as input records.

Fallback should only be used when the mapper returns `None`.

## Category Groups

After a category is mapped, assign a `category_group`.

| Category group | Canonical categories |
|---|---|
| `mineral` | `concrete`, `cement`, `mortar` |
| `envelope` | `insulation`, `gypsum_board`, `acoustic_panel` |
| `metal` | `steel`, `aluminum` |
| `bio_based` | `timber`, `clt` |
| `finish` | `paint`, `adhesive`, `sealant` |

If the canonical category is not known, the `category_group` should be `None` and the result should include `CategoryWarning.UNKNOWN_CATEGORY`.

## Important Edge Cases

Your solution should not crash when:

- the input list is empty
- `raw_category` is `None`
- `raw_category` is empty or only spaces
- both raw and fallback categories are unknown
- the mapper returns a category that has no known group
- the mapper returns a low-confidence match

## What We Are Looking For

- understanding Protocol as a behavior contract
- safe string handling
- clear fallback logic
- preserving raw source data
- no dependency on test fixtures inside production code
- readable Python
- focused tests
