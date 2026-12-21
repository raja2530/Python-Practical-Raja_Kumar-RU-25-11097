# Name: Raja Kumar Bhagat
# Erp ID: 11097
# Unit: 5
# Question Number: 5.2 - Multi-Chart Student Performance Report
import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
np.random.seed(11)

subjects = ["Maths", "Physics", "Chemistry", "English", "CS"]
n = 24
marks = np.clip(np.random.normal(62, 17, (n, 5)), 18, 100).astype(int)
df = pd.DataFrame(marks, columns=subjects)
df.insert(0, "Student", [f"Student_{i:02d}" for i in range(1, n + 1)])

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5
df["Grade"] = pd.cut(df["Percentage"], bins=[-1, 39.999, 49.999, 59.999, 74.999, 100],
                     labels=["F", "D", "C", "B", "A"])
averages = df[subjects].mean().round(2)
grade_counts = df["Grade"].value_counts()
grade_counts = grade_counts[grade_counts > 0]

print(df.head(10).to_string(index=False))
print("\nSubject averages:\n", averages)
print("\nGrade distribution:\n", grade_counts)
df.to_csv(os.path.join(BASE, "student_performance.csv"), index=False)

colors = ["#4C72B0", "#55A868", "#C44E52", "#8172B2", "#CCB974"]

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(averages.index, averages.values, color=colors, edgecolor="black", label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "bar_chart.png"), dpi=300)
plt.close(fig)

# (b) Pie chart with exploded top slice
fig, ax = plt.subplots(figsize=(7, 7))
explode = [0.1] + [0] * (len(grade_counts) - 1)          # value_counts is sorted: first = largest
wedges, texts, autotexts = ax.pie(grade_counts.values, labels=[f"Grade {g}" for g in grade_counts.index],
                                  autopct="%1.1f%%", explode=explode, startangle=90, shadow=True,
                                  colors=plt.cm.Set2.colors[:len(grade_counts)])
ax.legend(wedges, [f"Grade {g}: {c}" for g, c in grade_counts.items()], title="Grades", loc="lower right")
ax.set_title("Grade Distribution", fontsize=14, fontweight="bold")
fig.tight_layout()
fig.savefig(os.path.join(BASE, "pie_chart.png"), dpi=300)
plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#4C72B0", edgecolor="black", alpha=0.85, label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set_title("Distribution of Overall Percentages", fontsize=14, fontweight="bold")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(linestyle="--", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "histogram.png"), dpi=300)
plt.close(fig)

print("\nSaved: bar_chart.png, pie_chart.png, histogram.png, student_performance.csv")
