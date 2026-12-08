"""TMDB API client: movie listings, search, details, poster URLs."""
from __future__ import annotations

import requests

BASE_URL = "https://api.themoviedb.org/3"
IMAGE_BASE_URL = "https://image.tmdb.org/t/p"


class TMDBClient:
    def __init__(self, api_key: str, session: requests.Session | None = None):
        raise NotImplementedError

    def _get(self, endpoint: str, params: dict | None = None) -> dict:
        """GET a TMDB endpoint and return the JSON."""
        raise NotImplementedError

    def discover_movies(self, pages: int, min_vote_count: int) -> list[dict]:
        """Pull a pool of candidate movies."""
        raise NotImplementedError

    def search_movie(self, title: str, year: int | None = None) -> dict | None:
        """Find the TMDB match for a title."""
        raise NotImplementedError

    def get_movie_details(self, tmdb_id: int) -> dict:
        """Full metadata for one movie."""
        raise NotImplementedError


def flatten_details(details: dict) -> dict:
    """Turn a details response into one catalog row."""
    raise NotImplementedError


def poster_url(poster_path: str | None, size: str = "w342") -> str | None:
    """Full image URL for a poster path."""
    raise NotImplementedError
