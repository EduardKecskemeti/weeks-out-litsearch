# Science mapping of the 182 core papers (bibliometrix)

Scripts, environments and step-by-step documentation for the second part of the
bibliometric study (*Methodology of Research*, assignment 4): the science-mapping
analyses of the 182 core Scopus papers, the figures of the paper and the website.

- **Website with the findings:** <https://eduardkecskemeti.github.io/weeks-out-litsearch/>
- **Paper:** [`paper/science-mapping/Kecskemeti_Science_Mapping_Bibliometrix.pdf`](../paper/science-mapping/Kecskemeti_Science_Mapping_Bibliometrix.pdf)

## Quick start

```bash
conda env create -f mapping/environment.yml && conda activate weeks-out-mapping
python mapping/python/prepare_input.py licensed/scopus_export.csv   # needs a Scopus export, step 1
Rscript mapping/R/run_all.R                                         # tables -> results/mapping/
python mapping/python/make_figures.py && bash mapping/build_figures.sh
cd site && quarto render                                            # website -> site/_site/
```

## Steps

| # | Step | Script | Documentation |
|---|---|---|---|
| 1 | Get the 182 records from Scopus and replay the OpenRefine clean-up | `python/prepare_input.py` | [docs/01_data.md](docs/01_data.md) |
| – | Environments (conda for R + Quarto, venv for Python, LaTeX) | `environment.yml`, `requirements.txt` | [docs/02_environment.md](docs/02_environment.md) |
| 2 | Check the input against the reference values | `R/00_check_input.R` | [docs/03_check_input.md](docs/03_check_input.md) |
| 3 | Performance: production, Bradford, Lotka, local citations, RPYS, trend topics | `R/01_performance.R` | [docs/04_performance.md](docs/04_performance.md) |
| 4 | Conceptual structure: thematic map, thematic evolution, factorial analysis | `R/02_conceptual.R` | [docs/05_conceptual.md](docs/05_conceptual.md) |
| 5 | Intellectual structure: co-citation, historiograph | `R/03_intellectual.R` | [docs/06_intellectual.md](docs/06_intellectual.md) |
| 6 | Social structure and bibliographic coupling | `R/04_social.R`, `R/05_coupling.R` | [docs/07_social_coupling.md](docs/07_social_coupling.md) |
| 7 | PRISMA 2020 flow diagram | `R/06_prisma.R` | [docs/08_prisma.md](docs/08_prisma.md) |
| 8 | Figures (TikZ/pgfplots) and paper | `python/make_figures.py`, `build_figures.sh` | [docs/09_figures_paper.md](docs/09_figures_paper.md) |
| 9 | Recompute the 153 numbers quoted in the paper and compare | `R/07_paper_numbers.R` | [docs/10_paper_numbers.md](docs/10_paper_numbers.md) |

`R/run_all.R` runs steps 2–7 and 9 (about 1 min).

## What is in the repository and what is not

| Path | Content | Public |
|---|---|---|
| `mapping/reference/` | EIDs of the 182 papers, Scopus queries, reference values, PRISMA counts and checklist, record-level clean-up edits | yes |
| `mapping/thesaurus_DE.txt`, `stopwords_DE.txt` | analysis thesaurus (14 rules) and stop words | yes |
| `results/mapping/` | every table produced by the R pipeline (aggregates, network layouts), PRISMA diagram, `sessionInfo.txt` | yes |
| `mapping/figures/` | TikZ code, PDF and SVG of the 13 figures | yes |
| `site/` | Quarto website (`_freeze/` keeps the computed pages, so it renders without the licensed data) | yes |
| `licensed/` | Scopus exports (abstracts, keywords, references) | **no**, git-ignored (Elsevier licence) |

## Verified

Before publishing, the whole chain was run from a fresh `git clone` of this repository,
with environments built from `environment.yml` and `requirements.txt`, starting from the
raw Scopus export: every table in `results/mapping/` and every figure file (TikZ, PDF, SVG)
was byte-identical to the committed one, the website rebuilt from the clone had the same
text as the published site, and all 153 numbers quoted in the paper matched the data
(`results/mapping/paper_numbers.csv`). The GitHub Actions workflow re-checks
on each push that `make_figures.py` reproduces the committed figure code from the committed
tables.
