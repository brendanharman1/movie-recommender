"""Build the movie catalog from TMDB + Letterboxd history."""
from __future__ import annotations

from pathlib import Path

import pandas as pd


def match_letterboxd_to_tmdb(lb_df: pd.DataFrame, client) -> pd.DataFrame:
    """Attach TMDB ids to Letterboxd rows."""
    raise NotImplementedError


def build_document(row: pd.Series) -> str:
    """Text for one movie that gets embedded."""
    raise NotImplementedError


def build_catalog(client, lb_frames: dict[str, pd.DataFrame], n_pages: int) -> pd.DataFrame:
    """Assemble the full catalog."""
    raise NotImplementedError


def save_catalog(df: pd.DataFrame, path: Path) -> None:
    raise NotImplementedError


def load_catalog(path: Path) -> pd.DataFrame:
    raise NotImplementedError
