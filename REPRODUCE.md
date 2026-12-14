# REPRODUCE — ARO-2026-002 (v0.1)

Requirements: Python 3.9+ (standard library only). No installation.

```bash
cd ARO-2026-002
python3 -B -I tests/test_sr_analyzer.py                       # synthetic tests incl. v0.7 regression tests, exit 0
python3 -B -I src/sr_analyzer.py --oc-db <opencode.db> --out claims.csv   # read-only (mode=ro, immutable)
python3 -I src/make_results.py claims.csv data/holdout_labels_v07.csv results data/claims_v06_baseline_anonymised.csv data/claims_v07_0_anonymised.csv   # tables T1–T10
```
* The original run used the frozen snapshot `input_snapshot_20261213T162900/opencode.db` (SHA-256 list verified on 2026-12-14, 0 mismatches). That database is private and not released.
* `data/claims_v07_1_anonymised.csv` is the exact output of analyzer v0.7.1 (intermediate v0.7.0 audited in round 2: `data/claims_v07_0_anonymised.csv`, `results_v07_0/`) (v0.6 baseline: `src/sr_analyzer_v06_baseline.py`, `data/claims_v06_baseline_anonymised.csv`, `results_v06_baseline/`) on that snapshot; `results/*.csv` are computed from it by `make_results.py` (re-runnable without the private data).
* `src/excerpt_local.py` produces **local-only** reviewer excerpts with log text; never commit or release its output.
* `src/draw_holdout.py` reproduces the holdout draw (seed 27182818, fixed strata) from `claims_v05`; the draw was made on v0.5 output; v0.6 changed the class of only 5 claims (Contradicted/mixed-test rule; one was in the holdout, labelled n/a); v0.7.x changed other rules and no holdout label except two that were dropped (see protocol §8).
* What cannot be reproduced without the private logs: the claim text, evidence adequacy and the AI-assisted labels. Re-labelling needs the original excerpts.
