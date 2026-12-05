# Step 7 — PRISMA 2020 flow of the record selection

```bash
Rscript mapping/R/06_prisma.R
```

Draws the PRISMA 2020 flow diagram (Page et al., *BMJ* 2021;372:n71) from
`mapping/reference/prisma_counts.tsv` with DiagrammeR, and checks that the counts add up.
Outputs: `results/mapping/prisma_flow.svg`, `.png`, `.dot`.

| Stage | Records |
|---|---|
| Identified in Scopus (5 TITLE-ABS queries, 7 and 9 Nov 2026) | 819 (b1v4 460, b2 176, b3v5 115, b4 10, b5 58) |
| Duplicates between blocks | 0 |
| Screened, stage 1 (title and abstract, rules E1–E11) | 819; 498 excluded |
| Assessed for core relevance, stage 2 (two reviewers in ASReview, κ = 0.27) | 321; 139 excluded (E12) |
| **Included in the bibliometric analysis** | **182** |

The decision for each of the 819 EIDs is in `results/screening_scopus.tsv` (columns
`stage1` and `decision`); the exclusion codes are defined in
`bibliometric/screening_decisions.py`. The PRISMA2020 R package was not used because two of
its dependencies are not on conda-forge; the diagram follows its layout.
