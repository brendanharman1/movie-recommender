from pathlib import Path

import pytest

from src import letterboxd

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.mark.xfail(raises=NotImplementedError, reason="load_ratings not implemented yet")
def test_load_ratings_columns():
    df = letterboxd.load_ratings(FIXTURES / "ratings_sample.csv")
    assert {"name", "year", "rating", "letterboxd_uri", "date"} <= set(df.columns)
    assert len(df) == 3
    assert df["rating"].between(0.5, 5.0).all()


# TODO: test_merge_rss_into_ratings_dedupes, test_load_export_missing_files
