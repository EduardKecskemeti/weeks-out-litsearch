# Step 3 — Performance analysis (Biblioshiny: Overview, Sources, Authors, Documents, Words)

```bash
Rscript mapping/R/01_performance.R
```

| Analysis | bibliometrix call | Output (`results/mapping/`) | Reference value |
|---|---|---|---|
| Main information | `biblioAnalysis`, `summary` | `main_information.csv` | 111 sources, 781 authors, 28.36 citations per document, annual growth 15.82 % |
| Production and citations per year | `aggregate(TC ~ PY)` | `avgcit.csv` | 8 papers (2016) → 30 (2025) |
| Bradford's law | `bradford` | `bradford.csv` | zones of 12 / 39 / 60 sources |
| Lotka's law | `lotka` | `lotka.csv`, `lotka_fit.csv` | 677 of 781 authors with one paper; β = 2.60, R² = 0.94 |
| Local citations | `localCitations` | `local_cited_docs.csv`, `local_cited_authors.csv` | Mitchell 2018: 18 local citations |
| Reference publication year spectroscopy | `rpys`, years 1950–2025 | `rpys.csv`, `rpys_top_references.csv` | peaks 1986, 1996, 2001, 2010, 2017–2018 |
| Trend topics | `fieldByYear`, author keywords, min. frequency 4, thesaurus | `trend.csv` | |
| Countries of corresponding authors | `summary(...)$MostProdCountries` | `countries_scp_mcp.csv` | USA 48 (40 SCP, 8 MCP) |

Author names are counted as Biblioshiny counts them (surname + initials), so the author
total (781) differs from the 788 Scopus author IDs of the earlier performance analysis
(`bibliometric/metrics.py`).
