"""
Tests for the product importer.
"""

import pytest

from test_data import CASES, FixtureJsonReader
from models import ImportResult
from importer import import_products


@pytest.mark.parametrize("desc,fixtureJsonReader,import_results", CASES)
def test_import_products(
    desc: str,
    fixtureJsonReader: FixtureJsonReader,
    import_results: ImportResult,
):
    result = import_products(fixtureJsonReader)
    assert import_results == result, desc
