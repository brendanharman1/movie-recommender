"""Offline build: run from the terminal, writes everything the app needs to data/processed/.

    python build.py            # all steps
    python build.py --step train
"""
from __future__ import annotations

import os
from pathlib import Path

import numpy as np
import pandas as pd
from dotenv import load_dotenv

# =============================================================================
# Config
# =============================================================================
ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")

RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"

MOVIES_PATH = PROCESSED_DIR / "movies.parquet"
EMBEDDINGS_PATH = PROCESSED_DIR / "embeddings.npy"
MOOD_VECTORS_PATH = PROCESSED_DIR / "mood_vectors.npz"
MODEL_PATH = PROCESSED_DIR / "taste_model.joblib"

EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"

MOODS: dict[str, str] = {
    "Feel Good": "uplifting, heartwarming, joyful, optimistic comedy or inspiring "
                 "feel-good story with a happy ending",
    "Sad / Heavy": "melancholic, heartbreaking, emotional drama, grief, tearjerker, "
                   "deeply moving tragedy",
    "Easy Watch": "lighthearted, fun, fast-paced, entertaining popcorn movie, "
                  "breezy plot, low mental effort",
}


def get_secret(name: str) -> str | None:
    """Read a secret from Streamlit secrets when deployed, else from .env."""
    try:
        import streamlit as st
        if name in st.secrets:
            return st.secrets[name]
    except Exception:
        pass
    return os.getenv(name)


# =============================================================================
# Letterboxd
# =============================================================================
def load_letterboxd(raw_dir: Path) -> dict[str, pd.DataFrame]:
    """Load ratings, watched, and watchlist from the export."""
    raise NotImplementedError


def fetch_rss(username: str) -> pd.DataFrame:
    """Recent diary entries from the public RSS feed."""
    raise NotImplementedError


# =============================================================================
# TMDB
# =============================================================================
def tmdb_get(endpoint: str, params: dict | None = None) -> dict:
    """Call a TMDB endpoint."""
    raise NotImplementedError


def fetch_candidate_ids(pages: int) -> list[int]:
    """Pool of movies to recommend from."""
    raise NotImplementedError


def match_to_tmdb(lb_df: pd.DataFrame) -> pd.DataFrame:
    """Attach TMDB ids to Letterboxd rows."""
    raise NotImplementedError


def fetch_details(tmdb_ids: list[int]) -> pd.DataFrame:
    """Metadata for each movie, one row per movie."""
    raise NotImplementedError


# =============================================================================
# Catalog + embeddings
# =============================================================================
def build_document(row: pd.Series) -> str:
    """Text for one movie that gets embedded."""
    raise NotImplementedError


def load_embedding_model():
    raise NotImplementedError


def embed_texts(texts: list[str], model) -> np.ndarray:
    raise NotImplementedError


def embed_moods(model) -> dict[str, np.ndarray]:
    raise NotImplementedError


# =============================================================================
# Taste model
# =============================================================================
def build_features(embs: np.ndarray, catalog: pd.DataFrame) -> np.ndarray:
    raise NotImplementedError


def make_labels(ratings: pd.Series, threshold: float) -> np.ndarray:
    """Ratings -> liked (1) / not liked (0)."""
    raise NotImplementedError


def candidate_models() -> dict:
    """Name -> (model, hyperparameter grid) for every model to compare."""
    raise NotImplementedError


def compare_models(X: np.ndarray, y: np.ndarray) -> pd.DataFrame:
    """Cross-validated scores for every candidate, one row per model."""
    raise NotImplementedError


def evaluate_holdout(model, X_test: np.ndarray, y_test: np.ndarray) -> dict:
    """Final score on ratings no model has seen."""
    raise NotImplementedError


def train_final(model, X: np.ndarray, y: np.ndarray):
    """Fit the chosen model on all ratings."""
    raise NotImplementedError


# =============================================================================
# Steps
# =============================================================================
def step_pull() -> None:
    """Letterboxd + TMDB -> movies.parquet"""
    raise NotImplementedError


def step_embed() -> None:
    """movies.parquet -> embeddings.npy, mood_vectors.npz"""
    raise NotImplementedError


def step_train() -> None:
    """Compare models, pick one, save taste_model.joblib"""
    raise NotImplementedError


def main() -> None:
    raise NotImplementedError


if __name__ == "__main__":
    main()
