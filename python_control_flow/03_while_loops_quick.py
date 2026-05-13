"""
W3Schools: Python While Loops

Quick useful concepts:
- while repeats while condition is True.
- increment counter to avoid infinite loop.
- break exits loop.
- continue skips to next iteration.

Replace TODO code/expressions so all asserts pass.
"""


def count_until(limit: int) -> list[int]:
    result = []
    index = 0

    while index < limit:
        result.append(index)
        index += 1

    return result


def collect_until_stop(items: list[str]) -> list[str]:
    result = []
    index = 0

    while index < len(items):
        item = items[index]
        index += 1

        if item == "STOP":
            break

        result.append(item)

    return result


def skip_empty_names(names: list[str]) -> list[str]:
    result = []
    index = 0

    while index < len(names):
        name = names[index]
        index += 1

        if not name:
            continue

        result.append(name)

    return result


def run_tests() -> None:
    assert count_until(4) == [0, 1, 2, 3]
    assert collect_until_stop(["cement", "steel", "STOP", "wood"]) == [
        "cement",
        "steel",
    ]
    assert skip_empty_names(["cement", "", "steel", "", "wood"]) == [
        "cement",
        "steel",
        "wood",
    ]


if __name__ == "__main__":
    run_tests()
    print("ok")
