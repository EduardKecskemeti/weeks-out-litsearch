# Step 6 — Social structure and coupling (Biblioshiny: SYNTHESIS → Social Structure, Coupling)

```bash
Rscript mapping/R/04_social.R
Rscript mapping/R/05_coupling.R
```

| Analysis | Settings | Output | Reference value |
|---|---|---|---|
| Author collaboration | all papers: components of the co-authorship network | `collab_stats.csv` | largest component 257 of 781 authors |
| Author collaboration network | papers with ≤ 15 authors (removes one 51-author paper), 40 nodes, Louvain, seed 3 | `collab_nodes.csv`, `collab_edges.csv` | 7 groups |
| Country collaboration | `metaTagExtraction(Field = "AU_CO")`, country co-authorship | `country_links.csv`, `countries_all_authors.csv`, `country_stats.csv` | USA–China 6 papers; 32 of 49 countries with an international link |
| Bibliographic coupling | documents by cited references, Salton's cosine, 60 nodes, Louvain, isolates removed, seed 1 | `coupling_nodes.csv`, `coupling_edges.csv`, `coupling_stats.csv` | 49 papers, 8 clusters, modularity 0.61 |
