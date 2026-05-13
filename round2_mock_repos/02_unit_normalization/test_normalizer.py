"""
Tests for the unit normalizer.
"""

import pytest

from normalizer import normalize_unit_records
from test_data import CASES, MAPPER, MIXED_RECORDS, FixtureUnitMapper
from models import NormalizedUnitRecord, RawUnitRecord


@pytest.mark.parametrize("desc,raw_list,mapper,expected", CASES)
def test_normalize_unit_records(
    desc: str,
    raw_list: list[RawUnitRecord],
    mapper: FixtureUnitMapper,
    expected: list[NormalizedUnitRecord],
):

    result = normalize_unit_records(raw_list, mapper)
    assert result == expected, desc
