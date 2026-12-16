# Graphical abstract and highlights (assignment 5a)

| File | Content |
|---|---|
| `graphical_abstract.tex` | TikZ source (standalone; all icons drawn in TikZ, no third-party images) |
| `graphical_abstract.pdf` | vector version, 26 × 11 cm |
| `graphical_abstract.png` | 3071 × 1300 px (300 dpi), above Elsevier's minimum of 1328 × 531 px |
| `highlights.txt`, `highlights.tex` | five highlights, 74–81 characters each (Elsevier: at most 85) |

Every number in the abstract is one of the values checked by `mapping/R/07_paper_numbers.R`:
819 records, 182 papers, 0 citations between the 4 lineages (43 links), 140 occurrences of
the body-composition theme (largest of 12), 29/29 most co-cited references from sport science.

Build: `pdflatex graphical_abstract.tex` (any TeX Live with TikZ and helvet), then
`pdftoppm -r 300 -png -singlefile graphical_abstract.pdf graphical_abstract`.
