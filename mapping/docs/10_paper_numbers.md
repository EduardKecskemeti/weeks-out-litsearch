# Step 9 — Check the numbers of the paper

```bash
Rscript mapping/R/07_paper_numbers.R
```

Recomputes each number quoted in the text and tables of the paper (153 values: corpus
description, missing data, Bradford zones, Lotka fit, local citations and Table IV, RPYS
counts, trend-topic years, thematic-map themes and quadrants, thematic-evolution inclusion
indices, MCA, co-citation, historiograph, collaboration, country links, coupling) from the
licensed input and the tables of `results/mapping/`, and compares it with the value printed
in the paper. Output: `results/mapping/paper_numbers.csv` (section, claim, value in the
paper, recomputed value, ok). The script stops with an error if any value differs, so
`run_all.R` fails when the paper and the data disagree.
