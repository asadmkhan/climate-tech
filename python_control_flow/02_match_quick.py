"""
W3Schools: Python Match

Quick useful concepts:
- match is like switch in other languages.
- case "_" is the default case.
- You can combine values with |.

Replace TODO code/expressions so all asserts pass.
"""


def region_name(region_code: str) -> str:
    match region_code:
        case "DE":
            return "Germany"
        case "FR":
            return "France"
        case "AT":
            return "Austria"
        case _:
            return "Unknown"


def material_group(category: str) -> str:
    match category:
        case "cement" | "brick":
            return "mineral"
        case "steel":
            return "metal"
        case "wood":
            return "bio-based"
        case _:
            return "other"


def run_tests() -> None:
    assert region_name("DE") == "Germany"
    assert region_name("FR") == "France"
    assert region_name("AT") == "Austria"
    assert region_name("ES") == "Unknown"

    assert material_group("cement") == "mineral"
    assert material_group("brick") == "mineral"
    assert material_group("steel") == "metal"
    assert material_group("wood") == "bio-based"
    assert material_group("glass") == "other"


if __name__ == "__main__":
    run_tests()
    print("ok")
