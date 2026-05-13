"""
Exercise 03: Protocol vs inheritance.

Key lesson:
Inheritance = "is officially a child of"
Protocol = "has the required behavior"
"""

from typing import Protocol


class CanCalculateImpact(Protocol):
    def calculate_gwp(self) -> float: ...


class CementProduct:
    def __init__(self, clinker_factor: float):
        self.clinker_factor = clinker_factor

    def calculate_gwp(self) -> float:
        return self.clinker_factor * 800


class SteelProduct:
    def __init__(self, recycled_share: float):
        self.recycled_share = recycled_share

    def calculate_gwp(self) -> float:
        return 300 - (self.recycled_share * 100)


def classify_impact(product: CanCalculateImpact) -> str:
    """
    TODO:
    Call product.calculate_gwp().
    Return:
    - "low" if gwp < 100
    - "medium" if gwp <= 300
    - "high" otherwise

    Notice:
    CementProduct and SteelProduct do not inherit from CanCalculateImpact.
    They only match it because both have calculate_gwp().
    """
    impact_value = product.calculate_gwp()

    match impact_value:
        case impact_value if impact_value < 100:
            impact = "low"
        case impact_value if impact_value < 300:
            impact = "medium"
        case _:
            impact = "high"
    return impact


if __name__ == "__main__":
    cement = CementProduct(clinker_factor=0.5)
    steel = SteelProduct(recycled_share=0.5)

    assert classify_impact(cement) == "high"
    assert classify_impact(steel) == "medium"

    print("03_protocol_vs_inheritance passed")
