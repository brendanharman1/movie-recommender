# 🎬 Movie Recommender (Letterboxd + Mood)

A personal movie recommender trained on my Letterboxd ratings, with a mood filter
("Feel Good", "Sad / Heavy", "Easy Watch", ...). Content-based: TMDB metadata →
sentence-transformer embeddings → Ridge regression taste model + zero-shot mood
similarity → blended ranking in a Streamlit app.

## How it works

1. **Catalog**: ~5–10k well-rated TMDB movies plus everything in my Letterboxd history, cached to `data/processed/movies.parquet`.
2. **Embeddings**: each movie becomes `"Title. Genres. Keywords. Director. Overview."` → `all-MiniLM-L6-v2` → 384-d vector (`embeddings.npy`).
3. **Taste model**: Ridge regression on `[embedding, runtime, decade, vote_avg]` → my star rating. Rocchio profile as a baseline.
4. **Mood**: cosine similarity between each movie and a mood anchor sentence, plus runtime/genre nudges.
5. **Ranking**: `final = (1 - w_mood) · taste + w_mood · mood`, after filtering out watched movies.

## Project layout

| Path | Purpose |
| --- | --- |
| `src/config.py` | Paths, constants, `get_secret()` |
| `src/tmdb_client.py` | TMDB API wrapper |
| `src/letterboxd.py` | Letterboxd CSV export + RSS parsing |
| `src/catalog.py` | Title→TMDB matching, catalog build, embedding "documents" |
| `src/embeddings.py` | Sentence-transformer encode/save/load, cosine sim |
| `src/moods.py` | Mood anchors + mood scoring |
| `src/taste_model.py` | Feature building, Rocchio, Ridge |
| `src/evaluation.py` | K-fold CV vs. mean baseline |
| `src/recommender.py` | Filters, blending, explanations |
| `scripts/` | Offline pipeline: catalog → embeddings → model, RSS sync |
| `notebooks/` | Mood tuning / exploration |
| `app.py` | Streamlit UI |

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env          # add your TMDB_API_KEY and LETTERBOXD_USERNAME
```

Put your Letterboxd export CSVs (`ratings.csv`, `watched.csv`, `watchlist.csv`) in `data/raw/`.

## Pipeline

```bash
python -m scripts.build_catalog      # Phase 1
python -m scripts.build_embeddings   # Phase 2
python -m scripts.train_model        # Phase 2
streamlit run app.py                 # Phase 4
pytest                               # tests
```

## Roadmap

- [ ] **Phase 1: Setup & data**: TMDB client, Letterboxd loaders, title matching, `build_catalog.py`
- [ ] **Phase 2: Core ML**: embeddings, Ridge taste model, 5-fold CV beats mean baseline
- [ ] **Phase 3: Mood engine**: write the remaining anchors, tune in the notebook, runtime/genre nudges
- [ ] **Phase 4: Web app**: mood pills, taste/mood slider, watchlist-only toggle, filters, poster grid, "why" blurbs
- [ ] **Phase 5: Deploy**: push to GitHub, Streamlit Community Cloud, add `TMDB_API_KEY` in Secrets
- [ ] **v2**: RSS auto-sync, upload-your-export in the UI

## Deploy (Streamlit Community Cloud)

1. Commit `data/processed/` (catalog, float16 embeddings, model). Raw CSVs stay ignored.
2. share.streamlit.io → New app → pick this repo, `app.py`.
3. App settings → Secrets → paste the keys from `.streamlit/secrets.toml.example`.

---
This product uses the TMDB API but is not endorsed or certified by TMDB.
