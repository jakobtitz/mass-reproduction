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
    During the reproduction, two Conda environments were used. The original `mass` environment was used for executing the MASS experiments and the initial analysis notebook. The second environment `mass-scipy` was created to investigate a potential compatibility issue with SciPy.

    | Software     | mass   | mass-scipy |
    | ------------ | ------ | ---------- |
    | Python       | 3.9.5  | 3.10.22    |
    | NumPy        | 2.0.2  | 2.0.2      |
    | pandas       | 2.3.3  | 2.3.3      |
    | psutil       | 7.2.2  | 7.2.2      |
    | matplotlib   | 3.9.4  | 3.9.4      |
    | seaborn      | 0.13.2 | 0.13.2     |
    | SciPy        | 1.13.1 | 1.15.0     |
    | scikit-learn | 1.6.1  | 1.6.1      |
    | ipykernel    | 6.30.1 | 6.30.1     |
    | nbconvert    | 7.16.6 | 7.16.6     |

    Both environments are specified in environment.yml and environment-scipy.yml

### Repository Structure

This repository contains the relevant scripts, notebooks and results to document the reproduction process. The authors' repositories themselves are not included.

- `scripts/`: Python scripts used during the reproduction for executing the MASS experiments, comparing the numerical results and evaluating the reproduced results.
- `notebooks/`: Analysis notebooks and additional diagnostic code used to investigate numerical deviations. The analysis notebooks were executed within the authors' `MASS-data/analysis/` directory.
- `results/`: Numerical comparisons between the authors' results and the reproduced results as well as the exported feature coverage and AUC values.
- `figures/`: Original Figure 3 from the paper as well as the figures obtained during the different stages of the reproduction.
- `test_output/`: Results from the initial test conducted during Deliverable 2.
- `reproducibility_log.md`: Detailed documentation of the reproduction process, including executed commands, encountered issues and their investigation.

The raw outputs of the full MASS experiments are not included in this repository but can be regenerated using the provided
scripts. The numerical comparisons and the results underlying the reproduced figures are included.

### Installation

All computational work was performed on a FIDS Linux workstation at the University of Regensburg. Conda is required to set up the computational environments.

1. Clone this repository and then clone the authors implementation and data repositories into its root directory:

   `git clone https://github.com/jakobtitz/mass-reproduction.git`

   `cd mass-reproduction`

   `git clone https://github.com/elkebir-group/MASS.git`
   `git clone https://github.com/elkebir-group/MASS-data.git`

2. Set the commits used during the reproduction:

   | Repository           | Commit identifier                          |
   | -------------------- | ------------------------------------------ |
   | MASS (November 2026) | `b61fb1ed07783613c3ceeec5fe06e000700d17ae` |
   | MASS (April 2026)    | `f36cac69935bd3e67ac7a7162fc4b997057c61af` |
   | MASS-data            | `68be35adde6f66e7c12d3c56d70431810d06c2a4` |

   `git -C MASS checkout --detach b61fb1ed07783613c3ceeec5fe06e000700d17ae`

   `git -C MASS-data checkout --detach 68be35adde6f66e7c12d3c56d70431810d06c2a4`

   As numerical deviations were identified when using the November implementation, the experiments were repeated using the older April implementation. A separate working directory was created to keep both implementations:

   ```
   git -C MASS worktree add --detach "$PWD/MASS-old" f36cac69935bd3e67ac7a7162fc4b997057c61af
   ```

3. Create and activate the virtual environment

   The environment.yml specifies Python 3.9 and the required dependencies based on the authors' requirements.txt as well as the additional dependencies installed during the reproduction.

   `conda env create -f environment.yml`

   `conda activate mass`

   The `environment-scipy.yml` specifies the second environment using Python 3.10 and SciPy 1.15.0.

   ```
   conda env create -f environment-scipy.yml
   ```

4. Register both environments as Jupyter kernels to allow executing the analysis notebooks from the CLI:

   ```
   conda activate mass
   python -m ipykernel install --user --name mass --display-name "Python (mass)"

   conda activate mass-scipy
   python -m ipykernel install --user --name mass-scipy --display-name "Python (mass-scipy)"
   ```

### Initial Test

Run MASS-BEAM-1000 on the example dataset provided by the authors:

```
conda activate mass
cd MASS

mkdir -p test_outputs


python src/MASS.py \
 --input data/example_input.fasta \
 --tau 2 \
 --algorithm mstp_beam \
 --beam-value 1000 \
 --output test_outputs/test_beam1000.csv

cd ..
```

The results are then saved in test_outputs/ within the MASS repository. The experiment was successful if the column "status" contains a "SUCCESS".

The results from my initial test are provided in `test_output/`.

### Executing the Reproduction

The first analysis notebook execution was performed to establish a comparable baseline and investigate numerical deviations.
For reproducing the final results, only steps 2 and 3 are required. Step 4 provides an additional evaluation of the reproduced results.
More detailed instructions, intermediate steps and encountered issues can be found in the reproducibility log.

1. Execute the authors' analysis notebook using their provided MASS results:

   ```
   conda activate mass
   cd MASS-data/analysis
   mkdir -p ../Figs

   jupyter nbconvert --to notebook --execute codnas-rna.ipynb \
       --output codnas-rna-executed.ipynb \
       --ExecutePreprocessor.kernel_name=mass \
       --ExecutePreprocessor.timeout=-1

    cd ../..
   ```

   The analysis was then repeated using the `mass-scipy` environment due to a potential compatibility issue identified during the first execution. The corresponding notebooks and diagnostics are provided in `notebooks/`.

2. Execute the independent MASS experiments using the April implementation and compare the obtained results with the authors' results.

   Execute the following commands from the root directory of the reproduction repository:

   ```
   conda activate mass

   python scripts/run_mass_beam_old.py
   python scripts/compare_mass_results_old.py

   ```

   The script extracts the tau ranges from the authors' result filenames and executes MASS-BEAM with a beam width of 1000. The individual experiment results are generated in results/mass_old_reproduced/ and the numerical comparison is saved in results/mass_comparison_old.csv.

   The scripts used for the experiments with the November implementation (run_mass_beam.py and compare_mass_results.py) are additionally provided to document and reproduce the investigation of numerical deviations. Further details can be found in the reproducibility log.

3. Execute the analysis notebook using the independently generated MASS results from the April implementation.

   For this step, a copy of the authors' analysis notebook was created and modified to load the independently generated results. The original analysis and plotting methodology was kept. Additionally, a function for normalizing NumPy integer representations, validation checks and CSV exports were added.

   The modified and executed notebook is provided in `notebooks/codnas-rna-reproduced-executed.ipynb`. To execute it again, copy it into the authors' analysis directory:

   ```
   cp notebooks/codnas-rna-reproduced-executed.ipynb \
       MASS-data/analysis/codnas-rna-reproduced.ipynb

   conda activate mass-scipy
   cd MASS-data/analysis

   jupyter nbconvert --to notebook --execute codnas-rna-reproduced.ipynb \
       --output codnas-rna-reproduced-executed.ipynb \
       --ExecutePreprocessor.kernel_name=mass-scipy \
       --ExecutePreprocessor.timeout=-1

   cd ../..
   ```

   The generated figures and numerical results were subsequently organized into `figures/reproduced_mass_analysis_nb/` and `results/reproduced_input/`.

   To evaluate the newly generated results using the script in step 4, copy the exported CSV files to the corresponding directory:

   ```
   mkdir -p results/reproduced_input
    cp results/figures_april/*.csv results/reproduced_input/
   ```

4. Evaluate the reproduced results using the exported feature coverage and AUC values:

   ```
   conda activate mass-scipy
   python scripts/evaluate_results.py
   ```

## Reproduction Results

### Reproduction Approach

The reproduction was performed in two stages:

1. Reproducing the analysis notebook provided by the authors using their existing MASS-BEAM-1000 results and recomputing the BP-dist + Ward baseline.
2. Executing the MASS-BEAM-1000 on the 128 RNA structural ensembles from teh CoDNaS-dataset and reproducing Figures 3c and 3d using the independently generated results.

### Comparison with published results

The following table compares the published mean AUC values with the own obtained results:
| Method | Published AUC | Reproduced AUC | Absolute deviation |
| --- | --- | --- | --- |
| MASS-BEAM-1000 | 0.699 | 0.699005 | 0.000005 |
| BP-dist + Ward | 0.646 | 0.678670 | 0.032670 |

The mean AUC of MASS-BEAM-1000 was successfully reproduced within the rounding precision of the authors result. However, the mean AUC of BP-dist + Ward was around 5.06% higher than reported in the paper.

### Deviations and Possible Explanations

The first reproduction using SciPy 1.13.1 provided a mean AUC of 0.683045 for BP-dist + Ward. A potential issue with SciPy's hierarchical clustering (see reproducibility_log for more details and troubleshooting) prevented the baseline from achieving full feature coverage at the maximum number of clusters in multiple ensembles.

Updating then Python to 3.10 and SciPy to version 1.15.0 resolved this issue for all available endpoint observations and reduced the mean AUC deviation a little. The remaining deviation though cannot be fully explained. Differences between the authors analysis implementation and the implementation used to generate the published figures may be a possible explanation, but this is only a hypothesis.

### Independent MASS-BEAM-1000 Experiments

For the independent MASS experiments, the original `mass` environment was used. All 933 experiments were executed successfully.

Numerical deviations were identified when using the November implementation. After investigating the commit history, an implementation update was identified. The November implementation executes beam search separately for each tau value, whereas the April implementation derives the solutions for smaller tau values from the computation at the maximum tau value. Repeating the experiments using the April implementation reduced the deviations considerably:

| Weighted feature coverage                      | November |  April |
| ---------------------------------------------- | -------: | -----: |
| Identical results                              |      798 |    882 |
| Deviating results                              |      135 |     51 |
| Mean absolute deviation (percentage points)    |    0.302 |  0.075 |
| Maximum absolute deviation (percentage points) |   37.014 | 16.355 |

The exact commit used by the authors is unknown, which, alongside potential differences in dependency versions, could explain the remaining deviations.

### Evaluation of the Scientific Claim

MASS achieves higher mean feature coverage at 95 of the 100 interpolation points and equal coverage at the remaining five. Comparing the individual AUC values, MASS outperforms Ward in 62 ensembles, performs equally well in 56 and performs worse in 10.

The relative improvement in mean AUC decreased from 8.20% in the paper to 3.00% in the reproduction. The absolute difference in mean AUC
decreased from 0.053 to 0.020335. Therefore, the reproduced results support the scientific claim, although the amount of the reported
improvement could not be fully reproduced.

### Deviations from the Reproduction Plan

Following the feedback on my reproduction plan, I decided not to use the originally proposed absolute tolerance of 10^-6 as a strict criterion for successful reproduction. Instead, the numerical deviations were quantified and investigated.

The published individual Ward results and numerical confidence bounds were unavailable. Therefore, the figures were compared visually and
the reported mean AUC values numerically.

The diagnostics, encountered issues and intermediate results are documented in the reproducibility log and the notebooks/ directory.
