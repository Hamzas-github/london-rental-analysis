# Power BI Dashboard Setup

This guide builds a 4-page interactive dashboard from the cleaned dataset. It uses
only the **free** Power BI Desktop.

> **Data source:** `data/london_property_rental_cleaned.csv`
> (one row per property, with columns: `location`, `price`, `bedrooms`,
> `bathrooms`, `property_type`, `postcode`, `price_per_bed`).

---

## 1. Load the data

1. Open **Power BI Desktop**.
2. **Home → Get Data → Text/CSV** → select `london_property_rental_cleaned.csv`.
3. In the preview, confirm `price`, `bedrooms`, `bathrooms`, and `price_per_bed`
   are typed as numbers (whole number / decimal), then click **Load**.

## 2. Create measures (Modeling → New measure)

```DAX
Avg Rent      = AVERAGE(properties[price])
Median Rent   = MEDIAN(properties[price])
Total Listings = COUNTROWS(properties)
Avg Price/Bed = AVERAGE(properties[price_per_bed])
```

## 3. Build the pages

### Page 1 — Market Overview
- **Cards** (top row): `Avg Rent`, `Median Rent`, `Total Listings`.
- **Clustered bar:** Average Rent by Bedroom Count (`bedrooms` on axis, `Avg Rent` value).
- **Clustered bar:** Top 15 Most Expensive Areas (`location` on axis, `Avg Rent` value,
  Top-N filter = 15 by `Avg Rent`).

### Page 2 — Geographic Analysis
- **Stacked bar:** Rent distribution by `location`.
- **Table:** `postcode`, count of rows, `Avg Rent`, average `bedrooms`.
- **Slicers:** `location` (dropdown), `bedrooms` (dropdown).

### Page 3 — Value Analysis
- **Bar:** Best-value areas (`location` on axis, `Avg Price/Bed`, sorted ascending,
  Top-N = 15 lowest).
- **Scatter:** `bedrooms` (X) vs `price` (Y), legend = `location`.
- **Box/violin (or column of min/median/max):** price distribution by `bedrooms`.

### Page 4 — Property Type
- **Bar:** Average rent by `property_type`.
- **Pie/Donut:** Market share by `property_type` (count of rows).
- **Table:** `property_type`, count, `Avg Rent`, min, max, average `bedrooms`.

## 4. Global filters (add to all pages)
- `bedrooms` (1, 2, 3, 4+)
- `location` (multi-select)
- `price` (numeric range slider)

## 5. Polish & export
- Apply a consistent theme (**View → Themes**) so it matches the Python charts
  (navy / teal accents on a light background).
- Add a title text box and a footnote citing the Kaggle source.
- **File → Save As** → `dashboard/london_rentals_dashboard.pbix`.
- Take a screenshot of each page and save to `visualizations/` (e.g.
  `dashboard_page1.png`) so the README can preview the dashboard.
