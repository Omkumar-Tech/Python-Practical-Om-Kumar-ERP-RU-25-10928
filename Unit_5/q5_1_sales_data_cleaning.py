# Name    : Om Kumar
# Roll No : ERP : RU-25-10928
# Unit    : 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import os

import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))

# ---------- 1. Raw data (16 unique rows + 2 duplicates, with NaN values) ----------
raw = pd.DataFrame({
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010,
                 1011, 1012, 1013, 1014, 1015, 1016],
    "Date": pd.date_range("2026-11-01", periods=16, freq="2D").strftime("%Y-%m-%d"),
    "Region": ["North", "South", "East", "West", "North", np.nan, "East", "West",
               "South", "North", "East", "South", "West", "North", "East", "West"],
    "Category": ["Electronics", "Clothing", "Furniture", "Electronics", "Clothing", "Furniture",
                 "Electronics", np.nan, "Clothing", "Furniture", "Electronics", "Clothing",
                 "Furniture", "Electronics", "Clothing", "Furniture"],
    "Product": ["Laptop", "Jacket", "Chair", "Phone", "T-Shirt", "Desk", "Tablet", "Jeans",
                "Shoes", "Sofa", "Headphones", "Saree", "Table", "Monitor", "Kurta", "Shelf"],
    "Units_Sold": [5, 12, 8, 15, 30, 4, 10, np.nan, 20, 3, 25, 14, 6, 9, np.nan, 7],
    "Unit_Price": [55000, 2500, 4500, 22000, 600, 9000, np.nan, 1800, 3200, 25000,
                   2500, 3500, 7000, 12000, 1500, np.nan],
})
# add 2 intentional duplicate rows
df = pd.concat([raw, raw.iloc[[2, 9]]], ignore_index=True)
print("Raw shape:", df.shape, "| Duplicates:", df.duplicated().sum())
print("Missing values:\n", df.isna().sum(), "\n")

# ---------- 2. Cleaning ----------
df = df.drop_duplicates().reset_index(drop=True)
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
print("Cleaned shape:", df.shape, "| Remaining NaN:", int(df.isna().sum().sum()), "\n")

# ---------- 3. Series arithmetic & data alignment ----------
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

indexed = df.set_index("Order_ID")
discount = pd.Series({1001: 0.10, 1004: 0.05, 1010: 0.08})      # partial index
discount_amt = indexed["Total_Sales"] * discount                # aligned on Order_ID -> NaN where missing
indexed["Net_Sales"] = indexed["Total_Sales"] - discount_amt.fillna(0)
print("Alignment demo (discounted orders):")
print(indexed.loc[[1001, 1004, 1010], ["Total_Sales", "Net_Sales"]], "\n")

# ---------- 4. loc / iloc filtering ----------
print("High-value orders (loc, Total_Sales > 100000):")
print(df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Product", "Region", "Total_Sales"]], "\n")
print("First 3 rows, first 4 columns (iloc):")
print(df.iloc[:3, :4], "\n")

# ---------- 5. Grouped summaries ----------
by_region = df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2)
by_category = df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2)
print("Sales by Region:\n", by_region, "\n")
print("Sales by Category:\n", by_category, "\n")
print("describe():\n", df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

# ---------- 6. Save outputs ----------
df.to_csv(os.path.join(BASE, "sales_cleaned.csv"), index=False)
by_region.to_csv(os.path.join(BASE, "sales_by_region.csv"))
by_category.to_csv(os.path.join(BASE, "sales_by_category.csv"))
print("\nSaved: sales_cleaned.csv, sales_by_region.csv, sales_by_category.csv")
