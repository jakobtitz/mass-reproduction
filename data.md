## Data

### Dataset Description

The reproduction uses the CoDNaS-RNA dataset, which contains different experimentally observed structures of RNA molecules.

For Figures 3c and 3d, we use the 128 RNA structural ensembles provided the authors in the MASS-data repository.

Each ensemble is stored as a FASTA file containing RNA sequences and their corresponding secondary structures in dot-bracket notation.

### Data Source and Access

The data:

- Original database: `https://codnas-rna.bioinformatica.org/`
- Authors' processed dataset: `https://github.com/elkebir-group/MASS-data`
- Relevant directory: `data/CoDNaS-RNA/`
- Format: `FASTA (.fasta)`

To download the dataset, clone the authors' repository:

`git clone https://github.com/elkebir-group/MASS-data.git`

`cd MASS-data`

The exact commit used for this reproduction is: **68be35adde6f66e7c12d3c56d70431810d06c2a4**

### Data Verification

Data access could be verified successfully:

1. Verify number of FASTA files:
   `find data/CoDNaS-RNA -maxdepth 1 -type f -name "*.fasta" | wc -l`

2. Inspect the input format:

`head -n 3 data/CoDNaS-RNA/*.fasta | head -n 5`

The file contains RNA sequences and corresponding secondary structures in dot-bracket notation.

3. Verify access to the authors' reference outputs:

`ls results/CoDNaS-RNA/ | head`

The directory contains the authors' MASS-BEAM-1000 result files.

4. Verify access to the analysis notebook:
   The notebook is located under /analysis/codnas-rna.ipynb.

### Data Preparation

The authors provide the RNA ensembles in a format compatible with MASS, therefore no additional preprocessing is required and the files can be used for reproduction. The existing results in results/CoDNaS-RNA/ will then serve as reference outputs for comparison.
