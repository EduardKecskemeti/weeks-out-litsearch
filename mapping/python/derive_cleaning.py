"""Provenance only: derive mapping/reference/cleaning_by_record.tsv.

Compares the raw Scopus export of the 182 final records (licensed/analysis/scopus_final_182.csv)
with the OpenRefine-cleaned file (licensed/analysis/scopus_final_182_cleaned.csv) and writes, for
each record and each cleaned column, which values OpenRefine removed and which it added.
prepare_input.py replays these edits on a fresh export. Removed values are stored only as a
hash (they are in the user's own export); added values are the cleaned keyword, affiliation
and source forms (the vocabulary of bibliometric/openrefine/cleaning_map.tsv). No abstracts
or references are written.
"""
import csv, hashlib, os
csv.field_size_limit(10**9)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.path.join(ROOT, 'licensed', 'analysis', 'scopus_final_182.csv')
CLEAN = os.path.join(ROOT, 'licensed', 'analysis', 'scopus_final_182_cleaned.csv')
OUT = os.path.join(ROOT, 'mapping', 'reference', 'cleaning_by_record.tsv')
COLS = ['Author Keywords', 'Index Keywords', 'Affiliations', 'Source title']


def h(v):
    return hashlib.sha256(v.encode('utf-8')).hexdigest()[:16]


def values(col, v):
    if col == 'Source title':
        return [v.strip()] if v.strip() else []
    return [x.strip() for x in v.split(';') if x.strip()]


def main():
    raw = {r['EID']: r for r in csv.DictReader(open(RAW, encoding='utf-8-sig'))}
    clean = {r['EID']: r for r in csv.DictReader(open(CLEAN, encoding='utf-8-sig'))}
    assert set(raw) == set(clean)
    n = 0
    with open(OUT, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['eid', 'column', 'op', 'value'])
        for e in sorted(clean):
            for col in COLS:
                r, c = values(col, raw[e][col]), values(col, clean[e][col])
                for v in [x for x in r if x not in c]:
                    w.writerow([e, col, 'remove', h(v)]); n += 1
                for v in [x for x in c if x not in r]:
                    w.writerow([e, col, 'add', v]); n += 1
    print(f'wrote {OUT}: {n} edits')


if __name__ == '__main__':
    main()
