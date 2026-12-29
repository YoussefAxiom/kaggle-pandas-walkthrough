"""The six Pandas lessons from Kaggle Learn, written as functions over a small CSV.

1 Creating and reading  2 Indexing and selecting  3 Summary functions and maps
4 Grouping and sorting   5 Data types and missing values  6 Renaming and combining
"""
import pathlib

import pandas as pd

DATA = pathlib.Path(__file__).parent / "data" / "reviews.csv"


def load_reviews(path=DATA) -> pd.DataFrame:
    """Lesson 1: read a CSV and index it by row number."""
    return pd.read_csv(path, index_col=0)


def cheapest_three(reviews: pd.DataFrame) -> pd.DataFrame:
    """Lesson 2: label-based selection and sorting."""
    return reviews[["country", "price"]].sort_values("price", na_position="last").head(3)


def points_summary(reviews: pd.DataFrame) -> pd.Series:
    """Lesson 3: summary functions and mapping over a column."""
    return reviews.points.describe()


def fruity_share(reviews: pd.DataFrame) -> float:
    """Lesson 3: map a lambda over the description column."""
    hits = reviews.description.map(lambda d: "fruity" in d.lower())
    return round(float(hits.mean()), 3)


def best_per_country(reviews: pd.DataFrame) -> pd.DataFrame:
    """Lesson 4: group by country, take the max points, sort descending."""
    grouped = reviews.groupby("country").points.max().sort_values(ascending=False)
    return grouped.to_frame(name="best_points")


def fill_missing_prices(reviews: pd.DataFrame) -> pd.DataFrame:
    """Lesson 5: inspect dtypes and fill missing values."""
    out = reviews.copy()
    out["price"] = out["price"].fillna(out["price"].median())
    return out


def add_region_column(reviews: pd.DataFrame) -> pd.DataFrame:
    """Lesson 6: rename a column and combine two frames."""
    renamed = reviews.rename(columns={"province": "region"})
    extra = pd.DataFrame({"region": ["California"], "note": ["flagship appellation"]})
    return renamed.merge(extra, on="region", how="left")


if __name__ == "__main__":
    df = load_reviews()
    print(df.head())
    print(points_summary(df))
    print(best_per_country(df))
