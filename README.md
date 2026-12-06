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

3. Hardware Requirements

    The authors don't mention minimum hardware requirements. According to them, the  MASS-BEAM algorithm doesn't require a special GPU environment. 

4. Software versions: 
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

## Reproduction

### Reproduction issues: 

1. No jupyter + scipy etc. in the as requirements.txt 
    - Jupyter, scipy etc. are missing in the MASS-data repo. There's no dedicated requirements.txt or similar and the dependencies and libraries installed with the MASS repo are not sufficient for running the analysis notebook. 
    - Therefore, I installed manually (see reproducibility_log) the libraries, pinning numpy and pandas to preserve the original versions from the authors requirements.txt
2. /Figs folder not existent
    - The authors reference a /Figs folder in their analysis notebook, which was not present in their repo.
    - I created one manually (see reproducibility_log)
3. The results from the analysis notebook don't match the authors results. 
    - 


