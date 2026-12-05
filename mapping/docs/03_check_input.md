# Step 2 — Check the input against the reference values

```bash
Rscript mapping/R/00_check_input.R
```

Loads `licensed/analysis/scopus_final_182_cleaned.csv` with `bibliometrix::convert2df`
(`dbsource = "scopus"`, `format = "csv"`), the same conversion as Biblioshiny's
*Data → Import or Load → Import raw file(s) → Scopus*, and compares it with
`mapping/reference/reference_values.tsv`:

| Value | Expected |
|---|---|
| documents (and the EID set) | 182, equal to `eids_final_182.txt` |
| distinct sources | 111 |
| years | 2016–2025 |
| articles / conference papers / reviews / book chapters | 106 / 62 / 11 / 3 |
| records with cited references | 182 |
| total Scopus citations (export of 7 Nov 2026) | 5,162 |

Any difference except the citation total stops the pipeline. A different citation total
only prints a note: the export is newer, and citation-based numbers will differ.
Output: `results/mapping/input_check.csv`.
