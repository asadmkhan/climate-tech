"""
W3Schools subsection: Output Variables

Concepts covered:
- print() outputs variables.
- print(x, y, z) can output multiple values and different types.
- + can concatenate strings.
- + adds numbers.
- string + number raises an error unless you convert the number.

Your task:
Implement the functions so all asserts pass.
"""


def product_sentence_with_commas(name: str, co2: float) -> str:
    # TODO:
    # Return this exact string using an f-string or str() conversion:
    # "Cement A has CO2 120.5"
    return f"{name} has CO2 {co2}"


def product_sentence_with_plus(name: str, unit: str) -> str:
    # TODO:
    # Return this exact string using +:
    # "Cement A uses kg"
    return f"{name} uses {unit}"


def add_numbers(x: int, y: int) -> int:
    # TODO: return the mathematical sum.
    return x + y


def safe_join_text_and_number(label: str, value: int) -> str:
    # TODO:
    # Return "count: 4".
    # You cannot do label + value directly because one is str and one is int.
    return f"count: {value}"


def run_tests() -> None:
    assert product_sentence_with_commas("Cement A", 120.5) == "Cement A has CO2 120.5"
    assert product_sentence_with_plus("Cement A", "kg") == "Cement A uses kg"
    assert add_numbers(5, 10) == 15
    assert safe_join_text_and_number("count: ", 4) == "count: 4"


if __name__ == "__main__":
    run_tests()
    print("ok")
