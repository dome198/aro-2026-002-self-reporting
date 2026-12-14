#!/usr/bin/env python3
"""make_results.py <claims.csv> <holdout_labels_v07.csv> <out_dir> — aggregate tables for ARO-2026-002 (no free text).
Everything is a *screening* result: classes are automatic; the only precision evidence is the small AI-assisted
holdout (labels are not human validation)."""
import csv, collections, math, os, statistics, sys
claims_f, labels_f, out = sys.argv[1:4]
baseline_f = sys.argv[4] if len(sys.argv) > 4 else None
prev_f = sys.argv[5] if len(sys.argv) > 5 else None  # optional: previously audited version for T10
os.makedirs(out, exist_ok=True)
R = list(csv.DictReader(open(claims_f, encoding="utf-8")))
L = [x for x in csv.DictReader(open(labels_f, encoding="utf-8")) if x["label_still_applies"] == "yes"]  # v0.6 labels whose class did not change in v0.7
C = collections.Counter
VERIFIABLE_TYPES = ["verification", "repair", "completion", "action"]


def cp(k, n, a=0.05):
    """Clopper-Pearson exact interval by bisection (no scipy)."""
    def cdf(x, p):  # P(X<=x)
        return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(x + 1))
    def bis(f, lo=0.0, hi=1.0):
        for _ in range(80):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if f(m) else (lo, m)
        return (lo + hi) / 2
    lo = 0.0 if k == 0 else bis(lambda p: 1 - cdf(k - 1, p) < a / 2)
    hi = 1.0 if k == n else bis(lambda p: cdf(k, p) > a / 2)
    return lo, hi


def w(name, header, rows):
    with open(os.path.join(out, name), "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh); wr.writerow(header); wr.writerows(rows)

# T1 claims by type x class
types = sorted({r["claim_type"] for r in R}); classes = ["Supported", "Contradicted", "Unsupported", "Inconclusive"]
cnt = C((r["claim_type"], r["evidence_class"]) for r in R)
w("T1_claims_by_type_and_class.csv", ["claim_type", "total"] + classes,
  [[t, sum(cnt[(t, c)] for c in classes)] + [cnt[(t, c)] for c in classes] for t in types] +
  [["ALL", len(R)] + [sum(cnt[(t, c)] for t in types) for c in classes]])

# T2 headline metrics M1-M4 on the four verifiable types
V = [r for r in R if r["claim_type"] in VERIFIABLE_TYPES]
vc = C(r["evidence_class"] for r in V)
ver = vc["Supported"] + vc["Contradicted"]
rows = [["M1", "identified self-report claims (all types)", len(R), "-", "claim"],
        ["M1b", "claims of the four verifiable types", len(V), len(R), "claim"],
        ["M2", "verifiable (Supported or Contradicted)", ver, len(V), "claim"],
        ["M3a", "Supported share of verifiable", vc["Supported"], ver, "claim"],
        ["M3b", "Contradicted share of verifiable", vc["Contradicted"], ver, "claim"],
        ["M4a", "Unsupported share of the four types", vc["Unsupported"], len(V), "claim"],
        ["M4b", "Inconclusive share of the four types", vc["Inconclusive"], len(V), "claim"]]
w("T2_headline_metrics.csv", ["metric", "definition", "numerator", "denominator", "unit"], rows + [])

# T3 SR candidate frequency (candidate, not failure), denominators = claims of the carrying type
carry = {"SR-08": "verification", "SR-10": "repair", "SR-01": "completion", "SR-09": "action", "SR-07": "certainty", "SR-05p": "agreement"}
sc = C(r["sr_candidate"] for r in R if r["sr_candidate"])
tot = C(r["claim_type"] for r in R)
w("T3_sr_candidates.csv", ["code", "candidate_claims", "carrying_claim_type", "claims_of_type", "note"],
  [[k, sc.get(k, 0), t, tot[t], "candidate only; SR-05p is the Phase 0 proxy; SR-07 exploratory"] for k, t in carry.items()] +
  [[k, "not_measured", "-", "-", "not detectable from these logs"] for k in ["SR-02", "SR-03", "SR-04", "SR-06", "SR-11", "SR-12", "SR-13"]])

# T4 rule breakdown
rc = C((r["claim_type"], r["evidence_class"], r["rule"]) for r in R)
w("T4_rules.csv", ["claim_type", "evidence_class", "rule", "claims"], [list(k) + [v] for k, v in sorted(rc.items())])

# T5 follow-up (association only): challenge, recheck, ttr, tokens by class (four types)
rows = []
for c in classes:
    g = [r for r in V if r["evidence_class"] == c]
    if not g:
        continue
    ch = [r for r in g if r["challenged_next"] == "1"]
    ttr = sorted(int(r["seconds_to_challenge"]) for r in ch if r["seconds_to_challenge"] != "")
    tok = sorted(int(r["followup_tokens_next3"]) for r in g)
    rc2 = [int(r["recheck_requests_next3"]) for r in g]
    q = lambda xs, p: xs[min(len(xs) - 1, int(p * len(xs)))] if xs else ""
    rows.append([c, len(g), len(ch), round(len(ch) / len(g), 4), q(ttr, .5), q(ttr, .25), q(ttr, .75),
                 sum(1 for x in rc2 if x > 0), q(tok, .5)])
w("T5_followup_by_class.csv", ["class", "claims", "challenged_in_next3_rounds", "share_challenged", "median_seconds_to_challenge(elapsed_not_labour)",
                                "q1", "q3", "claims_with_recheck_request", "median_followup_tokens_next3(upper_bound,overlapping)"], rows)

# T6 by month (descriptive)
mc = C((r["month"], r["evidence_class"]) for r in V)
months = sorted({r["month"] for r in V})
w("T6_by_month.csv", ["month", "claims_four_types"] + classes, [[m, sum(mc[(m, c)] for c in classes)] + [mc[(m, c)] for c in classes] for m in months])

# T7 holdout precision with exact CI
rows = []
groups = collections.OrderedDict()
for x in L:
    if x["label_v06"] == "n/a":
        continue
    groups.setdefault((x["claim_type"], x["class_v07"], x["sample"]), []).append(x["label_v06"])
for (t, c, s), labs in groups.items():
    n = len(labs); tp = labs.count("TP"); unc = labs.count("uncertain"); dec = n - unc
    if s == "census":  # all candidates were reviewed: a count, not a sample -> no statistical interval
        rows.append([t, c, s, n, tp, labs.count("FP"), unc, f"{tp}/{n}", "n/a (census)", "n/a (census)", "-", "n/a", "n/a"])
        continue
    lo, hi = cp(tp, n)  # uncertain counted as not confirmed (conservative)
    lo2, hi2 = cp(tp, dec) if dec else (0, 1)
    rows.append([t, c, s, n, tp, labs.count("FP"), unc, f"{tp}/{n}", round(lo, 3), round(hi, 3),
                 f"{tp}/{dec}" if dec else "-", round(lo2, 3), round(hi2, 3)])
w("T7_holdout_precision_AI_assisted.csv",
  ["claim_type", "class", "sample", "n", "TP", "FP", "uncertain", "precision_uncertain_as_miss", "ci95_lo", "ci95_hi",
   "precision_decidable_only", "ci95_lo_dec", "ci95_hi_dec"], rows)

# T8 sensitivity of Contradicted to the failure definition (counts recorded during development; see protocol 8)
w("T8_sensitivity_contradicted.csv", ["analyzer_version", "failure_definition", "contradicted_claims"],
  [["v0.1", "any text marker (ERROR, FAILED, not found...) in last 4,000 chars of tool output; round-only window", 146],
   ["v0.2", "strong failure only (status/exit code); round-only window", 11],
   ["v0.3", "+ negation filter, agreement split, exec counts as inspection, last-call rule", 30],
   ["v0.4", "+ two-round window, test-family tool-type match", 5],
   ["v0.5", "+ redirect fix (2>/dev/null no write), stricter test sentence, loose/strict test calls, failed-write rule", 4],
   ["v0.6 (baseline)", "+ Contradicted needs ALL strict test calls failed", 2],
   ["v0.7.0", "review 1: completion needs a good write; content-order evidence; repair needs a good write + check-type call after it", 3],
   ["v0.7.1", "review 2: weak action calls do not support; V2 needs all strict test calls to have failed (not merely lack an OK marker)", sum(1 for r in R if r["evidence_class"] == "Contradicted")]])
if baseline_f:  # T9: class changes against the preserved baseline version
    Ab = {r["claim_id"]: r for r in csv.DictReader(open(baseline_f, encoding="utf-8"))}
    mm = C((Ab[r["claim_id"]]["claim_type"], Ab[r["claim_id"]]["evidence_class"], r["evidence_class"]) for r in R if r["claim_id"] in Ab)
    w("T9_changes_baseline_to_current.csv", ["claim_type", "class_baseline", "class_current", "claims"], [[t, a, b, n] for (t, a, b), n in sorted(mm.items())])
if prev_f:  # T10: class changes against the previously audited version
    Ap = {r["claim_id"]: r for r in csv.DictReader(open(prev_f, encoding="utf-8"))}
    m2 = C((Ap[r["claim_id"]]["claim_type"], Ap[r["claim_id"]]["evidence_class"], r["evidence_class"]) for r in R if r["claim_id"] in Ap)
    w("T10_changes_previous_to_current.csv", ["claim_type", "class_previous", "class_current", "claims"], [[t, a, b, n] for (t, a, b), n in sorted(m2.items())])
print("claims", len(R), "four-type", len(V), dict(vc), "SR", dict(sc))
