## README

### Project Description

This project aims to reproduce Figures 3c and 3d from [Summarizing RNA Structural Ensembles via Maximum Agreement Secondary Structures](https://www.biorxiv.org/content/10.64898/2026.02.25.708069v1) by Gu et al. (2026).

The reproduction compares the feature coverage of MASS-BEAM-1000 against the BP-dist + Ward baseline on 128 RNA structural ensembles from the provided CoDNaS-RNA dataset.

### Installation

All computational work is performed on a FIDS Linux workstation at the University of Regensburg. Conda is required to set up the computational environment.

1. Clone the authors' implementation and this repository into the same directory:

`git clone https://github.com/elkebir-group/MASS.git`

`git clone https://github.com/jakobtitz/mass-reproduction.git`
`cd mass-reproduction`

2. Create and activate the virtual environment
The environment.yml specifies Python 3.9 and the required dependencies based on the authors' requirements.txt.

conda env create -f environment.yml
conda activate mass
cd ../MASS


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

The results are then saved in test_outputs/test_beam1000.csv. The result was successful if the column "status" contains a "SUCCESS".

### Current Project Status

The conda environment has been setup, all requirements have been installed and the inital test worked successfully.
