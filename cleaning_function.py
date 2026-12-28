
import pandas as pd

def clean_used_car_data(data, current_year=2026):
    df = data.copy()

    df = df.drop_duplicates().copy()

    df["fuel"] = df["fuel"].str.strip().str.title()
    df["fuel"] = df["fuel"].replace({"Cng": "CNG"})

    df["transmission"] = df["transmission"].replace({
        "M": "Manual",
        "A": "Automatic"
    })

    df["city"] = df["city"].str.strip().str.title()
    df["city"] = df["city"].replace({
        "Bangalore": "Bengaluru",
        "New Delhi": "Delhi"
    })

    df["owners"] = df["owners"].fillna("Unknown")
    df["engine_cc"] = df["engine_cc"].fillna(df["engine_cc"].median())
    df["mileage_kmpl"] = df["mileage_kmpl"].fillna(df["mileage_kmpl"].median())

    for col in ["km_driven", "engine_cc", "mileage_kmpl", "price_lakh"]:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        df[col] = df[col].clip(
            Q1 - 1.5 * IQR,
            Q3 + 1.5 * IQR
        )

    df["car_age"] = current_year - df["year"]

    df["age_group"] = pd.cut(
        df["car_age"],
        bins=[-1, 3, 7, 12, 100],
        labels=["New", "Mid-age", "Old", "Very Old"]
    )

    df["km_per_year"] = (
        df["km_driven"] / df["car_age"].clip(lower=1)
    )

    df["engine_category"] = pd.cut(
        df["engine_cc"],
        bins=[0, 1100, 1400, 1800, float("inf")],
        labels=["Small", "Medium", "Large", "Extra Large"]
    )

    df["mileage_category"] = pd.cut(
        df["mileage_kmpl"],
        bins=[0, 15, 20, float("inf")],
        labels=["Low", "Average", "High"]
    )

    return df
