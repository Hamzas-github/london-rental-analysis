# 🏙️ London Rental Market Analysis

> An end-to-end data analytics portfolio project: raw CSV → cleaned SQLite database
> → SQL analysis → publication-quality Python visualizations → Power BI dashboard.

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/pandas-2.x-150458?logo=pandas&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-database-003B57?logo=sqlite&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-dashboard-F2C811?logo=powerbi&logoColor=black)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📋 Overview

A comprehensive analysis of London rental property prices using publicly available
Kaggle data. The project walks through a complete analytics workflow and is built
to be **reproducible end-to-end** — every artifact is generated from the raw data by
the notebooks (or a single headless script).

**Skills demonstrated**

- ✅ Data cleaning & validation (Python / pandas)
- ✅ Defensive data engineering (schema-agnostic column detection, currency parsing)
- ✅ SQL query writing against a SQLite database
- ✅ Statistical analysis & insight generation
- ✅ Publication-quality visualization (Matplotlib / Seaborn)
- ✅ Business-intelligence dashboarding (Power BI)
- ✅ Clear written communication & documentation

## 📊 Dataset

- **Source:** [London Property Rental — Kaggle](https://www.kaggle.com/datasets/psgpyc/london-property-rental)
- **Records analyzed:** **2,838** properties (from 3,478 raw, after cleaning)
- **Geography:** London (the sample skews toward prime central/west London — see [ANALYSIS.md](ANALYSIS.md#data-quality-notes))
- **Granularity:** one row per listing (location, price, bedrooms, bathrooms, property type, postcode)

> The raw CSV is **not** committed (Kaggle redistribution terms). See
> [`data/README.md`](data/README.md) to download it; cleaned/derived artifacts
> are committed so the analysis is reproducible.

## 🗂️ Project structure

```
london-rental-analysis/
├── data/
│   ├── london_property_rental.csv           # raw (gitignored — download from Kaggle)
│   ├── london_property_rental_cleaned.csv   # cleaned, validated dataset
│   └── london_rentals.db                    # SQLite DB (properties + neighborhood_summary)
├── notebooks/
│   ├── 1_data_exploration.ipynb
│   ├── 2_data_cleaning.ipynb
│   ├── 3_sql_setup.ipynb
│   ├── 4_sql_analysis.ipynb                 # 8 documented SQL queries
│   └── 5_visualizations.ipynb
├── src/
│   ├── utils.py                             # shared cleaning helpers
│   └── run_pipeline.py                      # headless raw → clean → DB → charts
├── visualizations/                          # 8 charts @ 300 DPI
├── dashboard/                               # Power BI .pbix (built per POWER_BI_SETUP.md)
├── ANALYSIS.md                              # key findings & recommendations
├── POWER_BI_SETUP.md                        # step-by-step dashboard guide
├── requirements.txt
└── README.md
```

## 🔑 Key findings

1. **Bedroom effect** — rent scales strongly with bedroom count: **£1,967** (1-bed)
   → **£3,102** (2-bed) → **£4,267** (3-bed), roughly **+£1,150 per bedroom** up to 3 beds.
2. **Geographic spread** — among areas with ≥5 listings, the most expensive
   (**Marylebone, £7,148**) commands roughly **9×** the cheapest (**Morden, £773**).
3. **Value areas** — by **rent per bedroom**, outer-London areas like **Dagenham
   (£769/bed)**, **Morden** and **Mitcham** offer the best space-per-pound.
4. **Market shape** — the distribution is right-skewed: the median (**£2,500**)
   sits below the mean (**£2,825**), and **52%** of listings are over £2,500/month.
5. **Property type** — **flats and apartments** dominate supply (~76% of listings),
   while low-volume **mews and town houses** carry the highest average rents.

Full write-up with charts: **[ANALYSIS.md](ANALYSIS.md)**.

## 🖼️ Sample visualizations

| Rent by bedrooms | Most expensive areas | Price distribution |
|---|---|---|
| ![](visualizations/01_rent_by_bedrooms.png) | ![](visualizations/02_most_expensive_areas.png) | ![](visualizations/04_price_distribution.png) |

## 🚀 Reproduce it

```bash
# 1. Clone
git clone https://github.com/Hamzas-github/london-rental-analysis.git
cd london-rental-analysis

# 2. Install dependencies
pip install -r requirements.txt

# 3. Add the raw data
#    Download from Kaggle and save as data/london_property_rental.csv
#    (see data/README.md)

# 4a. Run everything headless …
python src/run_pipeline.py

# 4b. … or step through the notebooks
jupyter notebook notebooks/1_data_exploration.ipynb
```

## 🛠️ Tech stack

| Layer | Tools |
|-------|-------|
| Data processing | Python, pandas, NumPy |
| Database | SQLite |
| Visualization | Matplotlib, Seaborn |
| Business intelligence | Power BI |
| Analysis | SQL, descriptive statistics |

## 👤 Author

**Muhammad Hamza Farooq** — Data Analyst

Built as a portfolio piece demonstrating core analytics skills for the London market.

## 📄 License

[MIT](LICENSE) — free to use as reference material.
