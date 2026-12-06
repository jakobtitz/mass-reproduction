from pathlib import Path
import subprocess
import sys
import re

input_dir = Path("MASS-data/data/CoDNaS-RNA")
reference_dir = Path("MASS-data/results/CoDNaS-RNA")
output_dir = Path("results/mass_old_reproduced")

output_dir.mkdir(parents=True, exist_ok=True)

reference_files = sorted(
    reference_dir.glob("*_mstp_beam1000_tau_*_to_*.csv")
)

print(f"Found {len(reference_files)} reference files")

for i, reference in enumerate(reference_files, start=1):

    # Extract ensemble name and tau range from filename
    match = re.fullmatch(
        r"(.+)_mstp_beam1000_tau_(\d+)_to_(\d+)\.csv",
        reference.name
    )

    ensemble, tau_min, tau_max = match.groups()

    input_file = input_dir / f"{ensemble}.fasta"
    output_file = output_dir / reference.name

    print(f"\n[{i}/{len(reference_files)}] {ensemble}", flush=True)

    command = [
        sys.executable,
        "MASS-old/src/MASS.py",
        "--input", str(input_file),
        "--tau-range", tau_min, tau_max,
        "--algorithm", "mstp_beam",
        "--beam-value", "1000",
        "--output", str(output_file)
    ]

    subprocess.run(command, check=True)

print("\nAll experiments completed.")