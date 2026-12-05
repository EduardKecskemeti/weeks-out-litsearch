"""Step 1: turn a fresh Scopus CSV export into the cleaned input of the R pipeline.

Input : a Scopus CSV export ("all information", including cited references) that
        contains the 182 records listed in mapping/reference/eids_final_182.txt
        (the export may contain more records; only those 182 are kept).
Output: licensed/analysis/scopus_final_182_cleaned.csv (git-ignored, licensed).

The OpenRefine clean-up of 10-11 Nov 2026 is replayed record by record from
mapping/reference/cleaning_by_record.tsv: for each record, the author keywords,
index keywords, affiliations and source title that OpenRefine removed (stored as hashes) are dropped
and the values it produced are added. All fields are whitespace-trimmed (as
OpenRefine did) and the EID column is moved first.

Usage: python mapping/python/prepare_input.py path/to/scopus_export.csv [more.csv ...]
"""
import csv, hashlib, os, sys, collections

csv.field_size_limit(10**9)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EDITS = os.path.join(ROOT, 'mapping', 'reference', 'cleaning_by_record.tsv')
EIDS = os.path.join(ROOT, 'mapping', 'reference', 'eids_final_182.txt')
OUT = os.path.join(ROOT, 'licensed', 'analysis', 'scopus_final_182_cleaned.csv')

COLS = ['Author Keywords', 'Index Keywords', 'Affiliations', 'Source title']


def load_edits():
    ed = collections.defaultdict(lambda: {'remove': set(), 'add': []})
    for r in csv.DictReader(open(EDITS, encoding='utf-8'), delimiter='\t'):
        d = ed[(r['eid'], r['column'])]
        if r['op'] == 'remove':
            d['remove'].add(r['value'])
        else:
            d['add'].append(r['value'])
    return ed


def clean_record(r, ed):
    r = {k: (v.strip() if isinstance(v, str) else v) for k, v in r.items()}
    for col in COLS:
        if col == 'Source title':
            vals = [r[col]] if r[col] else []
        else:
            vals = [x.strip() for x in r[col].split(';') if x.strip()]
        d = ed.get((r['EID'], col))
        if d:
            vals = [v for v in vals if hashlib.sha256(v.encode('utf-8')).hexdigest()[:16] not in d['remove']] + d['add']
        seen, out = set(), []
        for v in vals:
            if v not in seen:
                seen.add(v); out.append(v)
        r[col] = '; '.join(out)
    return r


def main(paths):
    keep = [l.strip() for l in open(EIDS) if l.strip()]
    recs, header = {}, None
    for p in paths:
        rd = csv.DictReader(open(p, encoding='utf-8-sig'))
        header = header or rd.fieldnames
        for r in rd:
            if r['EID'] in keep and r['EID'] not in recs:
                recs[r['EID']] = r
    missing = [e for e in keep if e not in recs]
    if missing:
        sys.exit(f'{len(missing)} of the 182 records are missing from the export, e.g. {missing[:3]}')
    ed = load_edits()
    cols = ['EID'] + [c for c in header if c != 'EID']
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols, quoting=csv.QUOTE_ALL, extrasaction='ignore')
        w.writeheader()
        for e in keep:
            w.writerow(clean_record(recs[e], ed))
    print(f'wrote {OUT}: {len(keep)} records')


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
