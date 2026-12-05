# Environment

Two environments are used, both tested from scratch on Linux x86-64 (December 2026).

## R pipeline and website: conda

```bash
conda env create -f mapping/environment.yml     # or: mamba / micromamba create -f ...
conda activate weeks-out-mapping
```

It pins R 4.5, **bibliometrix 5.6.0**, igraph 2.3.4, FactoMineR 2.17, DiagrammeR,
knitr/rmarkdown and Quarto, from conda-forge. The exact versions of every loaded R
package of the reference run are in `results/mapping/sessionInfo.txt`.

Why conda and not `renv`: bibliometrix pulls about 150 compiled dependencies; conda-forge
ships them as binaries, so the environment builds in minutes without compilers. Users of
RStudio/Positron with their own R can instead install the packages listed above from CRAN
(`install.packages(c("bibliometrix", "igraph", "FactoMineR", "DiagrammeR",
"DiagrammeRsvg", "rsvg", "knitr", "rmarkdown"))`) and should get the same tables if the
versions match.

## Python (input preparation and figure code): venv

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r mapping/requirements.txt
```

`prepare_input.py` uses only the standard library; `make_figures.py` needs numpy and
pandas (pinned in `mapping/requirements.txt`). The conda environment above also contains
them, so one environment is enough if you prefer.

## LaTeX (figures and paper)

`pdflatex` with `pgfplots` and `standalone`, plus `pdftocairo` (poppler) for SVG. Any TeX
Live works; the light option for R users is **TinyTeX**:

```r
install.packages("tinytex"); tinytex::install_tinytex()
tinytex::tlmgr_install(c("pgfplots", "standalone", "ieeetran"))
```
