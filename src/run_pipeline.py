"""
End-to-end headless pipeline: raw CSV -> cleaned CSV -> SQLite DB -> 8 charts.

Run from the project root:

    python src/run_pipeline.py

It performs the same work as notebooks 2, 3 and 5 in one shot, which is handy
for CI / re-running the whole project after the raw data changes.
"""
from __future__ import annotations

import sqlite3
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import pandas as pd
import seaborn as sns

from utils import standardize_columns, clean_currency, to_int, build_geography

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
VIZ = ROOT / "visualizations"
RAW = DATA / "london_property_rental.csv"
CLEAN = DATA / "london_property_rental_cleaned.csv"
DB = DATA / "london_rentals.db"

NAVY, TEAL, RED, GREEN, PURPLE, AMBER = (
    "#1f3a5f", "#2a9d8f", "#c1432f", "#2e7d4f", "#6a4c93", "#e9a23b")
SOURCE = "Source: Kaggle — London Property Rental  ·  github.com/Hamzas-github"
MIN_LISTINGS = 5   # area-level charts only show neighborhoods with enough volume


def area_means(df, value, largest=True, n=15):
    """Mean of `value` per location, keeping only areas with >= MIN_LISTINGS."""
    g = df.groupby("location")[value].agg(["mean", "count"])
    g = g[g["count"] >= MIN_LISTINGS]["mean"]
    return g.nlargest(n) if largest else g.nsmallest(n)


# --------------------------------------------------------------------------- #
# 1. Clean
# --------------------------------------------------------------------------- #
def clean() -> pd.DataFrame:
    df = standardize_columns(pd.read_csv(RAW))
    if "address" in df.columns:                 # derive tidy postcode + location
        df = build_geography(df)
    df["price"] = clean_currency(df["price"])
    if "bedrooms" in df:
        df["bedrooms"] = to_int(df["bedrooms"])
    if "bathrooms" in df:
        df["bathrooms"] = to_int(df["bathrooms"])

    df = df.drop_duplicates()
    df = df.dropna(subset=[c for c in ("price", "bedrooms") if c in df])
    for col in ("location", "postcode", "property_type"):
        if col in df:
            df[col] = df[col].fillna("Unknown").astype(str).str.strip()

    df = df[(df["price"] > 0) & (df["price"] <= 50_000)]
    df = df[(df["bedrooms"] >= 1) & (df["bedrooms"] <= 10)]
    df["bedrooms"] = df["bedrooms"].astype(int)
    df["price_per_bed"] = (df["price"] / df["bedrooms"]).round(2)

    keep = [c for c in ("location", "price", "bedrooms", "bathrooms",
                        "property_type", "postcode", "price_per_bed") if c in df]
    out = df[keep].reset_index(drop=True)
    out.to_csv(CLEAN, index=False)
    print(f"[clean] {len(out):,} properties -> {CLEAN.name}")
    return out


# --------------------------------------------------------------------------- #
# 2. Database
# --------------------------------------------------------------------------- #
def build_db(df: pd.DataFrame) -> None:
    conn = sqlite3.connect(DB)
    df.to_sql("properties", conn, if_exists="replace", index=False)
    cur = conn.cursor()
    for col in ("location", "postcode", "bedrooms", "property_type"):
        if col in df.columns:
            cur.execute(f"CREATE INDEX IF NOT EXISTS idx_{col} ON properties({col})")
    cur.execute("DROP TABLE IF EXISTS neighborhood_summary")
    cur.execute(
        """CREATE TABLE neighborhood_summary AS
           SELECT postcode, location, COUNT(*) AS listing_count,
                  ROUND(AVG(price),2) AS avg_rent, MIN(price) AS min_rent,
                  MAX(price) AS max_rent, ROUND(AVG(bedrooms),1) AS avg_bedrooms
           FROM properties GROUP BY postcode, location""")
    conn.commit()
    conn.close()
    print(f"[db] {DB.name} ready (properties + neighborhood_summary)")


# --------------------------------------------------------------------------- #
# 3. Charts
# --------------------------------------------------------------------------- #
def _setup():
    sns.set_style("whitegrid")
    plt.rcParams.update({
        "savefig.dpi": 300, "axes.titlesize": 15, "axes.titleweight": "bold",
        "axes.edgecolor": "#cccccc", "grid.color": "#e6e6e6",
    })


def _style(ax, title, xlabel="", ylabel=""):
    ax.set_title(title, pad=14, loc="left")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def _gbp(ax, axis="y"):
    f = mticker.FuncFormatter(lambda v, _: f"£{v:,.0f}")
    (ax.yaxis if axis == "y" else ax.xaxis).set_major_formatter(f)


def _save(fig, name):
    fig.text(0.01, -0.02, SOURCE, fontsize=8, color="#888888")
    fig.tight_layout()
    fig.savefig(VIZ / name, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"[viz] {name}")


def charts(df: pd.DataFrame) -> None:
    _setup()
    VIZ.mkdir(exist_ok=True)

    by_bed = df.groupby("bedrooms")["price"].mean()
    fig, ax = plt.subplots(figsize=(10, 6))
    b = ax.bar(by_bed.index.astype(str), by_bed.values, color=NAVY, edgecolor="white")
    ax.bar_label(b, labels=[f"£{v:,.0f}" for v in by_bed.values], padding=3, fontsize=9)
    _style(ax, "Average Monthly Rent by Number of Bedrooms", "Bedrooms", "Average rent")
    _gbp(ax); _save(fig, "01_rent_by_bedrooms.png")

    top = area_means(df, "price", largest=True).sort_values()
    fig, ax = plt.subplots(figsize=(11, 8))
    b = ax.barh(top.index, top.values, color=RED, edgecolor="white")
    ax.bar_label(b, labels=[f"£{v:,.0f}" for v in top.values], padding=4, fontsize=9)
    _style(ax, "Top 15 Most Expensive Neighborhoods (>=5 listings)", "Average monthly rent")
    _gbp(ax, "x"); _save(fig, "02_most_expensive_areas.png")

    cheap = area_means(df, "price", largest=False).sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(11, 8))
    b = ax.barh(cheap.index, cheap.values, color=GREEN, edgecolor="white")
    ax.bar_label(b, labels=[f"£{v:,.0f}" for v in cheap.values], padding=4, fontsize=9)
    _style(ax, "Top 15 Cheapest Neighborhoods (>=5 listings)", "Average monthly rent")
    _gbp(ax, "x"); _save(fig, "03_cheapest_areas.png")

    fig, ax = plt.subplots(figsize=(12, 6))
    ax.hist(df["price"], bins=50, color=TEAL, edgecolor="white", alpha=0.9)
    mean, med = df["price"].mean(), df["price"].median()
    ax.axvline(mean, color=RED, ls="--", lw=2, label=f"Mean £{mean:,.0f}")
    ax.axvline(med, color=AMBER, ls="--", lw=2, label=f"Median £{med:,.0f}")
    _style(ax, "Distribution of Monthly Rental Prices", "Monthly rent", "Number of properties")
    _gbp(ax, "x"); ax.legend(frameon=False); _save(fig, "04_price_distribution.png")

    counts = df["bedrooms"].value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(10, 6))
    b = ax.bar(counts.index.astype(str), counts.values, color=PURPLE, edgecolor="white")
    ax.bar_label(b, padding=3, fontsize=9)
    _style(ax, "Number of Properties by Bedroom Count", "Bedrooms", "Listings")
    _save(fig, "05_bedroom_distribution.png")

    order = sorted(df["bedrooms"].unique())
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.boxplot(data=df, x="bedrooms", y="price", order=order, ax=ax,
                color=TEAL, fliersize=2, linewidth=1.1)
    _style(ax, "Rent Distribution by Number of Bedrooms", "Bedrooms", "Monthly rent")
    _gbp(ax); _save(fig, "06_rent_by_bedroom_boxplot.png")

    val = area_means(df, "price_per_bed", largest=False).sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(11, 8))
    b = ax.barh(val.index, val.values, color=NAVY, edgecolor="white")
    ax.bar_label(b, labels=[f"£{v:,.0f}" for v in val.values], padding=4, fontsize=9)
    _style(ax, "Best Value Areas — Lowest Rent per Bedroom (>=5 listings)", "Average price per bedroom")
    _gbp(ax, "x"); _save(fig, "07_value_areas.png")

    pt = df.groupby("property_type")["price"].mean().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(11, 6))
    b = ax.bar(pt.index, pt.values, color=AMBER, edgecolor="white")
    ax.bar_label(b, labels=[f"£{v:,.0f}" for v in pt.values], padding=3, fontsize=9)
    _style(ax, "Average Rent by Property Type", "Property type", "Average rent")
    _gbp(ax); plt.setp(ax.get_xticklabels(), rotation=20, ha="right")
    _save(fig, "08_rent_by_property_type.png")


def main() -> None:
    if not RAW.exists():
        raise SystemExit(
            f"Raw data not found at {RAW}. Download it from Kaggle first "
            "(see data/README.md).")
    df = clean()
    build_db(df)
    charts(df)
    print("\nPipeline complete.")


if __name__ == "__main__":
    main()
