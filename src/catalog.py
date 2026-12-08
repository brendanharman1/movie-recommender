"""Build the movie catalog: TMDB pool + everything in your Letterboxd history.

Catalog columns (one row per tmdb_id) — see tmdb_client.flatten_details():
    tmdb_id, title, year, runtime, genres, keywords, director, cast, overview,
    tagline, vote_average, vote_count, popularity, poster_path, original_language,
    document  <- the text that gets embedded

Row order in movies.parquet MUST match row order in embeddings.npy.
Keep `tmdb_id` as the join key everywhere.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.tmdb_client import TMDBClient


def match_letterboxd_to_tmdb(
    lb_df: pd.DataFrame,
    client: TMDBClient,
    cache_path: Path | None = None,
) -> pd.DataFrame:
    """Add a `tmdb_id` column to a Letterboxd frame by title+year search.

    - Load cache_path (name, year -> tmdb_id) first; only search misses.
    - Save the updated cache back to disk.
    - Log/print titles that couldn't be matched so you can hand-fix them.
    """
    # TODO
    raise NotImplementedError


def build_document(row: pd.Series) -> str:
    """Concatenate metadata into one string for the embedding model, e.g.

        "Paddington 2. Genres: Comedy, Family, Adventure. Keywords: bear, prison,
         london. Directed by Paul King. <overview>"

    Experiment: include tagline? cast? Order matters a little for MiniLM
    (it truncates at 256 word-pieces), so put the most informative bits first.
    """
    # TODO
    raise NotImplementedError


def fetch_details_bulk(client: TMDBClient, tmdb_ids: list[int]) -> pd.DataFrame:
    """Call get_movie_details + flatten_details for each id (with tqdm progress).

    Tip: ThreadPoolExecutor(max_workers=8) speeds this up ~8x; stay under the rate limit.
    """
    # TODO
    raise NotImplementedError


def build_catalog(
    client: TMDBClient,
    lb_frames: dict[str, pd.DataFrame],
    n_pages: int,
    min_vote_count: int,
) -> pd.DataFrame:
    """End-to-end catalog build:

    1. Collect candidate ids from discover/popular/top_rated.
    2. Union with tmdb_ids from ratings, watched, and watchlist (must be included
       so the taste model can train on them and watchlist mode works).
    3. Dedupe, fetch details, flatten, add `document` column.
    4. Drop rows with empty overview (they embed badly).
    """
    # TODO
    raise NotImplementedError


def save_catalog(df: pd.DataFrame, path: Path) -> None:
    """Write to parquet (list columns are supported by pyarrow)."""
    # TODO
    raise NotImplementedError


def load_catalog(path: Path) -> pd.DataFrame:
    """Read the parquet back."""
    # TODO
    raise NotImplementedError
