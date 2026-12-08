"""Thin wrapper around the TMDB v3 API.

Docs: https://developer.themoviedb.org/reference/intro/getting-started
Auth: either `?api_key=<v3 key>` query param, or `Authorization: Bearer <v4 read token>` header.

Recommendations:
- Reuse one `requests.Session` (connection pooling = much faster bulk pulls).
- TMDB allows ~40-50 req/s; add a small sleep or retry on HTTP 429 using the
  `Retry-After` header. `urllib3.util.Retry` + `HTTPAdapter` handles this cleanly.
- Cache raw JSON responses to disk while developing so you don't re-hit the API.
"""
from __future__ import annotations

import requests

BASE_URL = "https://api.themoviedb.org/3"
IMAGE_BASE_URL = "https://image.tmdb.org/t/p"


class TMDBClient:
    def __init__(self, api_key: str, session: requests.Session | None = None):
        """Store the key and create (or accept) a session.

        TODO: mount an HTTPAdapter with Retry(total=5, backoff_factor=0.5,
              status_forcelist=[429, 500, 502, 503, 504]).
        """
        self.api_key = api_key
        self.session = session or requests.Session()

    # ------------------------------------------------------------------ core
    def _get(self, endpoint: str, params: dict | None = None) -> dict:
        """GET `{BASE_URL}{endpoint}` with the api key, raise on error, return JSON.

        Args:
            endpoint: e.g. "/movie/550" or "/discover/movie".
            params: extra query params.
        """
        # TODO
        raise NotImplementedError

    # ------------------------------------------------------------- listings
    def discover_movies(
        self,
        pages: int,
        min_vote_count: int = 200,
        sort_by: str = "vote_count.desc",
        **filters,
    ) -> list[dict]:
        """Page through /discover/movie and return the concatenated `results` lists.

        Note: TMDB caps discover at page 500. Each result has id, title,
        overview, genre_ids, release_date, vote_average, vote_count, poster_path,
        but NOT runtime/keywords/credits — those need get_movie_details().
        """
        # TODO
        raise NotImplementedError

    def get_popular(self, pages: int = 10) -> list[dict]:
        """Page through /movie/popular."""
        # TODO
        raise NotImplementedError

    def get_top_rated(self, pages: int = 10) -> list[dict]:
        """Page through /movie/top_rated."""
        # TODO
        raise NotImplementedError

    def get_genre_map(self) -> dict[int, str]:
        """Return {genre_id: genre_name} from /genre/movie/list."""
        # TODO
        raise NotImplementedError

    # ---------------------------------------------------------------- lookup
    def search_movie(self, title: str, year: int | None = None) -> dict | None:
        """Search /search/movie by title (+ `primary_release_year` if given).

        Return the best match or None. Used to map Letterboxd titles -> TMDB ids.
        Tip: if the year-filtered search fails, retry with year±1 then no year.
        """
        # TODO
        raise NotImplementedError

    def get_movie_details(self, tmdb_id: int) -> dict:
        """GET /movie/{id}?append_to_response=keywords,credits in ONE request.

        Returns runtime, genres, overview, tagline, keywords, credits, etc.
        """
        # TODO
        raise NotImplementedError


# ---------------------------------------------------------------- helpers
def extract_director(credits: dict) -> str | None:
    """Return the first crew member with job == 'Director' (or None)."""
    # TODO
    raise NotImplementedError


def extract_top_cast(credits: dict, n: int = 3) -> list[str]:
    """Return the names of the first n cast members (already billing-ordered)."""
    # TODO
    raise NotImplementedError


def extract_keywords(details: dict) -> list[str]:
    """Return keyword names from details['keywords']['keywords']."""
    # TODO
    raise NotImplementedError


def poster_url(poster_path: str | None, size: str = "w342") -> str | None:
    """Build a full poster URL, e.g. f"{IMAGE_BASE_URL}/{size}{poster_path}"."""
    # TODO
    raise NotImplementedError


def flatten_details(details: dict) -> dict:
    """Turn a get_movie_details() response into one flat catalog row:

    tmdb_id, title, year, runtime, genres (list[str]), keywords (list[str]),
    director, cast (list[str]), overview, tagline, vote_average, vote_count,
    popularity, poster_path, original_language.
    """
    # TODO
    raise NotImplementedError
