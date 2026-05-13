# Python Learning Rules

Running notes to compile at the end.

## Equality vs Identity

Use `==` when comparing normal values:

```python
assert name == "Cement A"
assert count == 4
assert co2 == 120.5
```

Use `is` for booleans and `None`:

```python
assert verified is True
assert active is False
assert value is None
```

Why:

- `==` checks whether values compare equal.
- `is` checks whether two references point to the exact same object.
- `1 == True` is `True`, but `1 is True` is `False`.
- So `verified is True` is stricter when you expect an actual boolean.

Memory rule:

```text
Values -> ==
Booleans/None -> is
```

## `global` vs `globals()`

Use `global` inside a function when you intentionally need to modify a global variable:

```python
deployment_region = "DE"


def change_region() -> None:
    global deployment_region
    deployment_region = "EU"
```

`globals()` returns a dictionary of global names and values in the current file:

```python
status = "awesome"


def example() -> str:
    status = "fantastic"
    return globals()["status"]
```

Here, `status` inside the function is local, but `globals()["status"]` reads the global `status`.

Practical rule:

- `global` keyword -> modify a global variable inside a function.
- `globals()` -> inspect/read global variables by name from a dictionary.
- Avoid using the same local and global variable name in normal code.
- Avoid modifying values through `globals()` because it is less clear.

Memory rule:

```text
global changes global state.
globals() shows global state.
```
