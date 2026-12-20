# Name    : Om Kumar
# Roll No : ERP : RU-25-10928
# Unit    : 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.2 - Multi-Chart Student Performance Report

import os

import matplotlib
matplotlib.use("Agg")                    # save charts without needing a display
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer"]

# ---------- Data: 24 students x 5 subjects (reproducible) ----------
rng = np.random.default_rng(7)
marks = rng.integers(35, 100, size=(24, 5))
df = pd.DataFrame(marks, columns=SUBJECTS)
df.insert(0, "Student", [f"Student_{i:02d}" for i in range(1, 25)])

df["Total"] = df[SUBJECTS].sum(axis=1)
df["Percentage"] = df["Total"] / (len(SUBJECTS) * 100) * 100


def grade(p):
    if p >= 80:
        return "A"
    if p >= 70:
        return "B"
    if p >= 60:
        return "C"
    if p >= 50:
        return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(grade)
avg = df[SUBJECTS].mean().round(2)
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)
grade_counts = grade_counts[grade_counts > 0]

print(df.round(2).to_string(index=False))
print("\nSubject averages:\n", avg)
print("\nGrade distribution:\n", grade_counts)
df.round(2).to_csv(os.path.join(BASE, "student_results.csv"), index=False)

# ---------- (a) Bar chart ----------
fig, ax = plt.subplots(figsize=(8, 5))
colors = ["#2b6cb0", "#2f855a", "#c05621", "#6b46c1", "#b83280"]
bars = ax.bar(avg.index, avg.values, color=colors, label="Average marks")
for b in bars:
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.8, f"{b.get_height():.1f}",
            ha="center", fontweight="bold")
ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "bar_subject_averages.png"), dpi=300)
plt.close(fig)

# ---------- (b) Pie chart ----------
fig, ax = plt.subplots(figsize=(7, 7))
explode = [0.1 if i == grade_counts.values.argmax() else 0 for i in range(len(grade_counts))]
wedges, texts, autotexts = ax.pie(
    grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%", explode=explode,
    startangle=90, shadow=True,
    colors=["#38a169", "#3182ce", "#d69e2e", "#dd6b20", "#e53e3e"][:len(grade_counts)])
ax.set_title("Grade Distribution (%)", fontsize=14, fontweight="bold")
ax.legend(wedges, [f"Grade {g} ({c})" for g, c in grade_counts.items()],
          title="Grades", loc="center left", bbox_to_anchor=(1, 0.5))
fig.tight_layout()
fig.savefig(os.path.join(BASE, "pie_grade_distribution.png"), dpi=300)
plt.close(fig)

# ---------- (c) Histogram ----------
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#3182ce", edgecolor="black", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--",
           label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set_title("Distribution of Overall Percentage", fontsize=14, fontweight="bold")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(alpha=0.4)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "hist_percentage.png"), dpi=300)
plt.close(fig)

print("\nSaved: bar_subject_averages.png, pie_grade_distribution.png, hist_percentage.png")
