"""Sentence-transformer embeddings."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd


def load_model(name: str):
    raise NotImplementedError


def embed_texts(texts: list[str], model) -> np.ndarray:
    raise NotImplementedError


def embed_catalog(df: pd.DataFrame, model) -> np.ndarray:
    raise NotImplementedError


def save_embeddings(arr: np.ndarray, path: Path) -> None:
    raise NotImplementedError


def load_embeddings(path: Path) -> np.ndarray:
    raise NotImplementedError


def cosine_sim(query: np.ndarray, matrix: np.ndarray) -> np.ndarray:
    raise NotImplementedError
