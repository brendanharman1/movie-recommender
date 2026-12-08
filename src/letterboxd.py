"""Load your Letterboxd history.

Source 1 (MVP): the data export zip (Settings -> Import & Export -> Export Your Data).
    ratings.csv   : Date, Name, Year, Letterboxd URI, Rating
    watched.csv   : Date, Name, Year, Letterboxd URI
    watchlist.csv : Date, Name, Year, Letterboxd URI
    (also diary.csv / reviews.csv if you want rewatch info or dates later)

Source 2 (v2): public RSS feed at https://letterboxd.com/<username>/rss/
    Each entry has custom tags; feedparser exposes them roughly as
    `letterboxd_filmtitle`, `letterboxd_filmyear`, `letterboxd_memberrating`,
    `tmdb_movieid` (inspect one entry with `print(feed.entries[0].keys())`).
    The tmdb id in the feed means no title search is needed for RSS rows!

Standard output schema for every loader (snake_case):
    name, year, letterboxd_uri, date, [rating]
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

COLUMN_MAP = {
    "Date": "date",
    "Name": "name",
    "Year": "year",
    "Letterboxd URI": "letterboxd_uri",
    "Rating": "rating",
}


def _normalize(df: pd.DataFrame) -> pd.DataFrame:
    """Rename columns via COLUMN_MAP, parse `date`, cast `year` to nullable Int64."""
    # TODO
    raise NotImplementedError


def load_ratings(path: Path) -> pd.DataFrame:
    """Load ratings.csv -> normalized DataFrame with a float `rating` column (0.5-5.0)."""
    # TODO
    raise NotImplementedError


def load_watched(path: Path) -> pd.DataFrame:
    """Load watched.csv -> normalized DataFrame (no rating column)."""
    # TODO
    raise NotImplementedError


def load_watchlist(path: Path) -> pd.DataFrame:
    """Load watchlist.csv -> normalized DataFrame (no rating column)."""
    # TODO
    raise NotImplementedError


def load_export(raw_dir: Path) -> dict[str, pd.DataFrame]:
    """Load whichever of ratings/watched/watchlist exist in raw_dir.

    Returns: {"ratings": df, "watched": df, "watchlist": df}
    Tip: also accept a .zip path and read the CSVs straight out with zipfile,
    so the Streamlit uploader can take the raw export.
    """
    # TODO
    raise NotImplementedError


def fetch_rss(username: str, limit: int = 50) -> pd.DataFrame:
    """Pull recent diary entries from the public RSS feed via feedparser.

    Returns columns: name, year, rating (may be NaN if unrated), date,
    letterboxd_uri, tmdb_id.
    Skip entries that are lists/reviews without a film (no filmtitle tag).
    """
    # TODO
    raise NotImplementedError


def merge_rss_into_ratings(ratings: pd.DataFrame, rss: pd.DataFrame) -> pd.DataFrame:
    """Append RSS entries not already in `ratings` (dedupe on letterboxd_uri or
    (name, year)); keep the most recent rating if a film appears twice.
    """
    # TODO
    raise NotImplementedError
