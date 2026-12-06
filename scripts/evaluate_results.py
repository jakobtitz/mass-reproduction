from pathlib import Path
import numpy as np
import pandas as pd

results_dir = Path("results/reproduced_input")

auc = pd.read_csv(results_dir / "auc_results.csv")
coverage = pd.read_csv(results_dir / "coverage_results.csv")

methods = ["MASS-BEAM-1000", "BP-dist + Ward"]
tolerance = 1e-12

# Figure 3c: compare mean feature coverage curves
grid = np.linspace(0, 1, 100)
curves = {}

for method in methods:
    interpolated = []

    for _, group in coverage[
        coverage["algorithm"] == method
    ].groupby("cluster"):

        group = group.sort_values("tau/m")

        x = np.r_[0, group["tau/m"].to_numpy()]
        y = np.r_[0, group["coverage_norm"].to_numpy()]

        x, idx = np.unique(x, return_index=True)
        y = y[idx]

        interpolated.append(np.interp(grid, x, y))

    curves[method] = np.mean(interpolated, axis=0)

difference = curves[methods[0]] - curves[methods[1]]

print("Figure 3c:")
print("MASS better:", (difference > tolerance).sum())
print("Equal:", (abs(difference) <= tolerance).sum())
print("Ward better:", (difference < -tolerance).sum())
print("Maximum coverage advantage:", difference.max())

# Figure 3d: compare individual ensemble AUC values
wide = auc.pivot(
    index="cluster", columns="algorithm", values="auc"
)

difference = wide[methods[0]] - wide[methods[1]]

print("\nFigure 3d:")
print("MASS better:", (difference > tolerance).sum())
print("Equal:", (abs(difference) <= tolerance).sum())
print("Ward better:", (difference < -tolerance).sum())