# Step 1 — Get the data

The analysis runs on **182 Scopus records** (the final set of the screening, see
[step 8](08_prisma.md)). Scopus exports are licensed by Elsevier, so the records
themselves are **not** in this repository. What is here:

| File | Content |
|---|---|
| `mapping/reference/eids_final_182.txt` | the 182 Scopus EIDs (public identifiers) |
| `search/queries.json` | the exact Scopus query strings, dates and hit counts |
| `results/screening_scopus.tsv` | all 819 retrieved EIDs with the screening decision of each |
| `mapping/reference/reference_values.tsv` | values the input file must reproduce (step 2) |
| `mapping/reference/cleaning_by_record.tsv` | the OpenRefine clean-up, as edits per record |

## 1a. Export the 182 records from Scopus

You need Scopus access (an institutional subscription).

1. In Scopus *Advanced document search*, paste one query listing the EIDs:
   ```
   EID(2-s2.0-105002007048 OR 2-s2.0-105003227404 OR ...)
   ```
   The full query can be generated with
   ```bash
   python3 -c "print('EID(' + ' OR '.join(open('mapping/reference/eids_final_182.txt').read().split()) + ')')"
   ```
   Scopus should report **182 documents**.
2. Select all, *Export* → *CSV*, tick **all information** (citation, bibliographical,
   abstract and keywords, funding details, **include references**). Save it, e.g. as
   `licensed/scopus_export.csv`. The `licensed/` folder is git-ignored.

The records can also be reproduced from the original five topic queries (blocks b1v4,
b2, b3v5, b4, b5 in `search/queries.json`), followed by the screening decisions in
`results/screening_scopus.tsv`; the EID query above gives the same 182 records directly.

## 1b. Replay the OpenRefine clean-up

The 182 records were cleaned in OpenRefine on 10–11 Nov 2026 (author keywords, index
keywords, affiliations, source titles; see `bibliometric/openrefine/README.md`). The
clean-up is stored as record-level edits (values removed, as hashes of the original
strings, and values added), so it can be replayed on a new export:

```bash
python mapping/python/prepare_input.py licensed/scopus_export.csv
```

This writes `licensed/analysis/scopus_final_182_cleaned.csv`, the input of the R
pipeline. It keeps only the 182 EIDs, trims whitespace, applies the edits and moves the
EID column first. It stops with an error if any of the 182 records is missing.

Tested: replaying the edits on the original raw export gives the cleaned file used for
the paper, with the same set of values in every field (only the order of values inside a
few keyword and affiliation cells differs, which no analysis uses).

## What will differ in a later export

- **Cited by** counts grow after the export of 7 Nov 2026: total citations, citations
  per year and the Lotka/Bradford tables do not depend on them, but the "global
  citations" columns and citation means will.
- Scopus occasionally edits records (new references resolved, author IDs merged). The
  input check of [step 2](03_check_input.md) reports any change in the reference values.
