"""Personal taste model: predicts your rating for a movie."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd


def build_features(embs: np.ndarray, catalog: pd.DataFrame) -> np.ndarray:
    raise NotImplementedError


def rocchio_profile(embs: np.ndarray, ratings: np.ndarray) -> np.ndarray:
    raise NotImplementedError


def train_ridge(X: np.ndarray, y: np.ndarray):
    raise NotImplementedError


def predict_ratings(model, X: np.ndarray) -> np.ndarray:
    raise NotImplementedError


def save_model(model, path: Path) -> None:
    raise NotImplementedError


def load_model(path: Path):
    raise NotImplementedError
