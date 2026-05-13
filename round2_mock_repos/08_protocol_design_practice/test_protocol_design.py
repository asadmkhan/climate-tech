import pytest

from importer import import_products_from_sources
from sources import (
    FailingProductSource,
    ListProductSource,
    ProductSource,
    SingleProductSource,
)
from test_data import EXPECTED_RESULT, LIST_RECORDS, SINGLE_RECORD


def test_import_products_from_sources():

    prod_list = ListProductSource("json-export", LIST_RECORDS)
    single_source = SingleProductSource("manual-entry", SINGLE_RECORD)
    failing_source = FailingProductSource("broken-api", "API unavailable")

    list_sources: list[ProductSource] = [prod_list, single_source, failing_source]

    results = import_products_from_sources(list_sources)

    assert results == EXPECTED_RESULT
