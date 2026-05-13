# Protocol Design Practice: Product Source Import

## Time Limit

25 minutes.

## Goal

This exercise is different from the previous protocol tasks.

Here, the Protocol is **not already designed for you**.

You must design:

1. the `Protocol`
2. the concrete classes that satisfy it
3. the function that consumes the protocol

## Context

Emidat may receive product data from different places:

- a JSON export
- a single manually entered product
- an API response

The import logic should not care which concrete source is used. It should only depend on a behavior contract that you design.

## Task

Implement a small product import system.

You should create your solution mainly in:

- `sources.py`
- `importer.py`

## What You Must Design

### 1. Design A Protocol

Create a protocol named:

```python
ProductSource
```

It should require:

```python
source_name: str
```

and a method that returns raw product dictionaries.

You choose the method name, but it should be clear and consistent.

Example names:

```python
read()
load()
fetch_products()
```

Pick one and use it everywhere.

## Concrete Classes To Implement

Create these concrete source classes:

### `ListProductSource`

Initialized with:

- `source_name: str`
- `records: list[dict]`

It should return all records.

### `SingleProductSource`

Initialized with:

- `source_name: str`
- `record: dict`

It should return a one-item list.

### `FailingProductSource`

Initialized with:

- `source_name: str`
- `message: str`

It should raise an exception when read.

This is to practice error handling with protocol-based code.

## Import Function

Implement:

```python
def import_products_from_sources(sources) -> ImportSummary:
    ...
```

You may update the type annotation after you design `ProductSource`.

Expected final shape:

```python
def import_products_from_sources(
    sources: list[ProductSource],
) -> ImportSummary:
    ...
```

## Raw Product Input

Each raw product dictionary may contain:

```python
{
    "id": "p-001",
    "name": "Ready Mix Concrete",
    "category": "concrete",
    "gwp": 120.0,
    "verified": True,
}
```

## Import Rules

For each source:

1. Use only the protocol behavior you designed.
2. Do not check concrete source classes with `isinstance`.
3. Process sources in input order.
4. If a source raises an exception, add a `SourceError` and continue.

For each raw product:

1. Strip whitespace from `id`, `name`, and `category`.
2. `id`, `name`, and `category` are required.
3. `gwp` is valid when it is not `None` and not negative. `0.0` is valid.
4. `verified` must be `True`.
5. Invalid or unverified products should be skipped.
6. Valid products should become `ImportedProduct`.
7. Preserve the order of valid imported products.

## Output Rules

Return an `ImportSummary`.

It should contain:

- imported products
- source errors
- skipped count

`skipped_count` should include:

- invalid products
- unverified products

It should not include failed sources.

## Error Rules

If a source fails, add:

```python
SourceError(
    source_name=...,
    message=...,
)
```

## Important Edge Cases

Your solution should not crash when:

- sources list is empty
- a source returns an empty list
- a source raises an exception
- raw product is missing `id`
- raw product has `gwp = 0.0`
- raw product has `gwp = None`
- raw product has negative GWP
- raw product is unverified

## What We Are Looking For

- designing a useful `Protocol`
- concrete classes that satisfy the Protocol
- using protocol behavior instead of concrete class checks
- simple validation
- readable code
- focused tests

## Reminder

Protocol means:

> I care what this object can do, not what class it officially is.

So your importer should care that each source has:

- a source name
- a method for getting raw product records

It should not care whether the source is a list source, a single product source, or a failing source.
