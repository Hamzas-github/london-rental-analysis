# London Rental Market Analysis

An end to end data analytics project. it goes from a raw CSV, to a cleaned SQLite
database, then SQL analysis, then proper Python charts, and finally a Power BI
dashboard.

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/pandas-2.x-150458?logo=pandas&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-database-003B57?logo=sqlite&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-dashboard-F2C811?logo=powerbi&logoColor=black)
![License](https://img.shields.io/badge/License-MIT-green)

## Overview

A full analysis of London rental property prices using public Kaggle data. the project
goes through a complete analytics workflow and is built to be reproducible from end to
end, so every output is generated from the raw data by the notebooks (or by one single
script).

What i wanted to show with this project:

- Data cleaning and validation (Python and pandas)
- Defensive data engineering (schema agnostic column detection, currency parsing)
- Writing SQL queries against a SQLite database
- Statistical analysis and pulling out insights
- Good looking charts (Matplotlib and Seaborn)
- Business intelligence dashboard in Power BI
- Clear written communication and documentation

## Dataset

- Source: [London Property Rental, Kaggle](https://www.kaggle.com/datasets/psgpyc/london-property-rental)
- Records analyzed: 2,838 properties (from 3,478 raw, after cleaning)
- Geography: London (the sample skews toward prime central and west London, see [ANALYSIS.md](ANALYSIS.md#data-quality-notes))
- Each row is one listing (location, price, bedrooms, bathrooms, property type, postcode)

The raw CSV is not committed (Kaggle redistribution terms). see [`data/README.md`](data/README.md)
for how to download it. the cleaned and derived files are committed so the analysis still
runs.

## Project structure

```
london-rental-analysis/
├── data/
│   ├── london_property_rental.csv           # raw (gitignored, download from Kaggle)
│   ├── london_property_rental_cleaned.csv   # cleaned, validated dataset
│   └── london_rentals.db                    # SQLite db (properties + neighborhood_summary)
├── notebooks/
│   ├── 1_data_exploration.ipynb
│   ├── 2_data_cleaning.ipynb
│   ├── 3_sql_setup.ipynb
│   ├── 4_sql_analysis.ipynb                 # 8 documented SQL queries
│   └── 5_visualizations.ipynb
├── src/
│   ├── utils.py                             # shared cleaning helpers
│   └── run_pipeline.py                      # headless raw to clean to db to charts
├── visualizations/                          # 8 charts at 300 DPI
├── dashboard/                               # Power BI file (built using POWER_BI_SETUP.md)
├── ANALYSIS.md                              # findings and recommendations
├── POWER_BI_SETUP.md                        # step by step dashboard guide
├── requirements.txt
└── README.md
```

## Key findings

1. Bedroom effect. rent scales strongly with bedroom count, 1,967 (1 bed), 3,102 (2 bed),
   4,267 (3 bed), so roughly +1,150 per bedroom up to 3 beds.
2. Geographic spread. among areas with 5 or more listings, the most expensive (Marylebone,
   7,148) is about 9x the cheapest (Morden, 773).
3. Value areas. by rent per bedroom, outer London areas like Dagenham (769 per bed), Morden
   and Mitcham give the best space for your money.
4. Market shape. the distribution is right skewed, the median (2,500) sits below the mean
   (2,825), and 52% of listings are over 2,500 a month.
5. Property type. flats and apartments dominate supply (around 76% of listings), while low
   volume mews and town houses carry the highest average rents.

Full writeup with charts is in [ANALYSIS.md](ANALYSIS.md).

## Sample visualizations

| Rent by bedrooms | Most expensive areas | Price distribution |
|---|---|---|
| ![](visualizations/01_rent_by_bedrooms.png) | ![](visualizations/02_most_expensive_areas.png) | ![](visualizations/04_price_distribution.png) |

## How to run it

```bash
# 1. clone
git clone https://github.com/Hamzas-github/london-rental-analysis.git
cd london-rental-analysis

# 2. install dependencies
pip install -r requirements.txt

# 3. add the raw data
#    download from Kaggle and save as data/london_property_rental.csv
#    (see data/README.md)

# 4a. run everything in one go
python src/run_pipeline.py

# 4b. or go through the notebooks step by step
jupyter notebook notebooks/1_data_exploration.ipynb
```

## Tech stack

| Layer | Tools |
|-------|-------|
| Data processing | Python, pandas, NumPy |
| Database | SQLite |
| Visualization | Matplotlib, Seaborn |
| Business intelligence | Power BI |
| Analysis | SQL, descriptive statistics |

## License

[MIT](LICENSE), free to use as reference.
