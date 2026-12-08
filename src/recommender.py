"""Blend taste + mood into a final ranked list.

    final = (1 - w_mood) * taste_norm + w_mood * mood_norm

Normalize BOTH signals to [0, 1] over the candidate set first, otherwise
predicted stars (0.5-5) will swamp cosine similarities (~0.0-0.6).
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd


@dataclass
class Filters:
    """Everything the sidebar can control."""
    watchlist_only: bool = False
    exclude_watched: bool = True
    runtime_range: tuple[int, int] = (0, 400)
    decades: list[int] = field(default_factory=list)   # empty = all
    genres: list[str] = field(default_factory=list)    # empty = all
    min_vote_count: int = 0


def normalize(arr: np.ndarray) -> np.ndarray:
    """Min-max scale to [0, 1]; return zeros if max == min."""
    # TODO
    raise NotImplementedError


def filter_candidates(
    catalog: pd.DataFrame,
    watched_ids: set[int],
    watchlist_ids: set[int],
    filters: Filters,
) -> np.ndarray:
    """Boolean mask (len(catalog),) of movies eligible to recommend."""
    # TODO
    raise NotImplementedError


def blend_scores(taste: np.ndarray, mood: np.ndarray, w_mood: float) -> np.ndarray:
    """(1 - w_mood) * normalize(taste) + w_mood * normalize(mood)."""
    # TODO
    raise NotImplementedError


def nearest_rated(
    movie_emb: np.ndarray,
    rated_embs: np.ndarray,
    rated_titles: list[str],
    rated_values: np.ndarray,
    n: int = 2,
    min_rating: float = 4.0,
) -> list[str]:
    """Titles of the n most similar movies you rated >= min_rating (for explanations)."""
    # TODO
    raise NotImplementedError


def explain(row: pd.Series, mood: str | None, similar_titles: list[str]) -> str:
    """Short human blurb, e.g.
    "Predicted ★4.2 · strong Feel Good match · because you loved Paddington 2 and Amélie"
    """
    # TODO
    raise NotImplementedError


def recommend(
    catalog: pd.DataFrame,
    embs: np.ndarray,
    features: np.ndarray,
    model,
    mood_vecs: dict[str, np.ndarray],
    mood: str | None,
    w_mood: float,
    filters: Filters,
    watched_ids: set[int],
    watchlist_ids: set[int],
    k: int = 12,
) -> pd.DataFrame:
    """Main entry point used by app.py.

    1. mask = filter_candidates(...)
    2. taste = predict_ratings(model, features[mask])
    3. mood  = mood_scores(...) -> runtime penalty -> genre nudges (skip if mood is None)
    4. final = blend_scores(taste, mood, w_mood)
    5. take top k, add columns: predicted_rating, mood_score, final_score, why, poster_url
    """
    # TODO
    raise NotImplementedError
