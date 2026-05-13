# Engineering Challenge: Unit Normalization

## Context

Emidat works with environmental product data from different sources. The same unit can appear in many forms:

- `kg`
- `kilogram`
- `KG`
- `kg CO2 eq`
- provider-specific UUIDs
- values with extra spaces

Before products can be compared or shown in an application, units need to be normalized into a consistent internal form.

This challenge focuses on a small part of that process.

## Task

Implement `normalize_unit_records()` in `normalizer.py`.

The function receives:

- a list of `RawUnitRecord`
- a `UnitMapper`

It should return a list of `NormalizedUnitRecord`.

## Protocol

The mapper follows this protocol:

```python
class UnitMapper(Protocol):
    def map(self, value: str) -> str | None:
        ...
```

The implementation should not care what concrete mapper class it receives.

It only relies on the mapper having a compatible `map()` method.

## Normalization Rules

For each input record:

1. Strip whitespace from `raw_unit` before mapping.
2. Ask the mapper to map the cleaned raw unit.
3. If the raw unit cannot be mapped and `fallback_unit` exists, try the fallback unit.
4. If the fallback unit is used, add `UnitWarning.USED_FALLBACK`.
5. If `raw_unit` is `None` or empty after stripping, add `UnitWarning.EMPTY_RAW_UNIT`.
6. If no normalized unit can be found, add `UnitWarning.UNKNOWN_UNIT`.
7. Return one output record per input record.
8. Keep output records in the same order as input records.

## Unit Groups

After a unit is normalized, assign a `unit_group`.

| Unit group | Normalized units |
|---|---|
| `mass` | `kg`, `g`, `t` |
| `area` | `m2` |
| `volume` | `m3` |
| `item` | `piece`, `unit` |
| `impact` | `kgCO2e`, `tCO2e`, `kgSO2e`, `kgPO4e` |

If the normalized unit is not known, the `unit_group` should be `None` and the result should include `UnitWarning.UNKNOWN_UNIT`.

## Important Edge Cases

Your solution should not crash when:

- the input list is empty
- `raw_unit` is `None`
- `raw_unit` is empty or only spaces
- both raw and fallback units are unknown
- the mapper returns a normalized unit that has no known group

## What We Are Looking For

- understanding Protocol as a behavior contract
- safe string handling
- simple fallback logic
- no dependency on test fixtures inside production code
- readable Python
- focused tests

