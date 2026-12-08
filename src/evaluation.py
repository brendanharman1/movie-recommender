"""Evaluate the taste model against a baseline."""
from __future__ import annotations

import numpy as np


def cross_validate_model(model, X: np.ndarray, y: np.ndarray, k: int = 5) -> dict:
    raise NotImplementedError


def baseline_scores(y: np.ndarray, k: int = 5) -> dict:
    raise NotImplementedError
