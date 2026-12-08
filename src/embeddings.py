"""Sentence-transformer embeddings for movies and mood anchors.

If you embed with normalize_embeddings=True, every vector has unit length and
cosine similarity is just a dot product: `B @ a`. Do that everywhere.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd


def load_model(name: str):
    """Return SentenceTransformer(name). First call downloads ~90 MB to ~/.cache.

    In app.py wrap the call in @st.cache_resource so it loads once per server.
    """
    # TODO: from sentence_transformers import SentenceTransformer
    raise NotImplementedError


def embed_texts(
    texts: list[str],
    model,
    batch_size: int = 64,
    normalize: bool = True,
) -> np.ndarray:
    """model.encode(texts, batch_size=..., normalize_embeddings=..., show_progress_bar=True).

    Returns float32 array of shape (len(texts), EMBEDDING_DIM).
    Note: bge models want a query prefix for short queries — check the model card
    if you switch from MiniLM.
    """
    # TODO
    raise NotImplementedError


def embed_catalog(df: pd.DataFrame, model) -> np.ndarray:
    """Embed df['document'] in row order."""
    # TODO
    raise NotImplementedError


def save_embeddings(arr: np.ndarray, path: Path, dtype=np.float16) -> None:
    """np.save as float16 to halve repo size (~7.5 MB for 10k x 384)."""
    # TODO
    raise NotImplementedError


def load_embeddings(path: Path) -> np.ndarray:
    """np.load and cast back to float32 for math."""
    # TODO
    raise NotImplementedError


def cosine_sim(query: np.ndarray, matrix: np.ndarray) -> np.ndarray:
    """Cosine similarity of one vector (d,) against every row of matrix (n, d) -> (n,).

    If both are already L2-normalized this is just `matrix @ query`.
    """
    # TODO
    raise NotImplementedError
