## Reprodicbility Log 

1. Setup on remote FIDS server (bs203)
    - Connected via VPN and SSH with bs203.ur.de 
    - Tried creating a new folder with my username inside /localtmp
    - Couldn't find that folder the next day anymore (tried finding with sudo, got a message that an administrator was informed)
    - Created a folder then under Home/tij29772/Dokumente/Reproducible_DS/ and cloned my git repo in there
    - Tried installing conda with apt, didn't work (tried sudo here as well)
    - Installed miniconda using "wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh" 
    - Reconsidered because of some potential missing packages in miniconda
    - Installed anacoda using "wget https://repo.anaconda.com/archive/Anaconda3-2026.07-1-Linux-x86_64.shc"
    - Verified installtion with "sha256sum Anaconda3-2026.07-1-Linux-x86_64.sh" -> correct SHA-sum appeared 
    - w