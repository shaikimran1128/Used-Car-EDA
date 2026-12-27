# Used Car Listings - Exploratory Data Analysis
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("used_car_listings.csv")
print("Shape:", df.shape)
print(df.info())
print("Missing values:\n", df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())
print(df.describe())

# Standardize category values
for col in ["make", "body_type", "fuel", "transmission", "owners", "city", "seller_type"]:
    df[col] = df[col].astype("string").str.strip()
df["fuel"] = df["fuel"].str.lower().str.title()
df["transmission"] = df["transmission"].replace({"M": "Manual", "A": "Automatic"})
df["city"] = df["city"].replace({"Bangalore": "Bengaluru", "New Delhi": "Delhi"})
df["city"] = df["city"].str.title()

# Remove exact duplicates
df = df.drop_duplicates()

# Fill missing values using mode/median
df["owners"] = df["owners"].fillna(df["owners"].mode().iloc[0])
df["engine_cc"] = df["engine_cc"].fillna(df["engine_cc"].median())
df["mileage_kmpl"] = df["mileage_kmpl"].fillna(df["mileage_kmpl"].median())

print("Cleaned shape:", df.shape)
print("Remaining missing values:", df.isna().sum().sum())

# Visual analysis
df["make"].value_counts().head(10).plot(kind="bar", title="Top 10 car makes")
plt.ylabel("Listings"); plt.tight_layout(); plt.show()

df["fuel"].value_counts().plot(kind="bar", title="Listings by fuel type")
plt.ylabel("Listings"); plt.tight_layout(); plt.show()

df["body_type"].value_counts().plot(kind="bar", title="Listings by body type")
plt.ylabel("Listings"); plt.tight_layout(); plt.show()

df["price_lakh"].plot(kind="hist", bins=40, title="Car price distribution")
plt.xlabel("Price (lakh)"); plt.tight_layout(); plt.show()

print("Average price by make:\n", df.groupby("make")["price_lakh"].mean().sort_values(ascending=False))
print("Correlation:\n", df[["year","km_driven","engine_cc","mileage_kmpl","price_lakh"]].corr())
df.to_csv("used_car_listings_cleaned.csv", index=False)
