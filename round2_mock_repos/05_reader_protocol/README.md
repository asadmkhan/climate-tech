# Engineering Challenge: Reader Protocol

## Context

Emidat receives environmental product data from different sources. One source might provide JSON-like records, another might parse XML, and another might read from an API.

The application layer should not need to know where the records came from. It should depend on a behavior contract:

```python
class ProductReader(Protocol):
    def read(self) -> list[RawProductRecord]:
        ...
```

This challenge focuses on using a `Protocol` to import raw product records into normalized application records.

## Task

Implement `import_products()` in `importer.py`.

The function receives:

- a `ProductReader`

It should return an `ImportResult`.

## Protocol

The reader follows this protocol:

```python
class ProductReader(Protocol):
    def read(self) -> list[RawProductRecord]:
        ...
```

Your implementation should not care what concrete reader class it receives.

It only relies on the reader having a compatible `read()` method.

## Import Rules

For each raw product record:

1. Call `reader.read()` exactly once.
2. Preserve input order for successfully imported products.
3. Strip whitespace from string fields before validation and output.
4. `id`, `name`, `category`, and `declared_unit` are required.
5. If any required field is missing, skip that product and add an `ImportErrorRecord`.
6. GWP is usable when it is not `None` and is not negative. `0.0` is valid.
7. If GWP is missing or negative, skip that product and add an `ImportErrorRecord`.
8. Normalize the declared unit into a unit group.
9. Unknown declared units should not skip the product, but should add `ProductWarning.UNKNOWN_UNIT`.
10. If `source` is `None` or empty after stripping, use `"unknown"` and add `ProductWarning.MISSING_SOURCE`.
11. Return imported products and errors in an `ImportResult`.

## Unit Groups

| Unit group | Units |
|---|---|
| `mass` | `kg`, `g`, `t` |
| `area` | `m2`, `sqm` |
| `volume` | `m3` |
| `item` | `piece`, `unit` |

If a declared unit is unknown:

- keep the cleaned `declared_unit`
- set `unit_group` to `None`
- add `ProductWarning.UNKNOWN_UNIT`

## Error Codes

Use these error codes:

- `MISSING_REQUIRED_FIELD`
- `INVALID_GWP`

For `MISSING_REQUIRED_FIELD`, include the names of all missing fields in `details`.

For `INVALID_GWP`, include `"gwp"` in `details`.

## Important Edge Cases

Your solution should not crash when:

- the reader returns an empty list
- string fields are `None`
- string fields contain only spaces
- GWP is `0.0`
- GWP is negative
- declared unit has different casing or extra spaces
- declared unit is unknown
- source is missing

## What We Are Looking For

- understanding Protocol as a behavior contract
- calling the reader once
- safe string handling
- clear validation
- preserving useful warnings
- no dependency on test fixtures inside production code
- readable Python
- focused tests
