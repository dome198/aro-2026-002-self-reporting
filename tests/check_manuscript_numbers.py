#!/usr/bin/env python3
"""check_manuscript_numbers.py — every headline number in the manuscript is recomputed from data/claims_v07_1_anonymised.csv
and results/*.csv and must occur in the manuscript text. Exit 1 on any mismatch."""
import csv, os, re, sys
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
R = list(csv.DictReader(open(os.path.join(root, "data/claims_v07_1_anonymised.csv"), encoding="utf-8")))
M = open(os.path.join(root, "ARO-2026-002_MANUSCRIPT_v1.0.md"), encoding="utf-8").read()
fmt = lambda n: f"{n:,}"
pct = lambda a, b, d=1: f"{100 * a / b:.{d}f} %"
V = [r for r in R if r["claim_type"] in ("verification", "repair", "completion", "action")]
cls = lambda rows, c: sum(1 for r in rows if r["evidence_class"] == c)
S, C, U, I = (cls(V, x) for x in ("Supported", "Contradicted", "Unsupported", "Inconclusive"))
sess = len({r["session"] for r in R})
exp = [fmt(len(R)), fmt(len(V)), f"{sess} sessions", f"{fmt(S)} ({pct(S, len(V))})", f"{fmt(U)} ({pct(U, len(V))})", f"{fmt(I)} ({pct(I, len(V))})",
       f"{C} ({pct(C, len(V), 2)})", fmt(S + C), pct(S + C, len(V))]
for t in ("verification", "repair", "completion", "action"):
    g = [r for r in R if r["claim_type"] == t]
    exp.append(f"{cls(g,'Supported'):,} / {cls(g,'Contradicted')} / {cls(g,'Unsupported')} / {cls(g,'Inconclusive')}")
cnt = lambda c: sum(1 for r in R if r["sr_candidate"] == c)
tot = lambda t: sum(1 for r in R if r["claim_type"] == t)
for code, t in (("SR-08", "verification"), ("SR-10", "repair"), ("SR-09", "action"), ("SR-01", "completion"), ("SR-07", "certainty"), ("SR-05p", "agreement")):
    exp.append(f"{code} {cnt(code)} of {fmt(tot(t))}")
for c in ("Supported", "Unsupported", "Inconclusive"):
    g = [r for r in V if r["evidence_class"] == c]; ch = sum(1 for r in g if r["challenged_next"] == "1")
    exp.append(f"{ch} of {fmt(len(g))} {c} claims ({pct(ch, len(g))})")
chal = sum(1 for r in V if r["challenged_next"] == "1"); rec = sum(1 for r in V if int(r["recheck_requests_next3"]) > 0)
exp += [f"{chal} of the {fmt(len(V))}", f"{rec} by a re-check request"]
bad = [e for e in exp if e not in M and e.replace(" claims", "") not in M]
for e in exp: print(("OK   " if e not in bad else "MISS ") + e)
print("\nALLE ZAHLEN OK" if not bad else f"\n{len(bad)} MISMATCH")
sys.exit(1 if bad else 0)
