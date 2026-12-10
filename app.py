"""Streamlit app: loads data/processed/, scores movies, shows them.

    streamlit run app.py
"""
from __future__ import annotations

import joblib
import numpy as np
import pandas as pd
import streamlit as st

from build import MODEL_PATH, MOODS, MOOD_VECTORS_PATH, MOVIES_PATH, EMBEDDINGS_PATH

st.set_page_config(page_title="What should I watch?", page_icon="🎬", layout="wide")


# =============================================================================
# Load
# =============================================================================
def load_assets() -> dict:
    """Catalog, embeddings, mood vectors, taste model, watched/watchlist ids."""
    raise NotImplementedError


# =============================================================================
# Scoring
# =============================================================================
def taste_match(model, features: np.ndarray) -> np.ndarray:
    """0-1 chance you like each movie."""
    raise NotImplementedError


def mood_match(embs: np.ndarray, mood_vec: np.ndarray) -> np.ndarray:
    """0-1 mood score for each movie."""
    raise NotImplementedError


def blend(taste: np.ndarray, mood: np.ndarray, w_mood: float) -> np.ndarray:
    raise NotImplementedError


def filter_candidates(catalog: pd.DataFrame, assets: dict, controls: dict) -> np.ndarray:
    raise NotImplementedError


def recommend(assets: dict, controls: dict) -> pd.DataFrame:
    raise NotImplementedError


# =============================================================================
# UI
# =============================================================================
def sidebar() -> dict:
    """Render controls, return their values."""
    raise NotImplementedError


def render_card(row: pd.Series) -> None:
    raise NotImplementedError


def render_grid(recs: pd.DataFrame) -> None:
    raise NotImplementedError


def main() -> None:
    st.title("🎬 What should I watch tonight?")


main()
