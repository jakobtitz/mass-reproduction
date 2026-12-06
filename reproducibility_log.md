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

     - Miniconda has a ["no lock installation"] (https://docs.conda.io/projects/conda/en/stable/commands/create.html), so I tried installing without using a lock: `conda create -n mass python=3.9 -y --no-lock`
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
- Installed all the missing imports while fixing pandas and numpy; they have already been installed with the requirements.txt and used in a initial run, therefore we need to pin their versions to preserve reproducibility
  ```
  python -m pip install --no-cache-dir \
  "numpy==2.0.2" "pandas==2.3.3" \
  matplotlib seaborn scipy scikit-learn
  ```
- Checked imports: `python -c "import numpy, pandas, matplotlib, seaborn, scipy, sklearn, ipykernel, nbconvert; print('OK')"`
- Ran the analysis notebook with the command mentioned above
- Encountered the error of not having a "/Figs"-folder in the root directory, which is referenced in the notebook as the saving folder
- Created a directory manually via the CLI: `mkdir -p ../Figs`
- Ran the notebook again (without having touched the authors code), received first results (see /results) but also warnings about deprecated NumPy and Seaborn functions as well as the Matplotlib layout figure. Didn't do anything about it after short consideration as the notebook still ran successfully.

3. Comparing own results with the published results
 - Compared the generated Figures 3c and 3d with the matching figures in the original paper (Section 5.2)
 - The analysis notebook generates 3 pdfs (see /figures) which differ in the RNAconsensus baseline used but as this was excluded in the CoDNaS-RNA analysis by the authors, I only focused on comparing MASS-BEAM-1000 and BP-dist + Ward. I used the Codas_ILC.pdf as my main reference 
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
   - Obtained that both methods included all 128 RNA ensembles as well as the following AUC values: 
      | Method         | Published AUC | Reproduced AUC | Absolute deviation |
      | -------------- | ------------: | -------------: | -----------------: |
      | MASS-BEAM-1000 |         0.699 |       0.698911 |           0.000089 |
      | BP-dist + Ward |         0.646 |       0.683045 |           0.037045 |
    - Mean AUC of MASS-BEAM-1000 matches the authors results when rounded to three decimales
    - Mean AUC of BP-dist + Ward is around 5.73% higher than stated in the paper
    - MASS-BEAM-1000 still achieves higher AUC, but its relative improvement over the baseline decreased from 8.20% to 2.32%

4. Investigating the deviations of the BP-dist + Ward baseline 
  - As BP-dist + Ward curve doesn't reach full feature coverage, I investigated the coverage values at the number of clusters of 1 (tau = m); see second and third cell in scripts/deviations_analysis_nb.ipynb
  - When allowed number of clusters = number of input structures => full feature coverage has to be possible as each structure can be assigend to one cluster
  - Obtained the following results: 
  | Method         | Endpoint observations | Mean coverage | Minimum coverage | Maximum coverage |
  | -------------- | --------------------: | ------------: | ---------------: | ---------------: |
  | MASS-BEAM-1000 |                   121 |      1.000000 |         1.000000 |         1.000000 |
  | BP-dist + Ward |                   121 |      0.876413 |         0.104478 |         1.000000 |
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
    |                  3 |               1 |
    |                  4 |               2 |
    |                  5 |               3 |
    |                  7 |               5 |
    |                 25 |              18 |
5. Investigating a potential SciPy compatibility issue 
  - Found a reported bug about the behaviour of SciPy's fcluster() function with the `maxclust`criterion: 
    - [SciPy issue](https://github.com/scipy/scipy/issues/12651)
    - [Corresponding fix](https://github.com/scipy/scipy/pull/21121)
  - Bug was fixed in SciPy 1.15.0. This version though requires at least Python 3.10, but the current implementation uses Python 3.9
  - As the authors don't specify any SciPy version, this could be one reason that contributes to the deviations we observed
  - Decided to execute the unmodified analysis workflow in another environment with a newer SciPy version