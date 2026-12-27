# Used Car Listings — Exploratory Data Analysis (EDA)

## Project overview
This project explores a dataset of used-car listings to understand listing characteristics, data quality, and asking-price patterns.

## Files
- `Used_Car_EDA.ipynb` — complete Jupyter Notebook with analysis, charts, and findings.
- `used_car_listings.csv` — original dataset used by the notebook.
- `used_car_listings_cleaned.csv` — cleaned dataset produced during the analysis.
- `used_car_eda_report.pdf` — report containing summary findings and visualizations.
- `used_car_eda.py` — standalone Python analysis script.

## Tools and libraries
- Python 3
- pandas
- NumPy
- Matplotlib
- Jupyter Notebook

## How to run
1. Download or clone this repository.
2. Install the required packages:
   ```bash
   pip install pandas numpy matplotlib notebook
   ```
3. Keep `used_car_listings.csv` in the same folder as `Used_Car_EDA.ipynb`.
4. Open Jupyter Notebook and run `Used_Car_EDA.ipynb` from top to bottom.

## Analysis workflow
1. Load and inspect the dataset.
2. Review data types, missing values, and duplicate rows.
3. Remove exact duplicate rows and standardize selected text categories.
4. Impute missing owner values with the mode and missing engine capacity and mileage values with their medians.
5. Summarize numeric variables and visualize categorical distributions.
6. Explore asking-price distributions and relationships with numeric features.
7. Review correlations and grouped price summaries.
8. Present findings, limitations, and conclusions.

## Data-cleaning notes
The notebook prints row counts before and after duplicate removal and reports missing-cell counts before and after imputation. Extreme values are retained for investigation rather than automatically removed. No train/test split is used in this descriptive EDA.

## Important interpretation note
The analysis is descriptive. Correlation or visual association does not prove causation. Listed prices are asking prices and may not equal final sale prices.

## Author
Add your name here.
