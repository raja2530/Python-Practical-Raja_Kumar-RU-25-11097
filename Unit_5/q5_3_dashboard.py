# Name: Raja Kumar Bhagat
# Erp ID: 11097
# Unit: 5
# Question Number: 5.3 - Executive Business Analytics Dashboard
import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FuncFormatter

BASE = os.path.dirname(os.path.abspath(__file__))
np.random.seed(3)

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
revenue = np.linspace(200000, 360000, 12) + np.random.randint(-15000, 15000, 12)
expenses = np.linspace(150000, 240000, 12) + np.random.randint(-12000, 12000, 12)
ad_spend = np.random.randint(10000, 40000, 12)
profit = revenue - expenses + ad_spend * 0.4 - 10000
categories = ["Electronics", "Clothing", "Home", "Sports", "Beauty"]
category_sales = [420000, 310000, 275000, 190000, 240000]
order_values = np.random.normal(1500, 450, 400).clip(200)

df = pd.DataFrame({"Month": months, "Revenue": revenue, "Expenses": expenses,
                   "AdSpend": ad_spend, "Profit": profit})
df.to_csv(os.path.join(BASE, "business_data.csv"), index=False)

k_format = FuncFormatter(lambda x, _: f"{x / 1000:.0f}K")
plt.style.use("seaborn-v0_8-whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Executive Business Analytics Dashboard - 2026", fontsize=18, fontweight="bold")

# (1) Line plot
ax = axes[0, 0]
ax.plot(months, revenue, marker="o", color="#2E86AB", linewidth=2, label="Revenue")
ax.plot(months, expenses, marker="s", color="#E4572E", linewidth=2, linestyle="--", label="Expenses")
ax.fill_between(months, expenses, revenue, color="#2E86AB", alpha=0.1)
ax.set_title("Monthly Revenue vs Expenses")
ax.set_ylabel("Amount")
ax.yaxis.set_major_formatter(k_format)
ax.legend()

# (2) Scatter plot
ax = axes[0, 1]
sc = ax.scatter(ad_spend, profit, c=profit, cmap="viridis", s=90, edgecolor="black", label="Months")
slope, intercept = np.polyfit(ad_spend, profit, 1)
xs = np.linspace(ad_spend.min(), ad_spend.max(), 50)
ax.plot(xs, slope * xs + intercept, color="red", linestyle="--", label="Trend")
ax.set_title("Ad Spend vs Profit")
ax.set_xlabel("Ad Spend")
ax.set_ylabel("Profit")
ax.xaxis.set_major_formatter(k_format)
ax.yaxis.set_major_formatter(k_format)
ax.legend()
fig.colorbar(sc, ax=ax, label="Profit")

# (3) Bar chart
ax = axes[1, 0]
bars = ax.bar(categories, category_sales, color=["#2E86AB", "#E4572E", "#76B041", "#F6AE2D", "#9B5DE5"],
              label="Sales")
ax.bar_label(bars, labels=[f"{v / 1000:.0f}K" for v in category_sales], padding=3)
ax.set_title("Category-wise Sales")
ax.set_ylabel("Sales")
ax.yaxis.set_major_formatter(k_format)
ax.legend()

# (4) Histogram
ax = axes[1, 1]
ax.hist(order_values, bins=20, color="#76B041", edgecolor="black", alpha=0.85, label="Orders")
ax.axvline(order_values.mean(), color="red", linestyle="--", label=f"Mean = {order_values.mean():.0f}")
ax.set_title("Order Value Distribution")
ax.set_xlabel("Order Value")
ax.set_ylabel("Frequency")
ax.legend()

fig.tight_layout(rect=[0, 0, 1, 0.95])
fig.savefig(os.path.join(BASE, "dashboard.png"), dpi=200)
print("Saved dashboard.png")
