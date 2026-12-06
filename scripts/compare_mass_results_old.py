from pathlib import Path
import pandas as pd
import numpy as np

reference_dir = Path("MASS-data/results/CoDNaS-RNA")
reproduced_dir = Path("results/mass_old_reproduced")

reference_files = sorted(
    reference_dir.glob("*_mstp_beam1000_tau_*_to_*.csv")
)

columns = [
    "selected_k",
    "num_clusters",
    "objective_value",
    "total_features",
    "feature_coverage_percent",
    "feature_coverage_percent_weighted"
]

keys = ["tau", "algorithm"]

# Check that the same files exist
assert {f.name for f in reference_files} == {
    f.name for f in reproduced_dir.glob("*.csv")
}, "CSV filenames do not match"

comparisons = []

for reference_file in reference_files:

    reproduced_file = reproduced_dir / reference_file.name

    original = pd.read_csv(reference_file)
    reproduced = pd.read_csv(reproduced_file)

    # Align corresponding experiments
    original = original.set_index(
        keys, verify_integrity=True
    ).sort_index()

    reproduced = reproduced.set_index(
        keys, verify_integrity=True
    ).sort_index()

    assert original.index.equals(reproduced.index), (
        f"Experiment mismatch: {reference_file.name}"
    )

    comparison = pd.DataFrame(index=original.index)
    comparison["ensemble"] = reference_file.stem

    for col in columns:
        comparison[f"{col}_original"] = original[col]
        comparison[f"{col}_reproduced"] = reproduced[col]
        comparison[f"{col}_difference"] = (
            original[col] - reproduced[col]
        ).abs()

    comparisons.append(comparison.reset_index())

results = pd.concat(comparisons, ignore_index=True)

print("Compared ensembles:", len(reference_files))
print("Compared experiments:", len(results))

for col in columns:

    diff = results[f"{col}_difference"]

    print(f"\n{col}")
    print("  Identical:", (diff == 0).sum())
    print("  Different:", (diff != 0).sum())
    print("  Mean absolute deviation:", diff.mean())
    print("  Max absolute deviation:", diff.max())
    print("  Missing comparisons:", diff.isna().sum())

results.to_csv("results/mass_comparison_old.csv", index=False)

print("\nComparison saved to results/mass_comparison_old.csv")