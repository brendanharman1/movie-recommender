"""Phase 2: movies.parquet -> embeddings.npy (row-aligned).

    python -m scripts.build_embeddings
"""
from __future__ import annotations

import argparse

from src import config


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Embed every movie document.")
    p.add_argument("--model", default=config.EMBEDDING_MODEL_NAME)
    p.add_argument("--batch-size", type=int, default=64)
    p.add_argument("--fp16", action="store_true", default=True, help="Save as float16")
    return p.parse_args()


def main() -> None:
    args = parse_args()
    # TODO 1: df = catalog.load_catalog(config.MOVIES_PATH)
    # TODO 2: model = embeddings.load_model(args.model)
    # TODO 3: embs = embeddings.embed_catalog(df, model)
    # TODO 4: assert embs.shape[0] == len(df)
    # TODO 5: embeddings.save_embeddings(embs, config.EMBEDDINGS_PATH)
    # TODO 6: sanity check: print the 5 nearest neighbors of a movie you know
    raise NotImplementedError


if __name__ == "__main__":
    main()
