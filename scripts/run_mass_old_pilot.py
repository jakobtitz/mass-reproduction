from pathlib import Path
import subprocess
import sys
import re

input_dir = Path("MASS-data/data/CoDNaS-RNA")
reference_dir = Path("MASS-data/results/CoDNaS-RNA")
output_dir = Path("results/mass_old_pilot")

output_dir.mkdir(parents=True, exist_ok=True)

reference_file = next(
    reference_dir.glob("*7b52d18ecb*mstp_beam1000*.csv")
)

match = re.fullmatch(
    r"(.+)_mstp_beam1000_tau_(\d+)_to_(\d+)\.csv",
    reference_file.name
)

ensemble, tau_min, tau_max = match.groups()

input_file = input_dir / f"{ensemble}.fasta"
output_file = output_dir / reference_file.name

if output_file.exists():
    raise FileExistsError(output_file)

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