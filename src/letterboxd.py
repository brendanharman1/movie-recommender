"""Load Letterboxd history from the CSV export and the RSS feed."""
from __future__ import annotations

from pathlib import Path

import pandas as pd


def load_ratings(path: Path) -> pd.DataFrame:
    """Load ratings.csv."""
    raise NotImplementedError


def load_watched(path: Path) -> pd.DataFrame:
    """Load watched.csv."""
    raise NotImplementedError


def load_watchlist(path: Path) -> pd.DataFrame:
    """Load watchlist.csv."""
    raise NotImplementedError


def load_export(raw_dir: Path) -> dict[str, pd.DataFrame]:
    """Load all export files that exist."""
    raise NotImplementedError


def fetch_rss(username: str, limit: int = 50) -> pd.DataFrame:
    """Recent diary entries from the public RSS feed."""
    raise NotImplementedError


def merge_rss_into_ratings(ratings: pd.DataFrame, rss: pd.DataFrame) -> pd.DataFrame:
    """Add new RSS entries to the ratings history."""
    raise NotImplementedError
