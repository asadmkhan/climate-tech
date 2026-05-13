"""
W3Schools challenge: Python Strings - Basics

Source:
https://www.w3schools.com/python/python_challenges_strings_basics.asp

Focus for quick test prep:
- indexing
- slicing
- upper/lower
- strip
- replace
- split
- membership with `in`
- string comparisons
- startswith/endswith
- f-strings

Your task:
Replace TODO values/expressions so all asserts pass.
Run:
python python_strings_basics/01_strings_basics_quick.py
"""


def run_tests() -> None:
    txt = "Hello, World!"

    # 1) Indexing: get the first character.
    first_char = txt[0]
    assert first_char == "H"

    # 2) Slicing: get characters from index 2 up to, but not including, 5.
    middle = txt[2:5]
    assert middle == "llo"

    # 3) Convert to uppercase.
    upper_text = txt.upper()
    assert upper_text == "HELLO, WORLD!"

    # 4) Convert to lowercase.
    lower_text = txt.lower()
    assert lower_text == "hello, world!"

    # 5) Remove whitespace from both sides.
    messy_name = "  Cement A  "
    clean_name = messy_name.strip()
    assert clean_name == "Cement A"

    # 6) Replace part of a string.
    material = "low carbon steel"
    updated_material = material.replace("steel", "cement")
    assert updated_material == "low carbon cement"

    # 7) Split a comma-separated string.
    regions_text = "DE,FR,AT"
    regions = regions_text.split(",")
    assert regions == ["DE", "FR", "AT"]

    # 8) Membership check.
    has_world = "World" in txt
    assert has_world is True

    # 9) f-string.
    name = "Python"
    sentence = f"I love {name}"
    assert sentence == "I love Python"

    # 10) Exact string comparison.
    category = "cement"
    is_cement = "cement" == category
    assert is_cement is True

    # 11) Case-insensitive comparison with whitespace cleanup.
    source_name = " Cement A "
    user_input = "cement a"
    same_product = source_name.lower().strip() == user_input.lower().strip()
    assert same_product is True

    # 12) Find/check substring.
    product_description = "Low carbon cement for structural concrete"
    contains_carbon = "carbon" in product_description
    assert contains_carbon is True

    # 13) Starts with / ends with.
    product_code = "EPD-DE-2026"
    starts_with_epd = product_code.lower().startswith("epd")
    ends_with_year = product_code.lower().endswith("2026")
    assert starts_with_epd is True
    assert ends_with_year is True

    # 14) Use string comparison in an if condition.
    region = "DE"
    if region == "DE":
        region_label = "Germany"
    else:
        region_label = "Other"

    assert region_label == "Germany"


if __name__ == "__main__":
    run_tests()
    print("ok")
