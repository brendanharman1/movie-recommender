"""Streamlit app.  Run: streamlit run app.py"""
from __future__ import annotations

import streamlit as st

st.set_page_config(page_title="What should I watch?", page_icon="🎬", layout="wide")


def load_assets() -> dict:
    raise NotImplementedError


def sidebar():
    raise NotImplementedError


def render_grid(recs) -> None:
    raise NotImplementedError


def main() -> None:
    st.title("🎬 What should I watch tonight?")


if __name__ == "__main__":
    main()
