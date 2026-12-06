## README

### Project Description

This project aims to reproduce Figures 3c and 3d from [Summarizing RNA Structural Ensembles via Maximum Agreement Secondary Structures](https://www.biorxiv.org/content/10.64898/2026.02.25.708069v1) by Gu et al. (2026).

The reproduction compares the feature coverage of MASS-BEAM-1000 against the BP-dist + Ward baseline on 128 RNA structural ensembles from the provided CoDNaS-RNA dataset.

### Operating System and Hardware Specifications

1. Operating System:

- Name: bs203
- Linux Distribution: Debian
- Kernel version: 6.1.0-54-amd64

2. Hardware Specifications:

- Architecture: x86_64
- CPU: Intel Xeon W3-2435
- Logical CPU Cores: 16
- RAM: 62 GiB
- GPU: NVIDIA RTX 4500 Ada Generation
- GPU Memory: 24 GiB

3.  Hardware Requirements

    The authors don't mention minimum hardware requirements. According to them, the MASS-BEAM algorithm doesn't require a special GPU environment.

4.  Software versions:
    The versions have been tested and verified sucessfully.

         | Expected version | Installed version |
         | ---------------- | ----------------- |
         | Python ≥ 3.7     | Python 3.9.5      |
         | NumPy ≥ 1.19.0   | 2.0.2             |
         | pandas ≥ 1.3.0   | 2.3.3             |
         | gurobipy ≥ 9.0.0 | -                 |
         | psutil ≥ 5.8.0   | 7.2.2             |

### Installation

All computational work is performed on a FIDS Linux workstation at the University of Regensburg. Conda is required to set up the computational environment.

1. Clone the authors' implementation and this repository into the same directory:

   `git clone https://github.com/elkebir-group/MASS.git`

   `git clone https://github.com/jakobtitz/mass-reproduction.git`

   `cd mass-reproduction`

   MASS implementation commit: **b61fb1ed07783613c3ceeec5fe06e000700d17ae**

2. Create and activate the virtual environment

   The environment.yml specifies Python 3.9 and the required dependencies based on the authors' requirements.txt.

   `conda env create -f environment.yml`

   `conda activate mass`

   `cd ../MASS`

### Initial Test

Run MASS-BEAM-1000 on the example dataset provided by the authors:

`mkdir -p test_outputs`

```
python src/MASS.py \
 --input data/example_input.fasta \
 --tau 2 \
 --algorithm mstp_beam \
 --beam-value 1000 \
 --output test_outputs/test_beam1000.csv

```

The results are then saved in test_outputs/. The result was successful if the column "status" contains a "SUCCESS".

### Current Project Status

The conda environment has been setup, all all dependencies required for MASS-BEAM-1000 have been installed and the inital test worked successfully.

## Reproduction Results

### Reproduction Approach

The reproduction was performed in two stages:

1. Reproducing the analysis notebook provided by the authors using their existing MASS-BEAM-1000 results and recomputing the BP-dist + Ward baseline.
2. Executing the MASS-BEAM-1000 on the 128 RNA structural ensembles from teh CoDNaS-dataset.

For the first stage, additional dependencies had to be installed because the MASS-data repository didn't provide a dedicated environment specification. Additionally, the missing /Figs directory had to be created manually even tho it was referenced in the authors notebook.

The most successful attempt at reproducing the analysis notebook was using Python 3.10 and SciPy 1.15.0:

```
conda activate mass-scipy
cd MASS-data/analysis

jupyter nbconvert --to notebook --execute codnas-rna-validation.ipynb \
    --output codnas-rna-validation-scipy-executed.ipynb \
    --ExecutePreprocessor.kernel_name=mass-scipy \
    --ExecutePreprocessor.timeout=-1
```

For the independent MASS experiments, the original mass environment was used. The experiments were automated using run_mass_beam.py (see (scripts/run_mass_beam.py)):

```
conda activate mass
python scripts/run_mass_beam.py
```

More detailed instructions and encountered issues can be found in the reproducibility_log.

### Comparison with published results

The following table compares the published mean AUC values with the own obtained results:
| Method | Published AUC | Reproduced AUC | Absolute deviation |
| --- | --- | --- | --- |
| MASS-BEAM-1000 | 0.699 | 0.698911 | 0.000089 |
| BP-dist + Ward | 0.646 | 0.678670 | 0.032670 |

The mean AUC of MASS-BEAM-1000 was successfully reproduced within the rounding precision of the authors result. However, the mean AUC of BP-dist + Ward was around 5.6% higher than reported in the paper.

### Deviations and Possible Explanations

The first reproduction using SciPy 1.13.1 provided a mean AUC of 0.683045 for BP-dist + Ward. An issue with SciPy's hierarchical clustering (see reproducibility_log for more details and troubleshooting) prevented the baseline from achieving full feature coverage at the maximum number of clusters in multiple ensembles. 

Updating then SciPy to version 1.15.0 resolved this issue and reduced the mean AUC deviation a little. The remaining deviation though cannot be fully explained. Differences between the authors analysis implementation and the implementation used to generate the published figures may be a possible explanation, but this is only a hypothesis. 

The diagonistics as well as the results are fully explained in the reproducibility_log as well as in the /scripts folder. 

### Independent MASS-BEAM-1000 Experiments


