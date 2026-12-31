import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

sns.set_style("whitegrid")

def plot_type_split(df):
    fig, ax = plt.subplots(figsize=(6, 4))
    counts = df["type"].value_counts()
    colors = ["#2b5b84", "#6fa8dc"]
    ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%", startangle=90, colors=colors[:len(counts)])
    ax.set_title("Movies vs TV Shows Share", fontweight="bold")
    return fig

def plot_added_over_time(df):
    fig, ax = plt.subplots(figsize=(10, 4))
    yearly = df.dropna(subset=["year_added"]).groupby(["year_added", "type"]).size().unstack(fill_value=0)
    yearly.plot(kind="line", marker="o", ax=ax)
    ax.set_title("Titles Added to Netflix Over Time", fontweight="bold")
    ax.set_xlabel("Year Added")
    ax.set_ylabel("Number of Titles")
    ax.legend(title="Type")
    plt.tight_layout()
    return fig

def plot_top_countries(df):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    top = df[df["primary_country"] != "Unknown"]["primary_country"].value_counts().head(10).sort_values()
    ax.barh(top.index, top.values, color="#2b5b84")
    ax.set_title("Top 10 Countries by Number of Titles", fontweight="bold")
    ax.set_xlabel("Number of Titles")
    plt.tight_layout()
    return fig

def plot_top_genres(df):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    genres = df["listed_in"].str.split(", ").explode().value_counts().head(10).sort_values()
    ax.barh(genres.index, genres.values, color="#4a86b8")
    ax.set_title("Top 10 Genres on Netflix", fontweight="bold")
    ax.set_xlabel("Number of Titles")
    plt.tight_layout()
    return fig

def plot_rating_distribution(df):
    fig, ax = plt.subplots(figsize=(9, 4))
    order = df["rating"].value_counts().head(10).index
    sns.countplot(data=df[df["rating"].isin(order)], x="rating", order=order, color="#2b5b84", ax=ax)
    ax.set_title("Content Rating Distribution", fontweight="bold")
    ax.set_xlabel("Rating")
    ax.set_ylabel("Number of Titles")
    plt.tight_layout()
    return fig

def plot_release_year_trend(df):
    fig, ax = plt.subplots(figsize=(10, 4))
    recent = df[df["release_year"] >= 1990]
    counts = recent.groupby("release_year").size()
    ax.fill_between(counts.index, counts.values, color="#9fc5e8", alpha=0.6)
    ax.plot(counts.index, counts.values, color="#2b5b84", linewidth=2)
    ax.set_title("Content Release Trend (1990 Onwards)", fontweight="bold")
    ax.set_xlabel("Release Year")
    ax.set_ylabel("Number of Titles")
    plt.tight_layout()
    return fig

def plot_movie_duration(df):
    fig, ax = plt.subplots(figsize=(8, 4))
    movies = df[df["type"] == "Movie"].dropna(subset=["duration_value"])
    sns.histplot(movies["duration_value"], bins=30, kde=True, color="#2b5b84", ax=ax)
    ax.set_title("Movie Duration Distribution", fontweight="bold")
    ax.set_xlabel("Duration (Minutes)")
    ax.set_ylabel("Count")
    plt.tight_layout()
    return fig

def plot_tv_seasons(df):
    fig, ax = plt.subplots(figsize=(8, 4))
    shows = df[df["type"] == "TV Show"].dropna(subset=["duration_value"])
    seasons = shows["duration_value"].astype(int).value_counts().sort_index().head(10)
    ax.bar(seasons.index.astype(str), seasons.values, color="#4a86b8")
    ax.set_title("TV Show Seasons Distribution", fontweight="bold")
    ax.set_xlabel("Number of Seasons")
    ax.set_ylabel("Count")
    plt.tight_layout()
    return fig

def plot_top_directors(df):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    directors = (
        df[df["director"] != "Unknown"]["director"]
        .str.split(", ")
        .explode()
        .value_counts()
        .head(10)
        .sort_values()
    )
    if directors.empty:
        ax.text(0.5, 0.5, "No director data", ha="center", va="center")
    else:
        ax.barh(directors.index, directors.values, color="#2b5b84")
    ax.set_title("Top 10 Directors on Netflix", fontweight="bold")
    ax.set_xlabel("Number of Titles")
    plt.tight_layout()
    return fig

def plot_monthly_additions(df):
    fig, ax = plt.subplots(figsize=(8, 4))
    temp = df.dropna(subset=["date_added"]).copy()
    temp["month_added"] = temp["date_added"].dt.month
    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    counts = temp["month_added"].value_counts().reindex(range(1, 13), fill_value=0)
    ax.bar(month_names, counts.values, color="#4a86b8")
    ax.set_title("Titles Added by Month", fontweight="bold")
    ax.set_xlabel("Month")
    ax.set_ylabel("Number of Titles")
    plt.tight_layout()
    return fig
