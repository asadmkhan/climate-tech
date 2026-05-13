"""
Tests for comparability v2.
"""

from datetime import date

import pytest
from test_data import CASES
from models import ProductEPD, ComparabilityResult
from comparability import compare_products


@pytest.mark.parametrize("desc,base,cand,ref_date,expected", CASES)
def test_compare_products(
    desc: str,
    base: ProductEPD,
    cand: list[ProductEPD],
    ref_date: date,
    expected: list[ComparabilityResult],
):
    result = compare_products(base, cand, ref_date)
    assert result == expected, desc
