"""Central config: paths, constants, and secret loading.

This one is implemented (it's plumbing). Everything else imports from here so
paths are defined in exactly one place.
"""
from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

# --- Paths -----------------------------------------------------------------
DATA_DIR = ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"

RATINGS_CSV = RAW_DIR / "ratings.csv"
WATCHED_CSV = RAW_DIR / "watched.csv"
WATCHLIST_CSV = RAW_DIR / "watchlist.csv"

MOVIES_PATH = PROCESSED_DIR / "movies.parquet"
EMBEDDINGS_PATH = PROCESSED_DIR / "embeddings.npy"
MODEL_PATH = PROCESSED_DIR / "taste_model.joblib"
LB_MATCHES_PATH = PROCESSED_DIR / "letterboxd_tmdb_matches.parquet"  # cache of title -> tmdb_id

# --- Model / catalog settings ------------------------------------------------
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"  # alt: "BAAI/bge-small-en-v1.5"
EMBEDDING_DIM = 384
CATALOG_PAGES = 250           # TMDB returns 20 movies/page -> ~5,000 movies
MIN_VOTE_COUNT = 200          # skip obscure titles with unreliable metadata
RANDOM_SEED = 42

# --- Rating thresholds (Letterboxd 0.5-5.0 stars) ---------------------------
LIKE_THRESHOLD = 4.0
DISLIKE_THRESHOLD = 2.5

# --- Default UI blend --------------------------------------------------------
DEFAULT_MOOD_WEIGHT = 0.5
DEFAULT_TOP_K = 12


def get_secret(name: str, default: str | None = None) -> str | None:
    """Return a secret from Streamlit secrets (deployed) or env/.env (local)."""
    try:
        import streamlit as st

        if name in st.secrets:
            return st.secrets[name]
    except Exception:
        # No secrets.toml present, or not running under Streamlit.
        pass
    return os.getenv(name, default)
