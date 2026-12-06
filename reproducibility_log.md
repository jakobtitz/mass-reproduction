## Reprodicibility Log

### Deliverable 2

1. Setup on remote FIDS server (bs203)
   - Connected via VPN and SSH with bs203.ur.de
   - Tried creating a new folder with my username inside /localtmp
   - Couldn't find that folder the next day anymore (tried finding with sudo, got a message that my rights weren't sufficient and an administrator has been informed)
   - Created a folder then under Home/tij29772/Dokumente/Reproducible_DS/
   - Tried installing conda with apt, didn't work (tried sudo here as well)
   - Installed anacoda using "wget https://repo.anaconda.com/archive/Anaconda3-2026.07-1-Linux-x86_64.sh"
   - Received error message:

     `[PYI-2055142:ERROR] Failed to extract libssl.so.3: failed to open target file!`
     `fopen: Disk quota exceeded`

   - Decided to go with miniconda instead as its installation package is way smaller and it suffices the requirements: `wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh`
   - Installed miniconda: `bash Miniconda3-latest-Linux-x86_64.sh`

2. Clone MASS Repo (following the authors README.md):
   - Cloned MASS Repo containing software dependencies and the MASS algorithm: `git clone https://github.com/elkebir-group/MASS.git`
   - Created and activated conda environment:
     - `conda create -n mass python=3.9 -y`
     - for some reason, there was a lock issue (I assume it has to with locking not being permitted on the FIDS workstations)

       `Collecting package metadata (repodata.json): failed`
       `LockError: Failed to acquire lock.`

     - Miniconda has a ["no lock installation"](https://docs.conda.io/projects/conda/en/stable/commands/create.html), so I tried installing without using a lock: `conda create -n mass python=3.9 -y --no-lock`
     - Now it worked, so I activated using: `conda activate mass` and verified the correct pyton version `python --version`

3. Installing software dependencies
   - `python -m pip install -r requirements.txt`
   - Inspected package versions: the authors mentioned to grab a gurobi license but as Gurobi is only used for running MASS ILP and as we only run MASS MSTP-BEAM, we don't need to check that package

   ```
   python --version
   python -c "import numpy; print(numpy.__version__)"
   python -c "import pandas; print(pandas.__version__)"
   python -c "import gurobipy; print(gurobipy.gurobi.version())"
   python -c "import psutil; print(psutil.__version__)"

   ```

4. Running an examplary experiment
   - Using the authors command from the README

   ```
   python src/MASS.py \
   --input data/example_input.fasta \
   --tau 2 \
   --algorithm mstp_beam \
   --beam-value 1000 \
   --output test_outputs/test_beam1000.csv
   ```

   - According to the README, the output csv should contain a row "status" = "SUCCESS" which I could identify in this case (see test-output/test_beam1000.csv). Alternatively, one can also take a look at the .log file (see also test_output/test_beam1000.log).

5. Inspecting software and hardware specifications
   - Inspected Operating System specifications:

     ```
     hostname
     cat /etc/os-release
     uname -r
     ```

   - Inspected CPU: `lscpu | grep -E "Model name|CPU\(s\):|Architecture:"`
   - Inspected RAM: `free -h `
   - Inspected GPU: `nvidia-smi`

### Deliverable 3

1. Setup jupyter on remote server

- Initially wanted to run the VS-Code Extension of Jupyter on the remote server
- Didn't have enough disk storage, checked with: `quota -s`
- Identified that I exceeded the limit by 20 MB (Limit: 5120 MB, my quota: 5140 MB)
- Freed up space by deleting one of the unnused VC-Code server:
  - checked how much space they obtain: `du -sh ~/.vscode-server/cli/servers/*`
  - checked which one's are active: `ps -u "$USER" -o pid,args | grep vscode-server`
  - checked whether the unused has any running processes (if returns nothing, no running processes): `pgrep -af 69047191`
  - removed the unncessary installation: `rm -rf ~/.vscode-server/cli/servers/Stable-69047191fc427f2f92828279aae1d90d8eeda7ab`
- Checked the disk storage again, freed around 1 GB
- Installed ipykernel as well as nbconvert for executing an jupyter notebook in the command line: `conda install nbconvert ipykernel`
- Registered the conda env: `python -m ipykernel install --user --name mass --display-name "Python (mass)"`

2. Run authors analysis notebook for establishing a comparable baseline

- Activated the conda env: `conda activate mass`
- Ran the analysis notebook:
  ```
  jupyter nbconvert --to notebook --execute codnas-rna.ipynb --output codnas-rna-executed.ipynb --ExecutePreprocessor.kernel_name=mass --ExecutePreprocessor.timeout=-1
  ```
- Received an import error (matplotlib)
- Checked for missing imports in the repo "MASS-data" and identified the following missing dependencies
  - matplotlib
  - seaborn
  - scipy
  - sklearn
- Installed all the missing imports while fixing pandas and numpy; they have already been installed with the requirements.txt and used in a initial run, therefore I needed to pin their versions to preserve reproducibility
  ```
  python -m pip install --no-cache-dir \
  "numpy==2.0.2" "pandas==2.3.3" \
  matplotlib seaborn scipy scikit-learn
  ```
- Checked imports: `python -c "import numpy, pandas, matplotlib, seaborn, scipy, sklearn, ipykernel, nbconvert; print('OK')"`
- Ran the analysis notebook with the command mentioned above
- Encountered the error of not having a "/Figs"-folder in the root directory, which is referenced in the notebook as the saving folder
- Created a directory manually via the CLI: `mkdir -p ../Figs`
- Ran the notebook again (without having touched the authors code), received first results (see figures/first_run_analysis_nb/) but also warnings about deprecated NumPy and Seaborn functions as well as the Matplotlib layout figure. Didn't do anything about it after short consideration as the notebook still ran successfully.

3. Comparing own results with the published results

- Compared the generated Figures 3c and 3d with the matching figures in the original paper (Section 5.2)
- The analysis notebook generates 3 pdfs (see /figures/first_run_analysis_nb) which differ in the RNAconsensus baseline used but as this was excluded in the CoDNaS-RNA analysis by the authors, I only focused on comparing MASS-BEAM-1000 and BP-dist + Ward. I used the Codas_ILC.pdf as my main reference
- Identified several visual differences:
  - BP-dist + Ward curve doesn't reach full feature coverage at a relative number of clusters of 1
  - Coverage curves of the two algorithms intersect, in contrast to the paper
  - AUC distribution of BP-dist + Ward deviates from the authors results
- Copied the authors notebook to investigate the numerical deviations with: `cp codnas-rna.ipynb codnas-rna-validation.ipynb`
  - Added code cells (see first cell in /scripts/deviations_analysis_nb.ipynb) to count number of RNA ensembles and statistics of AUC values
  - Executed the extended notebook:
    ```
    jupyter nbconvert --to notebook --execute codnas-rna-validation.ipynb --output codnas-rna-validation-executed.ipynb --ExecutePreprocessor.kernel_name=mass --ExecutePreprocessor.timeout=-1
    ```
  - Obtained that both methods included all 128 RNA ensembles as well as the following AUC values (see /scripts/codnas-rna-validation-executed.ipynb for results)
    | Method | Published AUC | Reproduced AUC | Absolute deviation |
    | -------------- | ------------: | -------------: | -----------------: |
    | MASS-BEAM-1000 | 0.699 | 0.698911 | 0.000089 |
    | BP-dist + Ward | 0.646 | 0.683045 | 0.037045 |
  - Mean AUC of MASS-BEAM-1000 matches the authors results when rounded to three decimales
  - Mean AUC of BP-dist + Ward is around 5.73% higher than stated in the paper
  - MASS-BEAM-1000 still achieves higher AUC, but its relative improvement over the baseline decreased from 8.20% to 2.32%

4. Investigating the deviations of the BP-dist + Ward baseline

- As BP-dist + Ward curve doesn't reach full feature coverage, I investigated the coverage values at the relative number of clusters of 1 (tau = m); see second and third cell in scripts/deviations_analysis_nb.ipynb
- When allowed number of clusters = number of input structures => full feature coverage has to be possible as each structure can be assigend to one cluster
- Obtained the following results:
  | Method | Endpoint observations | Mean coverage | Minimum coverage | Maximum coverage |
  | -------------- | --------------------: | ------------: | ---------------: | ---------------: |
  | MASS-BEAM-1000 | 121 | 1.000000 | 1.000000 | 1.000000 |
  | BP-dist + Ward | 121 | 0.876413 | 0.104478 | 1.000000 |
- Identified 86 RNA ensembles for which BP-dist + Ward doesn't achieve full feature coverage at tau = m as well as the fact that only 121 RNA ensembles were available even though the AUC analysis included 128 ensembles
- Inspected authors implementation of Ward clustering in analysis/utils.py, in particular the function:
  ```
  cluster_dotbrackets_by_ward():
  Z = linkage(X, method="ward", metric="euclidean")
  labels = fcluster(Z, t=n_clusters, criterion="maxclust")
  ```
- The criterion `maxclust` generates at most the specified number of clusters, whereas the authors mention that they obtained exactly tau clusters (Section 4.4)
- Compared the requested and actual number of clusters using the authors original clustering function (see fourth cell in scripts/deviations_analysis_nb.ipynb) and obtained that the actual number frequently differs from the requested number, often by exactly 2 clusters. This could potentially explain the incomplete feature coverage of BP-dist + Ward
  | Requested clusters | Actual clusters |
  | -----------------: | --------------: |
  | 3 | 1 |
  | 4 | 2 |
  | 5 | 3 |
  | 7 | 5 |
  | 25 | 18 |

5. Investigating a potential SciPy compatibility issue

- Found a reported bug about the behaviour of SciPy's fcluster() function with the `maxclust` criterion:
  - [SciPy issue](https://github.com/scipy/scipy/issues/12651)
  - [Corresponding fix](https://github.com/scipy/scipy/pull/21121)
- Bug was fixed in SciPy 1.15.0. This version though requires at least Python 3.10, but the current implementation uses Python 3.9
- As the authors don't specify any SciPy version, this could be one reason that contributes to the deviations I observed
- Decided to execute the unmodified analysis workflow in another environment with a newer SciPy version
- Created a new env: `conda create -n mass-scipy python=3.10 -y --no-lock` and activated it `conda activate mass-scipy`
- Installed the pinned dependencies and registered the new jupyter kernel
  ```
  python -m pip install --no-cache-dir \
    numpy==2.0.2 \
    pandas==2.3.3 \
    matplotlib==3.9.4 \
    seaborn==0.13.2 \
    scikit-learn==1.6.1 \
    scipy==1.15.0 \
    psutil==7.2.2 \
    ipykernel==6.30.1 \
    nbconvert==7.16.6
  ```
- Documented Python version and pinned dependencies of the newly created environment in environment-scipy.yml to allow reproducibility
- Checked versions and whether installation was sucessful and then executed the notebook (see scripts/codnas-rna-validation-scipy-executed.ipynb)
- Obtained the following results:
  | Metric | SciPy 1.13.1 | SciPy 1.15.0 |
  | ---------------------------------- | -----------: | -----------: |
  | Mean MASS AUC | 0.698911 | 0.698911 |
  | Mean Ward AUC | 0.683045 | 0.678670 |
  | Mean Ward endpoint coverage | 0.876413 | 1.000000 |
  | Incomplete Ward endpoint ensembles | 86 | 0 |
- No deviations between requested and actual cluster counts showing that the hypothesis about the compability issue was potentially correct
- Mean Ward AUC still deviates from the original value of 0.646 and 7 ensembles still lack endpoint observations (needs further investigation)

6. Investigating the AUC devation of Ward

- Investigated the seven missing endpoints and identified that Ward baseline inherits the tested tau values from existing MASS results (see cells 5 and 6 in /scripts/deviations_analysis_nb.ipynb)
- Compared feature coverage of both methods at tau = 1 when having all 128 ensembles and obtained identical feature coverage (within floating point precision)
- As both methods achieve identical feature coverage at tau = 1 and at all available tau = m observations, I suspected that the remaining AUC deviations originates from computation processing of Ward partitions
- The authors may have used different versions of the analysis implementation to generate the results as they've also included the RNAconcensus in their notebook but excluded it from the papers figure
- Stopped investigating and proceeded with reproducing MASS-Beam-1000 experiments, therefore the remaining AUC deviation is unresolved

7. Reproducing MASS-BEAM-1000

- Switched back to my original mass env: `conda activate mass` and cd'ed into my root directory mass-reproduction in which both repos MASS and MASS-data are present
- Executed MASS-BEAM-1000 with a beam width of 1000 and tau ranging from 1 to 3 following the code from the authors README
  ```
  python MASS/src/MASS.py     --input MASS-data/data/CoDNaS-RNA/Cluster_0_combined_structures_5c33950e78.fasta     --tau-range 1 3     --algorithm mstp_beam     --beam-value 1000     --output results/mass_pilot_standard/Cluster_0_combined_structures_5c33950e78_mstp_beam1000_tau_1_to_3.csv
  ```
- Compared the generated CSV with the original and obtained identical numerical results
- Created a script (see scripts/run_mass_beam.py) that automates running the experiments using the tau ranges extracted from the authors result filenames
- Executed the script using `python scripts/run_mass_beam.py` while at the same time keeping track of the storage use with `quota -s`
- Verified that all results executed successfully: 128 RAN ensembles, 933 individual experiments (all returned Status SUCCESS) and no missing weighted feature coverage values

  ```
  # in the terminal
  python - <<'PY'
  import pandas as pd
  from pathlib import Path

  files = sorted(Path("results/mass_reproduced").glob("*.csv"))
  df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)

  print("Number of CSV files:", len(files))
  print("Total experiments:", len(df))

  print("\nExperiment statuses:")
  print(df["status"].value_counts(dropna=False))

  print("\nMissing weighted coverage values:")
  print(df["feature_coverage_percent_weighted"].isna().sum())
  PY
  ```

- Created a script (see scripts/compare_mass_results.py and results/mass_comparison.csv) to compare the numerical results of all experiments with the ones from the authors and obtained the following results after running `python scripts/compare_mass_results.py`
  | Metric | Identical results | Deviating results |
  | --------------------------- | ----------------: | ----------------: |
  | Selected features | 808 | 125 |
  | Number of clusters | 916 | 17 |
  | Objective value | 808 | 125 |
  | Total features | 933 | 0 |
  | Unweighted feature coverage | 808 | 125 |
  | Weighted feature coverage | 798 | 135 |
- Also obtained a mean absolute deviation of 0.302 percentage points and a max absolute deviation of 37.014 percentage points for weighted feature coverage
- Identified deviations in weighted feature coverage in 22 of the 128 RNA ensembles, interestingly all of the 125 deviating objective values were higher than the authors original values

8. Investigating deviations in the MASS-BEAM-1000 result

- Investigated the commit history of the original repo and identified a implementation update on November 5, 2026
  - [Commit](https://github.com/elkebir-group/MASS/commit/d1da1d71e592674898926113a027433fa643625e)
  - Instead of executing beam search once for the max tau value and then taking the solutions for smaller tau values from this computation, now the beam search is executed separately for each tau value
  - Identified that the commit I used for my reproduction (b61fb1ed07783613c3ceeec5fe06e000700d17ae) was created after this implementation update
- Decided to investigate whether the older implementation would yield the authors results
- Created a separate working directory using git worktree to preserve the existing MASS installation:
  `git -C MASS worktree add --detach "$PWD/MASS-old" f36cac69935bd3e67ac7a7162fc4b997057c61af`
- Selected the RNA ensemble with the highest absolute deviation in weighted feature coverage (37 percentage points)
- Created another script (see scripts/run_mass_old_pilot.py) for testing this specific RNA ensemble on the old implementation (preserved original dataset, beam width, tau range etc.)
  `python scripts/run_mass_old_pilot.py`
- Compared results and obtained the exact numerical results from the authors paper
- Inferred that the implementation changes from the November commit were responsible for the deviations from the first BEAM-run
- Decided to repeat the complete experiments using the older implementation to exactly reproduce the authors results
- Unfortunately, the exact commit used by the authors to generate the results is unknown. Therefore, I took the April 2026 commit, assuming that it was closest to the version used by the authors, as the preceding commit was from November 2025 and the paper was published in February 2026
- Created a copy of scripts/run_mass_beam.py named scripts/run_mass_beam_old.py (see scripts/), adjusted implementation path and output directory and executed: `python scripts/run_mass_beam_old.py`
- Created a copy of scripts/compare_mass_results.py named scripts/compare_mass_results_old.py, adjusted the input directory and output filename and executed: `python scripts/compare_mass_results_old.py`
- Obtained the following results:
  | Metric | Identical (November) | Identical (April) |
  | --------------------------- | -------------------: | ----------------: |
  | Selected features | 808 | 906 |
  | Number of clusters | 916 | 929 |
  | Objective value | 808 | 906 |
  | Total features | 933 | 933 |
  | Unweighted feature coverage | 808 | 906 |
  | Weighted feature coverage | 798 | 882 |
- Reduced number of deviating objective values from 125 to 27 and number of deviating feature coverage values from 135 to 51
- Reduced mean absolute deviation in weighted feature coverage rom 0.302 to 0.075 percentage points and the max absolute deviation from 37.014 to 16.355 percentage points
- Reduced number of RNA ensembles with deviating weighted feature coverage values from 22 to 15
- The results suggest that the changes introduced in the November commit explain a substantial amount of the previously seen numerical values. However, some numerical deviations remain. Guesses about their reasons might be differences in dependency versions and potentially the uncertainty about the exact commit used by the authors for generating their results
- Decided not to further investigate those deviations and continued reproducing Figure 3c and 3d with my own genereated MASS-BEAM results

9. Reproducing Figures 3c and 3d

- Investigated commit history of MASS-data repo to check whether an older version of the analysis notebook was available that could potentially explain the remaining deviations in the BP-dist + Ward results
- The repo only contains two commits, of which the first only contains the license, therefore I proceeded with the existing analysis notebook
- Created a copy of codnas-rna.ipynb (the analysis notebook), codnas-rna-reproduced.ipynb with `cp -n codnas-rna.ipynb codnas-rna-reproduced.ipynb`
- Modified that notebook to load my generated MASS results from results/mass_old_reproduced/ and save the figures to results/reproduced_mass_analysis_nb/
- Added a function that normalizes NumPy int representations in the generated CSVs to make sure that they are compatible with the authors parsing function. Additionally, added validation checks and CSV exports for the calculated AUC and feature coverage values
- Switched back to the newer SciPy environment `conda activate mass-scipy` and executed the notebook
  ```
  jupyter nbconvert --to notebook --execute codnas-rna-reproduced.ipynb --output codnas-rna-reproduced-executed.ipynb --ExecutePreprocessor.kernel_name=mass-scipy --ExecutePreprocessor.timeout=-1
  ```
- Obtained the following AUC values for all 128 RNA ensembles for both methods without failures
  | Method | Published mean AUC | Reproduced mean AUC | Absolute deviation |
  | -------------- | -----------------: | ------------------: | -----------------: |
  | MASS-BEAM-1000 | 0.699 | 0.699005 | 0.000005 |
  | BP-dist + Ward | 0.646 | 0.678670 | 0.032670 |

- Reproduced successfully the mean AUC of MASS-BEAM-1000 to the precision reported by the authors
- Mean AUC of BP-dist + Ward stays identical to the value received in the previous analysis

10. Evaluating the reproduced results

- Organized the generated figures and numerical results into different directories
- Saved the figure 3 from the original paper under figures/original_paper
- Created a script (see scripts/evaluate_results.py) to further analyse the feature coverage and auc results and executed it: `python scripts/evaluate_results.py`
- Used the same interpolation procedure as the authors to compare the mean feature coverage curves of figure 3c and obtained the following results:
  | Metric | Result |
  | ---------------------------------- | ---------------------: |
  | Number of interpolation points | 100 |
  | MASS achieves higher mean coverage | 95 |
  | Identical mean coverage | 5 |
  | Ward achieves higher mean coverage | 0 |
  | Maximum coverage advantage | 3.35 percentage points |
- Compared then the individual AUC values of all 128 RNA ensembles from figure 3d and obtained the following results
  | Metric | Result |
  | ------------------------- | -----: |
  | Number of RNA ensembles | 128 |
  | MASS achieves higher AUC | 62 |
  | Identical AUC | 56 |
  | Ward achieves higher AUC | 10 |
- Used numerical tolerance of 10^-12 to account for floating-point rounding errors
- Concluded that MASS achieves equal or higher mean feature coverage at all evaluated interpolation points even though it not always outperforms Ward
- Visually compared the reproduced figures with the original ones
- Reproduced results support the scientific claim although not as strong as in the paper (further interpretation see README)
