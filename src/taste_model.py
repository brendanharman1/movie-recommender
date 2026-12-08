"""Your personal taste model: predicts the star rating YOU would give a movie.

Two options (build both, compare with src/evaluation.py):

Option 1 — Rocchio profile (fast baseline, no training):
    taste = mean(emb of liked, weighted by rating) - beta * mean(emb of disliked)
    score(movie) = cosine(movie_emb, taste)
    (scores are similarities, not stars — normalize before blending)

Option 2 — Ridge regression (main model):
    X = [embedding (384), runtime_norm, decade_norm, vote_average_norm, ...]
    y = your rating
    Use RidgeCV(alphas=np.logspace(-2, 3, 20)) to pick regularization.
    Scale the non-embedding features (StandardScaler) or they get drowned out /
    dominate. A sklearn Pipeline + ColumnTransformer keeps this tidy.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd


def build_features(embs: np.ndarray, catalog: pd.DataFrame) -> np.ndarray:
    """Stack embeddings with numeric metadata features, row-aligned with catalog.

    Suggested extra features:
      - runtime (fill NaN with median)
      - release decade or year
      - TMDB vote_average, log(vote_count), log(popularity)
      - (stretch) multi-hot genres
    Returns shape (n, 384 + n_extra).
    """
    # TODO
    raise NotImplementedError


def get_training_data(
    ratings: pd.DataFrame,
    catalog: pd.DataFrame,
    features: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, pd.Index]:
    """Join ratings (must have tmdb_id) to catalog rows; return (X, y, catalog_idx).

    Drop ratings with no tmdb_id or not present in catalog (print how many).
    """
    # TODO
    raise NotImplementedError


def rocchio_profile(
    embs: np.ndarray,
    ratings: np.ndarray,
    like_thr: float = 4.0,
    dislike_thr: float = 2.5,
    beta: float = 0.5,
) -> np.ndarray:
    """Return an L2-normalized taste vector.

    Weight liked movies by (rating - like_thr + 0.5) so 5★ counts more than 4★.
    """
    # TODO
    raise NotImplementedError


def train_ridge(X: np.ndarray, y: np.ndarray, alphas: np.ndarray | None = None):
    """Fit and return a Pipeline(StandardScaler-on-metadata, RidgeCV).

    Print the chosen alpha_ after fitting.
    """
    # TODO
    raise NotImplementedError


def predict_ratings(model, X: np.ndarray) -> np.ndarray:
    """model.predict(X), clipped to [0.5, 5.0]."""
    # TODO
    raise NotImplementedError


def save_model(model, path: Path) -> None:
    """joblib.dump."""
    # TODO
    raise NotImplementedError


def load_model(path: Path):
    """joblib.load."""
    # TODO
    raise NotImplementedError
