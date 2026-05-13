# Quick Protocol Practice: Product Reader Summary

## Time Limit

20 minutes.

## Context

Emidat may receive product data from different sources:

- JSON exports
- XML/ILCD readers
- API readers
- test fixture readers

The application logic should not care which concrete reader is used. It should only care that the reader has the required behavior.

This challenge is intentionally small and focused on `Protocol`.

## Task

Implement `summarize_products()` in `summary.py`.

The function receives:

- a list of `ProductReader`

It should return a `ProductSummaryResult`.

## Protocol

The reader follows this protocol:

```python
class ProductReader(Protocol):
    source_name: str

    def read(self) -> list[RawProduct]:
        ...
```

Your implementation should not care what concrete reader class it receives.

It should only use:

- `reader.source_name`
- `reader.read()`

## Rules

For each reader:

1. Call `reader.read()` exactly once.
2. Process readers in the same order they are provided.
3. If `reader.read()` raises an exception, add a `ReaderError` and continue with the next reader.
4. Do not use `isinstance(reader, SomeConcreteReader)`.
5. Do not import fixture readers from `test_data.py` into production code.

For each raw product returned by a successful reader:

1. Strip whitespace from `id` and `name`.
2. `id` and `name` are required.
3. GWP is valid when it is not `None` and is not negative. `0.0` is valid.
4. Only verified products should be included in `products`.
5. Invalid products should be skipped and counted in `skipped_count`.
6. Unverified products should be skipped and counted in `skipped_count`.
7. Keep included products in source/read order.

## Error Rules

Add `ReaderErrorCode.READ_FAILED` when a reader raises an exception.

The error should include:

- `source_name`
- `code`
- `message`

## Important Edge Cases

Your solution should not crash when:

- readers list is empty
- a reader returns an empty list
- a reader raises an exception
- product `id` is `None`
- product `name` is empty or spaces
- GWP is `0.0`
- GWP is negative
- product is unverified

## What We Are Looking For

- understanding `Protocol` as a behavior contract
- calling each reader once
- processing multiple reader implementations the same way
- safe string handling
- safe numeric handling
- simple readable code
