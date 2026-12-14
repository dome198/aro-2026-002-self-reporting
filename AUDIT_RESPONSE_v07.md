# Review response — analyzer v0.6 → v0.7.0 → v0.7.1 (2026-12-14; reviews by a separate AI assistant, not human experts)

| # | Audit finding | Action | Evidence |
|---|---|---|---|
| 1 | C2 completion could be Supported after a failed write + unrelated ok call | Supported needs ≥1 successful (non-failed, non-weak) write and a non-failed last call | tests `AUD1…` (4); T9 |
| 2 | Text and tool parts collected separately; tools placed before text; availability not checked | Evidence follows original content order per message; a tool counts only for later text parts and only if logged as completed; first text part carrying a type defines the row | tests `AUD2…` (6); iter_rounds/analyse_round |
| 3 | R3 repair: failed/weak relevant write; any later exec counted | Relevant write must be good; check-type/test-like call required after it; failed write in current round = Contradicted (R6); weak → Inconclusive (R5, R7, R8) | tests `AUD3…` (8); T9 |
| 4 | "target-matched" too strong | Renamed "tool-type-matched" everywhere; limitation 13 states it matches call type, not the concrete object | manuscript §3, protocol §4, LIMITATIONS |
| 5 | CI on the two census candidates | Census rows carry no interval ("n/a (census)"); manuscript table says so | T7, §4 |
| 6 | Regression tests; rerun; document changes | 10 regression tests fail on v0.6 and pass on v0.7 (87 tests total); full rerun; 125 of 3,490 claims changed class | T9, `results_v06_baseline/` |
| 7 | Re-check manuscript numbers after the literature review | **Pending** — literature review not finished; numbers were re-checked against v0.7 tables on 2026-12-14 and must be re-checked again after §2 is written | — |

Baseline preserved: `src/sr_analyzer_v06_baseline.py`, `data/claims_v06_baseline_anonymised.csv`, `results_v06_baseline/`. Not re-validated: v0.7 has no fresh holdout (2 of 33 review labels changed class and were dropped). All three v0.7 Contradicted candidates were judged false positives by the AI-assisted review. Nothing published.

## Second review (v0.7.0 → v0.7.1)
| # | Finding | Action | Evidence |
|---|---|---|---|
| 1 | action branch A2 Supported did not exclude `weak` calls | needs ≥1 action call without strong or weak failure; otherwise Inconclusive (A4) | tests `REV1…` |
| 2 | `avail` checks final state/timestamp, not the time relation to the claim; "later calls never support" too categorical | wording changed everywhere: classification rests on logged content order and recorded final state; real-time availability not always verifiable | manuscript §3, protocol §8, LIMITATIONS 15, code docstring |
| 3 | V2 used `any(t["ok"])`, so a completed strict test without an OK marker did not prevent Contradicted | V2 requires `all(t["failed"])` over strict test calls in the window | tests `REV3…` (3 of 5 new tests fail on v0.6) |
Editorial: "external audit" → "AI-assisted technical review by a separate AI assistant"; abstract: SR-10 is "the most frequent directly examined candidate"; holdout chronology unified (drawn from v0.5 output; v0.6 changed 5 claims, one in the holdout, labelled n/a); manuscript refers to T1–T10.
Effect of the fixes: exactly 1 of 3,490 claims changed class (action Supported→Inconclusive; T10); no holdout label changed; Contradicted candidates unchanged (3, all judged false positives). Data: `data/claims_v07_1_anonymised.csv` (v0.7.0 kept as `claims_v07_0_anonymised.csv`, `results_v07_0/`).
