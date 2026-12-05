# Step 8 — Figures and paper

```bash
python mapping/python/make_figures.py   # TikZ/pgfplots code from results/mapping/*.csv
bash mapping/build_figures.sh           # PDF (paper) and SVG (website) of each figure
```

`make_figures.py` writes, for each of the 13 figures, `mapping/figures/<name>.tex` (the
TikZ body) and `<name>-sa.tex` (a standalone wrapper at the IEEE column width, 252 pt, or
text width, 516 pt). Label positions that had to be set by hand to avoid overlaps are in
dictionaries in the script (e.g. `TM_LABEL`, the `show` lists of the networks); if a
network layout changes, the script prints which labels it could not place.

| Figure | Source table(s) |
|---|---|
| `annual` | `avgcit.csv` |
| `bradford` | `bradford.csv` |
| `lotka` | `lotka.csv`, `lotka_fit.csv` |
| `rpys` | `rpys.csv` (peak labels from `rpys_top_references.csv`) |
| `trend` | `trend.csv` |
| `countries` | `countries_scp_mcp.csv` |
| `thematic_map` | `thematic_map.csv` |
| `te` | `te_nodes.csv`, `te_edges.csv`, `te_freq.csv` |
| `mca` | `mca_terms.csv`, `mca_eig.csv` |
| `cocit`, `collab`, `coupling` | `*_nodes.csv`, `*_edges.csv` |
| `hist` | `hist_nodes.csv`, `hist_edges.csv` |

The paper (`paper/science-mapping/main.tex`, IEEE conference template) includes the
compiled PDFs. Build it with `cd paper/science-mapping && pdflatex main && bibtex main &&
pdflatex main && pdflatex main`, or upload the folder together with `mapping/figures/*.pdf`
to Overleaf.
