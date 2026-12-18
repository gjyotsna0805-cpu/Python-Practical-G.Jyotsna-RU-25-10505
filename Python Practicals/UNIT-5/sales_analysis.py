
# Practical 5.1: End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
import numpy as np

# Step 1: Create sales transaction data

data = {
    "Order_ID": [
        101, 102, 103, 104, 105,
        106, 107, 108, 109, 110,
        111, 112, 113, 114, 115
    ],

    "Date": [
        "2026-12-01", "2026-12-02", "2026-12-03",
        "2026-12-04", "2026-12-05", "2026-12-06",
        "2026-12-07", "2026-12-08", "2026-12-09",
        "2026-12-10", "2026-12-11", "2026-12-12",
        "2026-12-13", "2026-12-14", "2026-12-15"
    ],

    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East"
    ],

    "Category": [
        "Electronics", "Clothing", "Food", "Electronics",
        "Clothing", "Food", "Electronics", "Clothing",
        "Food", "Electronics", "Clothing", "Food",
        "Electronics", "Clothing", "Food"
    ],

    "Product": [
        "Laptop", "Shirt", "Rice", "Mobile",
        "Jeans", "Wheat", "Tablet", "Jacket",
        "Oil", "Headphones", "Shoes", "Sugar",
        "Monitor", "T-shirt", "Milk"
    ],

    "Units_Sold": [
        5, 10, 20, np.nan, 8,
        15, 6, 12, 25, 4,
        np.nan, 18, 7, 9, 30
    ],

    "Unit_Price": [
        50000, 800, 60, 15000, np.nan,
        50, 20000, 1500, 120, 2500,
        1200, 45, 12000, 600, 40
    ]
}

df = pd.DataFrame(data)

# Add two duplicate rows intentionally
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("========== ORIGINAL DATAFRAME ==========")
print(df)

print("\nOriginal DataFrame Information:")
print(df.info())

# Step 2: Handle missing values

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# Convert Date column into datetime format
df["Date"] = pd.to_datetime(df["Date"])

# Fill missing numeric values using column median
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Step 3: Remove duplicate rows

print("\n========== DUPLICATE REMOVAL ==========")

print("Duplicates before cleaning:", df.duplicated().sum())

df = df.drop_duplicates()

print("Duplicates after cleaning:", df.duplicated().sum())

# Step 4: Create Total_Sales using Series arithmetic

print("\n========== TOTAL SALES CALCULATION ==========")

df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print(df[["Order_ID", "Product", "Units_Sold",
          "Unit_Price", "Total_Sales"]])

# Step 5: Demonstrate Series arithmetic and data alignment

print("\n========== SERIES ARITHMETIC & ALIGNMENT ==========")

units = df.set_index("Order_ID")["Units_Sold"]
prices = df.set_index("Order_ID")["Unit_Price"]

total = units * prices

print("Total Sales using Series Alignment:")
print(total)

# Step 6: Demonstrate loc and iloc

print("\n========== INDEXING USING LOC AND ILOC ==========")

# loc: Select rows using index labels
print("\nUsing loc:")
print(df.loc[df["Region"] == "North"])

# iloc: Select first five rows
print("\nUsing iloc:")
print(df.iloc[0:5])

# Select specific columns
print("\nSelected Columns:")
print(df.loc[:, ["Product", "Region", "Total_Sales"]])

# Step 7: Grouped summary by Region

print("\n========== REGION-WISE SUMMARY ==========")

region_summary = df.groupby("Region").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Transaction_Count=("Order_ID", "count")
)

print(region_summary)

# Step 8: Grouped summary by Category

print("\n========== CATEGORY-WISE SUMMARY ==========")

category_summary = df.groupby("Category").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Transaction_Count=("Order_ID", "count")
)

print(category_summary)

# Step 9: Describe numerical columns

print("\n========== DESCRIPTIVE STATISTICS ==========")

print(df.describe())

# Step 10: Final cleaned dataset

print("\n========== FINAL CLEANED DATA ==========")
print(df)

print("\nTotal Transactions:", len(df))
print("Missing Values Remaining:", df.isnull().sum().sum())
print("Duplicate Rows Remaining:", df.duplicated().sum())

# Step 11: Export cleaned data and summaries

df.to_csv("cleaned_sales_data.csv", index=False)

region_summary.to_csv("region_summary.csv")

category_summary.to_csv("category_summary.csv")

print("\n========== PROGRAM COMPLETED ==========")
print("1. cleaned_sales_data.csv")
print("2. region_summary.csv")
print("3. category_summary.csv")
