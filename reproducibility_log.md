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
    jupyter nbconvert --to notebook --execute codnas-rna.ipynb --output codnas-rna-executed.ipynb. --ExecutePreprocessor.kernel_name=mass --ExecutePreprocessor.timeout=-1
    ```
  - Received an import error (matplotlib)
  - Checked for missing imports in the overall repo "MASS-data" and identified the following missing imports
    - matplotlib
    - seaborn
    - scipy
    - sklearn
  - Installed all the missing imports while fixing pandas and numpy; they have already been installed with the requirements.txt and used in a initial run, therefore we need to fix their versions to preserve reproducibility
    ```
    python -m pip install --no-cache-dir \
    "numpy==2.0.2" "pandas==2.3.3" \
    matplotlib seaborn scipy scikit-learn 
    ```
  - Checked imports: `python -c "import numpy, pandas, matplotlib, seaborn, scipy, sklearn, ipykernel, nbconvert; print('OK')"`
  - Ran the analysis notebook with the command mentioned above
  - Encountered the error of not having a "/Figs"-folder in our root analysis directory, which is referenced in the notebook as the saving folder
  - Created a directory manually via the CLI: `mkdir -p ../Figs`