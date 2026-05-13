"""
Tests for the competitor matcher.
"""

from datetime import date

import pytest

from matcher import find_competitor_matches
from test_data import CASES, REFERENCE_DATE
from models import MatchResult, Product


# @pytest.mark.
# def test_example("desc","base,candidates,"reference_date,match",CASES):
#     assert False, "this will fail"


@pytest.mark.parametrize("desc, base, cand, reference_date, match", CASES)
def test_all(
    desc: str,
    base: Product,
    cand: list[Product],
    reference_date: date,
    match: list[MatchResult],
):
    result = find_competitor_matches(base, cand, reference_date)
    assert len(result) == len(match), desc
    assert result == match
