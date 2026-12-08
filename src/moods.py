"""Mood definitions + zero-shot mood scoring.

Each mood is a rich "anchor" description embedded into the SAME space as the
movie documents. A movie's mood score = cosine(movie_emb, anchor_emb).

Tuning tips (Phase 3, use notebooks/01_explore_moods.ipynb):
- Anchors that read like a plot/description match better than lists of adjectives.
- You can use several anchor sentences per mood and average their embeddings.
- Consider genre boosts/penalties on top (e.g. Horror never counts as Feel Good).
"""
from __future__ import annotations

import numpy as np

# Fields:
#   anchor       : text that gets embedded
#   emoji        : for the UI pill
#   max_runtime  : soft cap in minutes; longer movies get penalized (None = no cap)
#   boost_genres / penalize_genres : optional genre nudges (implement in mood_scores)
MOODS: dict[str, dict] = {
    "Feel Good": {
        "anchor": "uplifting, heartwarming, joyful, optimistic comedy or inspiring "
                  "feel-good story with a happy ending",
        "emoji": "😊",
        "max_runtime": None,
        "boost_genres": ["Comedy", "Family", "Romance"],
        "penalize_genres": ["Horror"],
    },
    "Sad / Heavy": {
        "anchor": "melancholic, heartbreaking, emotional drama, grief, tearjerker, "
                  "deeply moving tragedy",
        "emoji": "😢",
        "max_runtime": None,
        "boost_genres": ["Drama"],
        "penalize_genres": ["Comedy", "Animation"],
    },
    "Easy Watch": {
        "anchor": "lighthearted, fun, fast-paced, entertaining popcorn movie, "
                  "breezy plot, low mental effort",
        "emoji": "🍿",
        "max_runtime": 115,
        "boost_genres": ["Action", "Comedy", "Adventure"],
        "penalize_genres": [],
    },
    # TODO: write anchors for these (or delete / add your own)
    "Mind-Bending": {
        "anchor": "TODO",
        "emoji": "🌀",
        "max_runtime": None,
        "boost_genres": ["Science Fiction", "Mystery"],
        "penalize_genres": [],
    },
    "Edge of Your Seat": {
        "anchor": "TODO",
        "emoji": "😬",
        "max_runtime": None,
        "boost_genres": ["Thriller", "Horror"],
        "penalize_genres": [],
    },
    "Date Night": {
        "anchor": "TODO",
        "emoji": "🍷",
        "max_runtime": 130,
        "boost_genres": ["Romance", "Comedy"],
        "penalize_genres": [],
    },
}


def list_moods() -> list[str]:
    """Mood names in display order (for UI pills)."""
    return list(MOODS.keys())


def embed_moods(model) -> dict[str, np.ndarray]:
    """Embed every mood anchor (normalized) -> {mood_name: vector}.

    Cache this; it's 6 short strings so it's instant, but avoid recomputing per rerun.
    """
    # TODO: reuse src.embeddings.embed_texts
    raise NotImplementedError


def mood_scores(
    movie_embs: np.ndarray,
    mood_vec: np.ndarray,
) -> np.ndarray:
    """Raw cosine similarity of every movie to the mood anchor -> shape (n,)."""
    # TODO
    raise NotImplementedError


def apply_runtime_penalty(
    scores: np.ndarray,
    runtimes: np.ndarray,
    mood: str,
    penalty_per_10min: float = 0.02,
) -> np.ndarray:
    """Subtract a penalty for each 10 min over MOODS[mood]['max_runtime'].

    No-op if max_runtime is None. Treat missing runtimes (NaN/0) as no penalty.
    """
    # TODO
    raise NotImplementedError


def apply_genre_nudges(
    scores: np.ndarray,
    genres: list[list[str]],
    mood: str,
    boost: float = 0.03,
    penalty: float = 0.05,
) -> np.ndarray:
    """Optional: add `boost` if any genre in boost_genres, subtract `penalty`
    if any in penalize_genres.
    """
    # TODO
    raise NotImplementedError
