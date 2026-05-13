"""
Exercise 00: Protocol basics.

Real idea:
Different objects can be drawn, even if they are different classes.
The renderer only cares that each object has a draw() method.
"""

from typing import Protocol


class Drawable(Protocol):
    def draw(self) -> str: ...


class Circle:
    def draw(self) -> str:
        return "circle"


class Button:
    def draw(self) -> str:
        return "button"


class ProductCard:
    def draw(self) -> str:
        return "product card"


def render_screen(items: list[Drawable]) -> list[str]:
    """
    TODO:
    Loop over items and call draw() on each item.
    Return the list of strings.
    """
    lst: list[str] = []
    for shape in items:
        result = shape.draw()
        lst.append(result)

    return lst


if __name__ == "__main__":
    result = render_screen([Circle(), Button(), ProductCard()])

    assert result == ["circle", "button", "product card"]
    print("00_protocol_basics passed")
