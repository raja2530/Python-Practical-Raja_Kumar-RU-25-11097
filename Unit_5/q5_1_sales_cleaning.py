# Name: Raja Kumar Bhagat
# Erp ID: 11097
# Unit: 5
# Question Number: 5.1 - End-to-End Sales Data Cleaning & Aggregation
import os

import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
np.random.seed(5)
pd.set_option("display.width", 140)
pd.set_option("display.max_columns", 20)

# ---------- 1. Build raw data (15 rows + NaNs + 2 duplicates) ----------
products = [("Laptop", "Electronics", 55000), ("Mouse", "Electronics", 700),
            ("Desk", "Furniture", 8500), ("Chair", "Furniture", 4200),
            ("Notebook", "Stationery", 60), ("Pen Set", "Stationery", 250)]
regions = ["North", "South", "East", "West"]
rows = []
for i in range(15):
    prod, cat, price = products[i % len(products)]
    rows.append({"Order_ID": f"ORD{1001 + i}",
                 "Date": pd.Timestamp("2026-01-05") + pd.Timedelta(days=7 * i),
                 "Region": regions[i % 4], "Category": cat, "Product": prod,
                 "Units_Sold": float(np.random.randint(1, 20)), "Unit_Price": float(price)})
raw = pd.DataFrame(rows)
raw.loc[4, "Units_Sold"] = np.nan
raw.loc[10, "Units_Sold"] = np.nan
raw.loc[6, "Unit_Price"] = np.nan
raw.loc[9, "Region"] = np.nan
raw.loc[12, "Category"] = np.nan
raw = pd.concat([raw, raw.iloc[[2, 7]]], ignore_index=True)       # 2 duplicate rows

print("RAW DATA SHAPE:", raw.shape)
print("Missing values per column:\n", raw.isna().sum())
print("Duplicate rows:", raw.duplicated().sum())

# ---------- 2. Cleaning ----------
df = raw.drop_duplicates().reset_index(drop=True)
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
print("\nAfter cleaning ->", df.shape, "| missing values:", int(df.isna().sum().sum()))

# ---------- 3. Series arithmetic & data alignment ----------
units = df.set_index("Order_ID")["Units_Sold"]
price = df.set_index("Order_ID")["Unit_Price"]
total = units * price                                    # aligned on Order_ID index
df["Total_Sales"] = df["Order_ID"].map(total)

promo = pd.Series({"ORD1003": 0.90, "ORD1008": 0.85, "ORD1099": 0.50})   # partial index
print("\nAlignment demo (plain multiply -> NaN where index missing):")
print((total * promo).head(5))
df["Discounted_Sales"] = df["Order_ID"].map(total.mul(promo, fill_value=1))

# ---------- 4. loc / iloc ----------
print("\nloc  -> North region orders:\n", df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
print("\nloc  -> Electronics with Total_Sales > 10000:\n",
      df.loc[(df["Category"] == "Electronics") & (df["Total_Sales"] > 10000), ["Order_ID", "Product", "Total_Sales"]])
print("\niloc -> first 5 rows, first 4 columns:\n", df.iloc[:5, :4])

# ---------- 5. Grouped summaries ----------
print("\nBy Region:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\nBy Category:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\nBy Region & Category:\n",
      df.groupby(["Region", "Category"]).agg(Total=("Total_Sales", "sum"), Orders=("Order_ID", "count")))
print("\ndescribe():\n", df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

df.to_csv(os.path.join(BASE, "sales_cleaned.csv"), index=False)
print("\nSaved sales_cleaned.csv")
