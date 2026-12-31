import streamlit as st
import pandas as pd

def apply_filters(df):
    st.sidebar.header("Dashboard Filters")

    if st.sidebar.button("Reset / Clear Filters", use_container_width=True):
        st.session_state.clear()
        st.rerun()

    content_type = st.sidebar.selectbox(
        "Content Type",
        options=["All", "Movie", "TV Show"],
        index=0,
        key="content_type"
    )

    min_year = int(df["release_year"].min())
    max_year = int(df["release_year"].max())
    year_range = st.sidebar.slider(
        "Release Year Range",
        min_value=min_year,
        max_value=max_year,
        value=(min_year, max_year),
        key="year_range"
    )

    all_ratings = sorted(df["rating"].dropna().unique().tolist())
    selected_ratings = st.sidebar.multiselect(
        "Rating",
        options=all_ratings,
        default=[],
        key="selected_ratings"
    )

    all_countries = sorted(
        df["primary_country"].dropna().unique().tolist()
    )
    selected_countries = st.sidebar.multiselect(
        "Country",
        options=all_countries,
        default=[],
        key="selected_countries"
    )

    search_text = st.sidebar.text_input(
        "Search Title / Director / Cast",
        value="",
        placeholder="e.g. Stranger, Nolan, Shah Rukh...",
        key="search_text"
    )

    filtered = df.copy()

    if content_type != "All":
        filtered = filtered[filtered["type"] == content_type]

    filtered = filtered[
        (filtered["release_year"] >= year_range[0]) &
        (filtered["release_year"] <= year_range[1])
    ]

    if selected_ratings:
        filtered = filtered[filtered["rating"].isin(selected_ratings)]

    if selected_countries:
        filtered = filtered[filtered["primary_country"].isin(selected_countries)]

    if search_text.strip():
        q = search_text.strip().lower()
        mask = (
            filtered["title"].str.lower().str.contains(q, na=False) |
            filtered["director"].str.lower().str.contains(q, na=False) |
            filtered["cast"].str.lower().str.contains(q, na=False)
        )
        filtered = filtered[mask]

    return filtered
