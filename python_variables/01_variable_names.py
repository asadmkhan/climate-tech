"""
W3Schools subsection: Variable Names

Concepts covered:
- Variable names can start with a letter or underscore.
- Variable names cannot start with a number.
- Variable names can contain letters, numbers, and underscores.
- Variable names are case-sensitive.
- Python keywords cannot be used as variable names.
- Multi-word styles: camelCase, PascalCase, snake_case.

Your task:
Create/fix variables so all asserts pass.
Use snake_case for normal Python variable names.
"""


def run_tests() -> None:
    # 1) Good Python style: snake_case.
    product_name = "Cement A"
    declared_unit = "kg"
    total_co2 = 120.5

    assert product_name == "Cement A"
    assert declared_unit == "kg"
    assert total_co2 == 120.5

    # 2) A variable can start with underscore.
    _internal_id = "p1"
    assert _internal_id == "p1"

    # 3) Case-sensitive variables.
    category = "cement"
    Category = "steel"
    CATEGORY = "wood"

    assert category == "cement"
    assert Category == "steel"
    assert CATEGORY == "wood"

    # 4) Practice recognizing naming styles.
    camelCase = "starts second word uppercase"
    PascalCase = "starts every word uppercase"
    snake_case = "uses underscores"

    assert camelCase == "starts second word uppercase"
    assert PascalCase == "starts every word uppercase"
    assert snake_case == "uses underscores"


if __name__ == "__main__":
    run_tests()
    print("ok")
