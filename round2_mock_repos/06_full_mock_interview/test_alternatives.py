"""
Tests for comparable alternatives search.
"""

from datetime import date

import pytest
from models import AlternativeFilters, ProductRecord, AlternativeSearchResult
from alternatives import find_comparable_alternatives
from test_data import CASES


@pytest.mark.parametrize(
    "desc,base_prod_id,prod_list,alt_filter,reference_date,alt_result", CASES
)
def test_find_comparable_alternatives(
    desc: str,
    base_prod_id: str,
    prod_list: list[ProductRecord],
    alt_filter: AlternativeFilters,
    reference_date: date,
    alt_result: AlternativeSearchResult,
):
    result = find_comparable_alternatives(
        base_prod_id, prod_list, alt_filter, reference_date
    )
    assert result == alt_result, desc
