# London Rental Market Analysis — Key Findings

> Generated from `data/london_property_rental_cleaned.csv` (2,838 properties).
> Charts referenced below live in `visualizations/`.

## Executive summary

This sample of the London rental market is steeply priced and right-skewed: half of
all listings ask **over £2,500/month**, and the mean (**£2,825**) sits above the
median (**£2,500**) because a long tail of prime-central listings pulls the average
up. Rent rises strongly and almost linearly with bedroom count, and there is a wide
geographic premium — the most expensive areas command roughly **9×** the rent of the
cheapest. Measured by **rent per bedroom**, the best value is in outer London
(Dagenham, Morden, Mitcham), not the headline-prime postcodes that dominate supply.

## Key metrics

| Metric | Value |
|--------|-------|
| Total properties analyzed | **2,838** (from 3,478 raw) |
| Average monthly rent | **£2,825** |
| Median monthly rent | **£2,500** |
| Price range (min – max) | **£95 – £39,000** |
| Most common bedroom count | **1 bedroom** (1,242 listings) |

## Finding 1 — Bedroom–price relationship

Rent climbs consistently with bedroom count, by roughly **£1,150 per extra bedroom**
up to three beds, then flattens:

| Bedrooms | Listings | Avg rent |
|---------:|---------:|---------:|
| 1 | 1,242 | £1,967 |
| 2 | 1,141 | £3,102 |
| 3 | 313 | £4,267 |
| 4 | 97 | £4,716 |
| 5 | 31 | £5,576 |

The marginal cost of the **4th** bedroom (+£449) is far smaller than the 2nd or 3rd,
so sharing a larger flat lowers per-person cost sharply.

- Evidence: **Query 1** · Visualizations: **Chart 1**, **Chart 6** (box plot)

## Finding 2 — Geographic variation (most vs least expensive)

Among neighborhoods with **≥5 listings** (to avoid single-listing noise):

- **Top 5 most expensive:** Marylebone (£7,148), Knightsbridge (£6,348),
  Park Road (£6,167), Battersea (£5,116), Fulham (£4,850).
- **Top 5 cheapest:** Morden (£773), Mitcham (£780), Croydon (£792),
  Northolt (£941), Edgware (£1,056).
- The premium between the most and least expensive area is roughly **9×**.

- Evidence: **Queries 2 & 3** · Visualizations: **Charts 2 & 3**

## Finding 3 — Value analysis (price per bedroom)

The lowest **rent-per-bedroom** areas — the best value for space — are **Dagenham
(£769/bed)**, **Morden (£773)**, **Mitcham (£780)**, **Croydon (£792)** and
**Edgware (£800)**. All sit in outer London, confirming that the cheapest *headline*
areas and the best *value* areas largely overlap and lie away from the centre.

- Evidence: **Query 4** · Visualization: **Chart 7**

## Finding 4 — Market distribution

- The price distribution is right-skewed: **51.7%** of listings are over £2,500/month,
  while only **11.8%** fall under £1,000.
- Supply is concentrated: the top 5 areas (Kensington, South Kensington, Earls Court,
  Canary Wharf, Lexham Gardens) account for ~**14%** of all listings.

- Evidence: **Queries 5 & 8** · Visualization: **Chart 4**

## Finding 5 — Property-type trends

- **Flats (1,201)** and **apartments (965)** make up ~**76%** of supply.
- The highest average rents attach to low-volume premium types — **mews (£8,137,
  n=3)**, **town houses (£5,716)** and **penthouses (£4,458)** — so those averages
  reflect prestige niches rather than the typical market.

- Evidence: **Query 6** · Visualization: **Chart 8**

## Recommendations for renters

1. **Chase value, not headline price.** The lowest rent-per-bedroom areas (Dagenham,
   Morden, Mitcham) give the most space per pound — better than simply picking the
   cheapest-looking listing in a central area.
2. **Share to save.** Because the marginal cost per bedroom falls after the 3rd
   bedroom, splitting a 3–4 bed materially cuts per-person rent versus a 1-bed.
3. **Look beyond the supply hotspots.** ~14% of listings cluster in five prime
   areas; widening the search to lower-supply value areas opens up cheaper options.

## Data quality notes

- **Records:** 3,478 raw → **2,838** after cleaning.
- **Removed:** 637 rows missing an essential field (`price` or `bedrooms` — largely
  non-residential listings such as parking, garages and land); 3 invalid/outlier
  rows; **0** exact duplicates.
- **Missing values:** essential fields dropped if missing; categorical context
  (`location`, `postcode`, `property_type`) filled with `"Unknown"`.
- **Geography engineered:** the raw data has no tidy neighborhood field and
  `subdistrict_code` is ~46% null, so the **postcode district (outcode)** and a
  readable **area name** were extracted from the free-text `address` (see
  `src/utils.py → build_geography`).
- **Outliers handled:** prices constrained to £1–£50,000/month; bedrooms to 1–10.
- **Feature engineered:** `price_per_bed = price / bedrooms`.
- ⚠️ **Sampling caveat:** the dataset over-represents **prime central/west London**
  (Kensington, South Kensington and Earls Court alone are ~11% of listings), so the
  headline averages run **higher than a true London-wide figure**. Findings are best
  read as *relative* comparisons (area vs area, bedroom vs bedroom) rather than
  absolute market-wide rents.
