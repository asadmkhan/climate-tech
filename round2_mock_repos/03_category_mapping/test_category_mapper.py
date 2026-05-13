"""
Tests for the category mapper.
"""

import pytest
from test_data import (
    CASES,
    RawProductCategory,
    FixtureCategoryMapper,
    MappedProductCategory,
)
from category_mapper import map_product_categories


@pytest.mark.parametrize("desc,list_product,mapper,expected_result", CASES)
def test_map_product_categories(
    desc: str,
    list_product: list[RawProductCategory],
    mapper: FixtureCategoryMapper,
    expected_result: list[MappedProductCategory],
):
    result = map_product_categories(list_product, mapper)
    assert result == expected_result, desc
