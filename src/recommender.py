"""Combine taste and mood into ranked recommendations."""
from __future__ import annotations

import numpy as np
import pandas as pd


def filter_candidates(catalog: pd.DataFrame, watched_ids: set[int], watchlist_ids: set[int],
                      watchlist_only: bool) -> np.ndarray:
    raise NotImplementedError


def blend_scores(taste: np.ndarray, mood: np.ndarray, w_mood: float) -> np.ndarray:
    raise NotImplementedError


def explain(row: pd.Series, mood: str | None) -> str:
    """'Why this was picked' blurb."""
    raise NotImplementedError


def recommend(catalog: pd.DataFrame, embs: np.ndarray, model, mood: str | None,
              w_mood: float, k: int = 12) -> pd.DataFrame:
    raise NotImplementedError
