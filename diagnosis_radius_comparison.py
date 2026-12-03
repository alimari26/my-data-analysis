from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


measurements = [
    "radius",
    "texture",
    "perimeter",
    "area",
    "smoothness",
    "compactness",
    "concavity",
    "concave_points",
    "symmetry",
    "fractal_dimension",
]
columns = ["id", "diagnosis"] + [
    f"{name}_{stat}"
    for stat in ("mean", "se", "worst")
    for name in measurements
]
data = pd.read_csv("data.csv", header=None, names=columns)

labels = ["Benign (B)", "Malignant (M)"]
diagnoses = ["B", "M"]
colors = ["#4C78A8", "#F58518"]
groups = [data.loc[data["diagnosis"] == diagnosis, "radius_mean"] for diagnosis in diagnoses]
stats = data.groupby("diagnosis")["radius_mean"].agg(["mean", "std", "count"]).reindex(diagnoses)

fig, ax = plt.subplots(figsize=(8, 5))
boxplot = ax.boxplot(
    groups,
    tick_labels=labels,
    patch_artist=True,
    showmeans=True,
    meanprops={"marker": "D", "markerfacecolor": "white", "markeredgecolor": "black"},
)
for patch, color in zip(boxplot["boxes"], colors):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)
ax.set_title("Average Cell Radius by Diagnosis")
ax.set_ylabel("Average cell radius (radius_mean)")
ax.grid(axis="y", alpha=0.25)
fig.tight_layout()
fig.savefig(Path("radius_mean_by_diagnosis_boxplot.png"), dpi=150)
plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(
    labels,
    stats["mean"],
    yerr=stats["std"],
    capsize=8,
    color=colors,
    alpha=0.8,
)
ax.bar_label(bars, fmt="%.2f", padding=3)
ax.set_title("Mean Average Cell Radius by Diagnosis")
ax.set_ylabel("Average cell radius (radius_mean)")
ax.text(
    0.02,
    0.98,
    "Error bars show ±1 standard deviation",
    transform=ax.transAxes,
    va="top",
)
ax.grid(axis="y", alpha=0.25)
fig.tight_layout()
fig.savefig(Path("radius_mean_by_diagnosis_mean_sd.png"), dpi=150)
plt.close(fig)

for diagnosis, label in zip(diagnoses, labels):
    group = stats.loc[diagnosis]
    median = data.loc[data["diagnosis"] == diagnosis, "radius_mean"].median()
    print(
        f"{label}: n={int(group['count'])}, mean={group['mean']:.2f}, "
        f"SD={group['std']:.2f}, median={median:.2f}"
    )
print(f"Saved {Path('radius_mean_by_diagnosis_boxplot.png').resolve()}")
print(f"Saved {Path('radius_mean_by_diagnosis_mean_sd.png').resolve()}")
