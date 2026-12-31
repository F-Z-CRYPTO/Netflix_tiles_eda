import streamlit as st
import pandas as pd
import numpy as np
from filters import apply_filters
from charts import (
    plot_type_split,
    plot_added_over_time,
    plot_top_countries,
    plot_top_genres,
    plot_rating_distribution,
    plot_release_year_trend,
    plot_movie_duration,
    plot_tv_seasons,
    plot_top_directors,
    plot_monthly_additions,
)

st.set_page_config(page_title="Netflix EDA Dashboard", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("Data/netflix_titles.csv")
    df["director"] = df["director"].fillna("Unknown")
    df["cast"] = df["cast"].fillna("Unknown")
    df["country"] = df["country"].fillna("Unknown")
    df["rating"] = df["rating"].fillna("Not Rated")
    df["date_added"] = pd.to_datetime(df["date_added"].str.strip(), errors="coerce")
    df["year_added"] = df["date_added"].dt.year
    df["primary_country"] = df["country"].apply(lambda x: x.split(",")[0].strip())
    df["duration_value"] = pd.to_numeric(
        df["duration"].str.extract(r"(\d+)")[0], errors="coerce"
    )
    return df

df = load_data()
filtered_df = apply_filters(df)

st.title("Netflix Titles EDA Dashboard")
st.markdown(
    "This dashboard explores movies and TV shows on Netflix, including release trends, top countries, genres, and ratings. "
    "Use the sidebar filters to explore the data."
)

st.subheader("Key Performance Indicators")
k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Total Titles", f"{len(filtered_df):,}")
k2.metric("Movies", f"{(filtered_df['type'] == 'Movie').sum():,}")
k3.metric("TV Shows", f"{(filtered_df['type'] == 'TV Show').sum():,}")
top_country = (
    filtered_df[filtered_df["primary_country"] != "Unknown"]["primary_country"].mode()
)
k4.metric("Top Country", top_country.iloc[0] if not top_country.empty else "N/A")
k5.metric("Latest Release", int(filtered_df["release_year"].max()) if not filtered_df.empty else 0)

st.divider()

if filtered_df.empty:
    st.warning("No records match your selected filters. Click Reset / Clear Filters in the sidebar.")
else:
    st.subheader("Content Trends Over Time")
    st.pyplot(plot_added_over_time(filtered_df))
    st.pyplot(plot_release_year_trend(filtered_df))

    st.subheader("Type, Countries & Genres")
    c1, c2 = st.columns(2)
    with c1:
        st.pyplot(plot_type_split(filtered_df))
    with c2:
        st.pyplot(plot_top_countries(filtered_df))

    c3, c4 = st.columns(2)
    with c3:
        st.pyplot(plot_top_genres(filtered_df))
    with c4:
        st.pyplot(plot_rating_distribution(filtered_df))

    st.subheader("Duration & Seasons")
    c5, c6 = st.columns(2)
    with c5:
        if (filtered_df["type"] == "Movie").any():
            st.pyplot(plot_movie_duration(filtered_df))
        else:
            st.info("No movies in current filter selection.")
    with c6:
        if (filtered_df["type"] == "TV Show").any():
            st.pyplot(plot_tv_seasons(filtered_df))
        else:
            st.info("No TV shows in current filter selection.")

    st.subheader("Directors & Monthly Activity")
    c7, c8 = st.columns(2)
    with c7:
        st.pyplot(plot_top_directors(filtered_df))
    with c8:
        st.pyplot(plot_monthly_additions(filtered_df))

    with st.expander("View Filtered Raw Data"):
        st.dataframe(filtered_df.drop(columns=["duration_value"]), use_container_width=True)
