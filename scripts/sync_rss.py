"""v2: pull your latest Letterboxd diary entries from RSS and merge them in.

    python -m scripts.sync_rss --username yourname
"""
from __future__ import annotations

import argparse

from src import config


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Sync recent Letterboxd activity via RSS.")
    p.add_argument("--username", default=config.get_secret("LETTERBOXD_USERNAME"))
    p.add_argument("--retrain", action="store_true", help="Retrain the model after syncing")
    return p.parse_args()


def main() -> None:
    args = parse_args()
    # TODO 1: rss = letterboxd.fetch_rss(args.username)
    # TODO 2: load matched ratings, merged = letterboxd.merge_rss_into_ratings(...)
    # TODO 3: any tmdb_ids not in catalog -> fetch details, embed, append to
    #         movies.parquet AND embeddings.npy (keep row alignment!)
    # TODO 4: save; if args.retrain: call scripts.train_model.main()
    raise NotImplementedError


if __name__ == "__main__":
    main()
