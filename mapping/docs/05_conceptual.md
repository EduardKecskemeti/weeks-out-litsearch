# Step 4 — Conceptual structure (Biblioshiny: SYNTHESIS → Conceptual Structure)

```bash
Rscript mapping/R/02_conceptual.R
```

All three analyses use **author keywords** (`field = "DE"`), the analysis thesaurus
`mapping/thesaurus_DE.txt` (14 rules, first term = label kept) and the stop words
`mapping/stopwords_DE.txt` (*learning*, *technology*). Keywords Plus were not used: in
this Scopus set they are dominated by MeSH check tags (*human*, *male*, *female*, *adult*).

| Analysis | Settings (as in Biblioshiny's options panel) | Output | Reference value |
|---|---|---|---|
| Thematic map | 250 words, min. frequency 3, no stemming, walktrap clustering, seed 1 | `thematic_map.csv`, `thematic_map_words.csv`, `thematic_map_stats.csv` | 12 themes, modularity 0.65 |
| Thematic evolution | cuts after 2020 and 2022, min. frequency 2, walktrap, seed 1 | `te_nodes.csv`, `te_edges.csv`, `te_freq.csv` | periods of 58 / 40 / 84 papers |
| Factorial analysis | multiple correspondence analysis, terms in ≥ 4 papers, k chosen automatically (≤ 8), seed 1 | `mca_terms.csv`, `mca_eig.csv` | 30 terms in 3 clusters (9/12/9); Dim 1 42.0 %, Dim 2 28.6 % |

To see the effect of the thesaurus, run the thematic map in Biblioshiny with *Author's
Keywords* and no synonym file: the bodybuilding theme splits into a *nutrition, dieting,
bodybuilders* cluster and a *bodybuilding, resistance training* cluster.
