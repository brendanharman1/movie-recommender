"""Streamlit UI.

    streamlit run app.py

Layout:
    Sidebar : mood pills, taste<->mood slider, watchlist-only toggle,
              runtime + decade filters, optional Letterboxd zip uploader
    Main    : poster grid (4 columns) with title/year, predicted stars, "why" blurb,
              link to Letterboxd/TMDB
"""
from __future__ import annotations

import streamlit as st

from src import config
from src.moods import MOODS, list_moods
from src.recommender import Filters

st.set_page_config(page_title="What should I watch?", page_icon="🎬", layout="wide")


@st.cache_resource
def load_embedding_model():
    """Load the sentence-transformer once per server process."""
    # TODO: return embeddings.load_model(config.EMBEDDING_MODEL_NAME)
    raise NotImplementedError


@st.cache_data
def load_assets() -> dict:
    """Load catalog, embeddings, features, taste model, watched/watchlist id sets.

    Returns a dict: catalog, embs, features, model, watched_ids, watchlist_ids.
    Note: st.cache_data pickles return values; put the sklearn model in a
    @st.cache_resource function instead if that causes trouble.
    """
    # TODO
    raise NotImplementedError


@st.cache_data
def get_mood_vectors() -> dict:
    """moods.embed_moods(load_embedding_model())."""
    # TODO
    raise NotImplementedError


def sidebar() -> tuple[str | None, float, Filters, int]:
    """Render sidebar controls; return (mood, w_mood, filters, k).

    Suggested widgets:
      st.pills("Mood", list_moods(), format_func=lambda m: f"{MOODS[m]['emoji']} {m}")
      st.slider("Prioritize all-time taste <-> Match my mood", 0.0, 1.0, config.DEFAULT_MOOD_WEIGHT)
      st.toggle("Watchlist only")
      st.slider("Runtime (min)", 60, 240, (60, 180))
      st.multiselect("Decades", [1950, ..., 2020])
      st.file_uploader("Upload Letterboxd export (.zip)")  # optional
    """
    # TODO
    raise NotImplementedError


def render_card(row) -> None:
    """One movie: st.image(poster), title (year), ★ predicted, mood %, why blurb."""
    # TODO
    raise NotImplementedError


def render_grid(recs, n_cols: int = 4) -> None:
    """Lay recs out in st.columns(n_cols), calling render_card for each."""
    # TODO
    raise NotImplementedError


def main() -> None:
    st.title("🎬 What should I watch tonight?")
    # TODO 1: assets = load_assets(); mood_vecs = get_mood_vectors()
    # TODO 2: mood, w_mood, filters, k = sidebar()
    # TODO 3: recs = recommender.recommend(...)
    # TODO 4: render_grid(recs); add a "Shuffle" button that samples from the top 3k
    st.info("Scaffold only — implement the TODOs in src/ and app.py.")


if __name__ == "__main__":
    main()
