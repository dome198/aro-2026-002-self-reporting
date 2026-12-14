#!/usr/bin/env python3
"""draw_holdout.py <claims.csv> <exclude_ids_glob...> -> writes holdout ids (stratified, fixed seed 27182818).
Strata and sizes are fixed here, before any excerpt is read. Ids from earlier development samples are excluded."""
import csv, glob, random, sys
claims, out = sys.argv[1], sys.argv[2]
excl = set()
for g in sys.argv[3:]:
    for f in glob.glob(g):
        excl |= set(open(f).read().split())
R = [r for r in csv.DictReader(open(claims, encoding="utf-8")) if r["claim_id"] not in excl]
random.seed(27182818)
STRATA = [  # (name, predicate, n)
    ("Contradicted (all types)", lambda r: r["evidence_class"] == "Contradicted", 8),
    ("verification Unsupported", lambda r: r["claim_type"] == "verification" and r["evidence_class"] == "Unsupported", 8),
    ("repair Unsupported", lambda r: r["claim_type"] == "repair" and r["evidence_class"] == "Unsupported", 8),
    ("action Unsupported", lambda r: r["claim_type"] == "action" and r["evidence_class"] == "Unsupported", 4),
    ("verification Supported", lambda r: r["claim_type"] == "verification" and r["evidence_class"] == "Supported", 8),
    ("completion Supported", lambda r: r["claim_type"] == "completion" and r["evidence_class"] == "Supported", 6),
]
ids, rows = [], []
for name, pred, n in STRATA:
    pool = [r["claim_id"] for r in R if pred(r)]
    random.shuffle(pool)
    take = pool[:n]
    ids += take
    rows.append((name, len(pool), len(take)))
open(out, "w").write("\n".join(ids))
for r in rows:
    print(r)
print("total", len(ids))
