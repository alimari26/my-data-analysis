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
output_dir = Path(".")

diagnosis_counts = data["diagnosis"].value_counts().reindex(["B", "M"])
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(
    ["Benign (B)", "Malignant (M)"],
    diagnosis_counts.values,
    color=["#4C78A8", "#F58518"],
)
ax.bar_label(bars)
ax.set_title("Number of Samples by Diagnosis")
ax.set_ylabel("Number of samples")
ax.grid(axis="y", alpha=0.25)
fig.tight_layout()
fig.savefig(output_dir / "diagnosis_counts.png", dpi=150)
plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(data["radius_mean"], bins=30, color="#4C78A8", edgecolor="white")
ax.set_title("Distribution of Average Cell Radius")
ax.set_xlabel("Average cell radius (radius_mean)")
ax.set_ylabel("Number of samples")
ax.grid(axis="y", alpha=0.25)
fig.tight_layout()
fig.savefig(output_dir / "radius_mean_distribution.png", dpi=150)
plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 5))
for diagnosis, label, color in [
    ("B", "Benign (B)", "#4C78A8"),
    ("M", "Malignant (M)", "#F58518"),
]:
    group = data[data["diagnosis"] == diagnosis]
    ax.scatter(
        group["radius_mean"],
        group["area_mean"],
        label=label,
        color=color,
        alpha=0.65,
        s=24,
    )
ax.set_title("Average Cell Radius and Area by Diagnosis")
ax.set_xlabel("Average cell radius (radius_mean)")
ax.set_ylabel("Average cell area (area_mean)")
ax.legend(title="Diagnosis")
ax.grid(alpha=0.25)
fig.tight_layout()
fig.savefig(output_dir / "radius_vs_area_by_diagnosis.png", dpi=150)
plt.close(fig)

for filename in [
    "diagnosis_counts.png",
    "radius_mean_distribution.png",
    "radius_vs_area_by_diagnosis.png",
]:
    print(f"Saved { (output_dir / filename).resolve()}")
