"""Does the taste model actually beat guessing your average rating?

Always compare against the mean-rating baseline. With ~100-300 ratings,
expect small gains; RMSE below baseline by 0.1-0.2 stars is a real win.
"""
from __future__ import annotations

import numpy as np


def cross_validate_model(model_factory, X: np.ndarray, y: np.ndarray, k: int = 5) -> dict:
    """K-fold CV (KFold(shuffle=True, random_state=RANDOM_SEED)).

    Args:
        model_factory: zero-arg callable returning an unfitted model
                       (so each fold trains fresh), e.g. lambda: make_pipeline(...).
    Returns: {"rmse": mean, "rmse_std": std, "mae": mean, "mae_std": std}
    Tip: sklearn.model_selection.cross_validate with
         scoring=("neg_root_mean_squared_error", "neg_mean_absolute_error").
    """
    # TODO
    raise NotImplementedError


def baseline_scores(y: np.ndarray, k: int = 5) -> dict:
    """Same folds, but predict the training-fold mean. Use sklearn DummyRegressor."""
    # TODO
    raise NotImplementedError


def rocchio_ranking_eval(embs: np.ndarray, y: np.ndarray, k: int = 5) -> dict:
    """Optional: evaluate Rocchio as a ranker (Spearman correlation between
    held-out ratings and cosine scores) since it doesn't predict stars.
    """
    # TODO
    raise NotImplementedError


def compare_report(model_res: dict, baseline_res: dict) -> str:
    """Pretty multi-line string: model vs baseline RMSE/MAE and % improvement."""
    # TODO
    raise NotImplementedError
