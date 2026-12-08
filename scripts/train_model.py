"""Phase 2: train + evaluate the taste model, save taste_model.joblib.

    python -m scripts.train_model --model ridge
"""
from __future__ import annotations

import argparse

from src import config


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Train personal taste model.")
    p.add_argument("--model", choices=["ridge", "rocchio"], default="ridge")
    p.add_argument("--folds", type=int, default=5)
    p.add_argument("--no-save", action="store_true")
    return p.parse_args()


def main() -> None:
    args = parse_args()
    # TODO 1: load catalog, embeddings, matched ratings
    # TODO 2: features = taste_model.build_features(embs, catalog)
    # TODO 3: X, y, idx = taste_model.get_training_data(ratings, catalog, features)
    # TODO 4: res = evaluation.cross_validate_model(lambda: ..., X, y, args.folds)
    #         base = evaluation.baseline_scores(y, args.folds)
    #         print(evaluation.compare_report(res, base))
    # TODO 5: fit on ALL data, save to config.MODEL_PATH (unless --no-save)
    raise NotImplementedError


if __name__ == "__main__":
    main()
