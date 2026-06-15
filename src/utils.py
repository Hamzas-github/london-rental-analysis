"""
Reusable helpers for the London Rental Market Analysis project.

Keeping the data-engineering logic here (rather than copy-pasting it into every
notebook) means the cleaning rules are defined once and reused across the
exploration, cleaning, SQL and visualization steps.
"""
from __future__ import annotations

import re
import pandas as pd

# Map a canonical column name -> keywords that may appear in the raw header.
# The raw Kaggle export names columns inconsistently (e.g. "rent", "BEDROOMS",
# "PROPERTY TYPE"), so we detect them by keyword instead of assuming an exact
# schema. Keywords are tried most-specific first so e.g. "property_type" wins
# over a bare "type" that would otherwise match "Let type".
CANONICAL_COLUMNS: dict[str, list[str]] = {
    "price": ["price", "rent", "pcm", "monthly", "cost", "amount"],
    "bedrooms": ["bedroom", "beds", "bed"],
    "bathrooms": ["bathroom", "baths", "bath"],
    "property_type": ["property_type", "propertytype", "house_type", "type", "category"],
}

# Geographic noise tokens that are not real neighborhoods.
_GEO_JUNK = {"london", "greater london", "uk", "united kingdom", "england",
            "middlesex", "surrey", "kent", "essex", ""}

# UK outcode, e.g. "SW7", "W14", "E1", "EC1A", "UB9".
_OUTCODE = re.compile(r"\b([A-Z]{1,2}\d[A-Z\d]?)\b")


def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Rename detected columns to canonical names; leave unknown columns as-is.

    Keywords are evaluated in priority order across all columns, so a specific
    keyword matches before a more generic one. Returns a copy.
    """
    df = df.copy()
    lowered = {c: c.strip().lower().replace(" ", "_") for c in df.columns}
    rename: dict[str, str] = {}
    taken: set[str] = set()
    for canonical, keywords in CANONICAL_COLUMNS.items():
        match = None
        for kw in keywords:
            for original, low in lowered.items():
                if original in taken:
                    continue
                if kw in low:
                    match = original
                    break
            if match:
                break
        if match:
            rename[match] = canonical
            taken.add(match)
    return df.rename(columns=rename)


def clean_currency(series: pd.Series) -> pd.Series:
    """Convert messy price strings to a numeric monthly figure.

    Handles '£1,500', '1500 pcm', '£350 pw' (per week -> monthly) and
    '£24,000 pa' (per annum -> monthly). Already-numeric input passes through.
    """
    if pd.api.types.is_numeric_dtype(series):
        return pd.to_numeric(series, errors="coerce")

    def parse(value) -> float | None:
        if pd.isna(value):
            return None
        text = str(value).lower()
        number = re.sub(r"[^0-9.]", "", text.replace(",", ""))
        if number in ("", "."):
            return None
        amount = float(number)
        if "pw" in text or "per week" in text or "p/w" in text:
            amount = amount * 52 / 12          # weekly -> monthly
        elif "pa" in text or "per annum" in text or "year" in text:
            amount = amount / 12               # annual -> monthly
        return round(amount, 2)

    return series.map(parse)


def to_int(series: pd.Series) -> pd.Series:
    """Coerce a column to a nullable integer (e.g. bedroom counts)."""
    return pd.to_numeric(series, errors="coerce").round().astype("Int64")


def extract_outcode(address: object) -> str | None:
    """Pull the UK postcode district (outcode) out of a free-text address.

    'Warlters Road, Holloway, London, N7' -> 'N7'. Returns the last outcode
    found (the postcode usually sits at the end of the address) or None.
    """
    if pd.isna(address):
        return None
    matches = _OUTCODE.findall(str(address).upper())
    return matches[-1] if matches else None


def extract_area(address: object, outcode: object = None) -> str | None:
    """Pull a readable neighborhood name from a free-text address.

    Takes the most specific comma-separated token that is not the city, county,
    or the postcode itself, e.g. 'Cromwell Road, South Kensington, London, SW7'
    -> 'South Kensington'. Falls back to the outcode, then None.
    """
    if pd.isna(address):
        return outcode if not pd.isna(outcode) else None
    parts = [p.strip() for p in str(address).split(",") if p.strip()]
    candidates = [
        p for p in parts
        if p.lower() not in _GEO_JUNK
        and not _OUTCODE.fullmatch(p.upper())   # skip bare postcodes
    ]
    if candidates:
        return candidates[-1]
    return outcode if (outcode is not None and not pd.isna(outcode)) else None


def build_geography(df: pd.DataFrame, address_col: str = "address",
                    fallback_postcode: str | None = "subdistrict_code") -> pd.DataFrame:
    """Derive clean `postcode` (outcode) and `location` columns from addresses.

    The raw dataset has no tidy neighborhood field and `subdistrict_code` is
    ~46% null, so we extract the postcode district from the address text and use
    a readable area name (with the outcode as a fallback) as the location unit.
    """
    df = df.copy()
    outcode = df[address_col].map(extract_outcode)
    if fallback_postcode and fallback_postcode in df.columns:
        outcode = outcode.fillna(df[fallback_postcode])
    df["postcode"] = outcode.fillna("Unknown").astype(str).str.upper().str.strip()
    df["location"] = [
        extract_area(a, o) for a, o in zip(df[address_col], outcode)
    ]
    df["location"] = df["location"].fillna("Unknown").astype(str).str.strip()
    return df
