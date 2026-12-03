import argparse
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

parser = argparse.ArgumentParser(description="Create a histogram for one CSV column.")
parser.add_argument("column", nargs="?", default="radius_mean")
parser.add_argument("--csv", default="data.csv")
parser.add_argument("--output", default="radius_mean_histogram.png")
args = parser.parse_args()

if args.column not in columns:
    raise SystemExit(
        f"Unknown column: {args.column}. "
        f"Available measurement columns: {', '.join(columns[2:])}"
    )

csv_path = Path(args.csv)
data = pd.read_csv(csv_path, header=None, names=columns)
values = pd.to_numeric(data[args.column], errors="coerce")

fig, ax = plt.subplots(figsize=(9, 6))
ax.hist(values.dropna(), bins=30, color="#4C78A8", edgecolor="white")
ax.set_title(f"Distribution of {args.column}")
ax.set_xlabel(args.column)
ax.set_ylabel("Number of records")
ax.grid(axis="y", alpha=0.25)
fig.tight_layout()

output_path = Path(args.output)
fig.savefig(output_path, dpi=150)
plt.close(fig)

print(f"Saved histogram to {output_path.resolve()}")
print(f"Records: {values.notna().sum()}")
print(f"Missing: {values.isna().sum()}")
print(f"Minimum: {values.min()}")
print(f"Maximum: {values.max()}")
print(f"Mean: {values.mean():.4f}")
print(f"Median: {values.median():.4f}")
