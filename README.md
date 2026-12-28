Used Car Data Cleaning and Feature Engineering

Project Overview

This project focuses on cleaning and preparing a used car listings dataset for data analysis and machine learning.

Dataset Information

- Original Rows: 4269
- Original Columns: 13
- Final Rows: 4244
- Final Columns: 18

Data Cleaning Steps

1. Removed 25 duplicate records.
2. Standardized fuel, transmission and city labels.
3. Handled missing values:
   - Owners: Unknown
   - Engine CC: Median
   - Mileage: Median
4. Detected and capped outliers using the IQR method.

Feature Engineering

Created five new features:

- car_age
- age_group
- km_per_year
- engine_category
- mileage_category

Encoding and Scaling

- One-Hot Encoding for categorical features.
- StandardScaler for numerical features.
- Target column: price_lakh.
- listing_id excluded from model features.

Output Files

- cleaned_used_cars.csv
- encoded_used_cars.csv
- cleaning_function.py

Tools and Libraries

- Python
- Pandas
- NumPy
- Scikit-learn
- Google Colab

Note

Outlier clipping and preprocessing were performed on the complete dataset for this cleaning task. For future model evaluation, preprocessing should be fitted on training data only.

Author

Shaik Imran
