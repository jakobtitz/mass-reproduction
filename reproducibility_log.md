## Reprodicibility Log

1. Setup on remote FIDS server (bs203)
   - Connected via VPN and SSH with bs203.ur.de
   - Tried creating a new folder with my username inside /localtmp
   - Couldn't find that folder the next day anymore (tried finding with sudo, got a message that my rights weren't sufficient and an administrator has been informed)
   - Created a folder then under Home/tij29772/Dokumente/Reproducible_DS/ and cloned my git repo in there
   - Tried installing conda with apt, didn't work (tried sudo here as well)
   - Installed anacoda using "wget https://repo.anaconda.com/archive/Anaconda3-2026.07-1-Linux-x86_64.shc"
   - Received error message:
     `[PYI-2055142:ERROR] Failed to extract libssl.so.3: failed to open target file!`
     `fopen: Disk quota exceeded`
   - Decided to go with miniconda instead as its installation package is way smaller and it suffices the requirements: `wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh`
   - Installed miniconda: `bash Miniconda3-latest-Linux-x86_64.sh`

2. Clone MASS Repo (following the authors README.md):
   - Cloned MASS Repo containing software dependencies and the MASS algorithm: `git clone https://github.com/elkebir-group/MASS.git`
   - Created and activated conda environment:
     - `conda create -n mass python=3.9 -y`
     - for some reason, there was a lock issue (I assume it has to with locking not permitted)
       `Collecting package metadata (repodata.json): failed`
       `LockError: Failed to acquire lock.`
     - Miniconda has a ["no lock installation"] (https://docs.conda.io/projects/conda/en/stable/commands/create.html), so I tried installing without using a lock: `conda create -n mass python=3.9 -y --no-lock`
     - Now it worked, so I activated using: `conda activate mass` and verified the correct pyton version `python --version`
   -
