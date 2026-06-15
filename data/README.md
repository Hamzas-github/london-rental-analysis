# Data Directory

This folder holds the project's datasets. The **raw** source file is intentionally
**not committed** to git (see `.gitignore`) because it is redistributed from Kaggle
under that dataset's terms. Derived/cleaned artifacts are committed so the analysis
is reproducible.

## How to obtain the raw data

1. Download the dataset from Kaggle:
   <https://www.kaggle.com/datasets/psgpyc/london-property-rental>
2. Place the CSV here and name it exactly:

   ```
   data/london_property_rental.csv
   ```

3. Run the notebooks in order (`notebooks/1_*` → `notebooks/5_*`) or the headless
   pipeline (`python src/run_pipeline.py`).

## Files in this folder

| File | Tracked in git? | Produced by | Description |
|------|-----------------|-------------|-------------|
| `london_property_rental.csv` | ❌ (gitignored) | You (Kaggle download) | Raw source data |
| `london_property_rental_cleaned.csv` | ✅ | `2_data_cleaning.ipynb` | Cleaned, validated dataset |
| `london_rentals.db` | ✅ | `3_sql_setup.ipynb` | SQLite database (`properties` + `neighborhood_summary`) |
