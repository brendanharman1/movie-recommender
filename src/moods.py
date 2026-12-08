"""Mood definitions and mood scoring."""
from __future__ import annotations

import numpy as np

MOODS: dict[str, str] = {
    "Feel Good": "uplifting, heartwarming, joyful, optimistic comedy or inspiring "
                 "feel-good story with a happy ending",
    "Sad / Heavy": "melancholic, heartbreaking, emotional drama, grief, tearjerker, "
                   "deeply moving tragedy",
    "Easy Watch": "lighthearted, fun, fast-paced, entertaining popcorn movie, "
                  "breezy plot, low mental effort",
}


def embed_moods(model) -> dict[str, np.ndarray]:
    raise NotImplementedError


def mood_scores(movie_embs: np.ndarray, mood_vec: np.ndarray) -> np.ndarray:
    raise NotImplementedError


def apply_runtime_penalty(scores: np.ndarray, runtimes: np.ndarray, mood: str) -> np.ndarray:
    raise NotImplementedError
