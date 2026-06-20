# Data Directory

This folder holds the project's datasets. the raw source file is intentionally not committed
to git (see `.gitignore`) because it is redistributed from Kaggle under that dataset's terms.
the derived and cleaned files are committed so the analysis still runs.

## How to get the raw data

1. Download the dataset from Kaggle:
   <https://www.kaggle.com/datasets/psgpyc/london-property-rental>
2. Put the CSV here and name it exactly:

   ```
   data/london_property_rental.csv
   ```

3. Run the notebooks in order (`notebooks/1_*` to `notebooks/5_*`) or the headless pipeline
   (`python src/run_pipeline.py`).

## Files in this folder

| File | Tracked in git? | Produced by | Description |
|------|-----------------|-------------|-------------|
| `london_property_rental.csv` | no (gitignored) | You (Kaggle download) | Raw source data |
| `london_property_rental_cleaned.csv` | yes | `2_data_cleaning.ipynb` | Cleaned, validated dataset |
| `london_rentals.db` | yes | `3_sql_setup.ipynb` | SQLite database (`properties` + `neighborhood_summary`) |
