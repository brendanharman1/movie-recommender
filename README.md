# 🎬 Movie Recommender (Letterboxd + Mood)

A personal movie recommender trained on my Letterboxd ratings. Each movie gets a
**match %**: how likely I am to like it, blended with how well it fits the mood I pick.

## Structure

```
movie-recommender/
├── build.py            # offline: run occasionally from the terminal
├── app.py              # Streamlit: runs on every click
├── data/
│   ├── raw/            # Letterboxd export CSVs (gitignored)
│   └── processed/      # what build.py writes and app.py reads (committed)
├── requirements.txt
├── .env.example        # copy to .env, add TMDB_API_KEY
└── .streamlit/         # app theme + secrets template for deploy
```

## How the pieces fit

```
Letterboxd CSVs ─┐
                 ├─► build.py ──► data/processed/ ──► app.py ──► browser
TMDB API ────────┘   (slow)       movies.parquet       (fast)
                                  embeddings.npy
                                  mood_vectors.npz
                                  taste_model.joblib
```

`build.py` does the slow work once and saves it to disk. `app.py` only loads those files and does
quick math, because Streamlit re-runs the whole script on every click.
`app.py` imports shared constants (paths, `MOODS`) from `build.py`. Everything in `build.py` that
actually runs sits under `if __name__ == "__main__":`, so that import doesn't start a build.

### build.py: three steps, each can run on its own

| Step | Reads | Writes | Rerun when |
|---|---|---|---|
| `pull` | Letterboxd CSVs, TMDB | `movies.parquet` | You want a bigger or fresher catalog |
| `embed` | `movies.parquet`, `MOODS` | `embeddings.npy`, `mood_vectors.npz` | Catalog changed, or you reworded a mood |
| `train` | ratings + embeddings | `taste_model.joblib` | You've rated new movies |

The `train` step compares several classifiers with cross-validation, checks the winner on held-out
ratings, then fits it on all ratings and saves it.

### app.py: load → score → show

1. Load the four files above.
2. Taste match: the model's probability that I'll like each movie.
3. Mood match: each movie's similarity to the chosen mood, as a 0–1 score.
4. Blend: `match = (1 − w_mood)·taste + w_mood·mood`, after dropping watched movies.
5. Render the top results as a poster grid.

## Setup

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Put `ratings.csv`, `watched.csv`, and `watchlist.csv` from the Letterboxd export in `data/raw/`.

```bash
python build.py
streamlit run app.py
```

## Deploy

Streamlit Community Cloud → New app → this repo, `app.py`. Add `TMDB_API_KEY` under Secrets.
`data/processed/` must be committed so the deployed app has something to load.

---
This product uses the TMDB API but is not endorsed or certified by TMDB.
