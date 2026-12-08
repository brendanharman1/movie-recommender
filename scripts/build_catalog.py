"""Phase 1: build data/processed/movies.parquet.

Run from the project root:
    python -m scripts.build_catalog --pages 250
"""
from __future__ import annotations

import argparse

from src import config


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Pull TMDB catalog + Letterboxd history.")
    p.add_argument("--pages", type=int, default=config.CATALOG_PAGES)
    p.add_argument("--min-votes", type=int, default=config.MIN_VOTE_COUNT)
    p.add_argument("--raw-dir", default=str(config.RAW_DIR))
    p.add_argument("--out", default=str(config.MOVIES_PATH))
    return p.parse_args()


def main() -> None:
    args = parse_args()
    # TODO 1: api_key = config.get_secret("TMDB_API_KEY"); fail loudly if missing
    # TODO 2: client = TMDBClient(api_key)
    # TODO 3: lb = letterboxd.load_export(Path(args.raw_dir))
    # TODO 4: match each LB frame to TMDB ids (catalog.match_letterboxd_to_tmdb,
    #         cache at config.LB_MATCHES_PATH); save matched frames to processed/
    #         (e.g. ratings_matched.parquet) — train_model.py and the app need them
    # TODO 5: df = catalog.build_catalog(client, lb, args.pages, args.min_votes)
    # TODO 6: catalog.save_catalog(df, Path(args.out)); print row count + sample
    raise NotImplementedError


if __name__ == "__main__":
    main()
