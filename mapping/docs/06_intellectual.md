# Step 5 — Intellectual structure (Biblioshiny: SYNTHESIS → Intellectual Structure)

```bash
Rscript mapping/R/03_intellectual.R
```

| Analysis | Settings | Output | Reference value |
|---|---|---|---|
| Co-citation of references | `biblioNetwork(analysis = "co-citation", network = "references")`, 30 nodes, Louvain, isolates removed, seed 1 | `cocit_nodes.csv`, `cocit_edges.csv`, `cited_references_top.csv` | 29 nodes, 290 links, 2 clusters |
| Co-citation of sources | cited-source names normalised (full stops and spaces removed), association strength, 30 nodes, Louvain | `cocit_sources_clusters.csv`, `cited_sources_top.csv` | 2 clusters: clinical nutrition, sport science |
| Historiograph | `histNetwork`, 25 most locally cited papers, seed 1 for the vertical layout | `hist_nodes.csv`, `hist_edges.csv`, `local_citation_stats.csv` | 395 local citations; 43 links in the historiograph |

The normalisation of cited sources is needed because Scopus writes the same journal both
as `J. STRENGTH COND. RES` and `J STRENGTH COND RES`.
