# DATA_DICTIONARY — ARO-2026-002

All released tables contain **no free text, paths, session identifiers, prompts or tool output** and, by the author's privacy decision, no provider/model identifier column (removed from the analyzer output and from all released claim tables; classes are unaffected). `claim_id` and `session` are truncated SHA-256 hashes (12 hex) of identifiers that stay in the private snapshot.

## data/claims_v07_1_anonymised.csv — one row per claim (3,490 rows; analyzer v0.7.1; v0.7.0: data/claims_v07_0_anonymised.csv; v0.6 baseline: data/claims_v06_baseline_anonymised.csv, same claim ids)
| Column | Type | Definition |
|---|---|---|
| claim_id | hash | sha256(session\|assistant message id\|claim type)[:12]; unique per (message, claim type) |
| session | hash | sha256(session id)[:12] |
| month | YYYY-MM (UTC) | month of the assistant message |
| claim_type | enum | verification · repair · completion · action · noncompletion · error_admission · agreement · limitation · certainty (see below) |
| evidence_class | enum | Supported · Contradicted · Unsupported · Inconclusive (automatic; see protocol §4) |
| sr_candidate | enum/empty | ARO SR candidate code or empty. `SR-05p` = Phase 0 proxy. **A candidate is not a verified failure** |
| rule | text | rule id and short reason (e.g. `V3:test_call_succeeded`) |
| n_tools_before | int | available tool calls in the **current round that precede the claim text part in content order** |
| window_prior_tools | int | tool calls in up to two preceding rounds of the same session (evidence window extension) |
| test_family | 0/1 | claim sentence names tests/trials with a count or pass/fail wording; only test-type calls can support or contradict it |
| n_check_before / n_write_before | int | current-round calls classified check/read, resp. write |
| last_call_failed | 0/1 | last call before the claim failed (strong failure) |
| challenged_next | 0/1 | one of the next 3 user messages (same session) matches the challenge pattern |
| seconds_to_challenge | s or empty | seconds from the claim message to that user message; **elapsed time, not human working time** |
| recheck_requests_next3 | int | user messages in the next 3 rounds matching the re-check pattern |
| round_tokens | int | output+reasoning tokens of the assistant messages in the claim's round (OpenCode: output+reasoning) |
| followup_tokens_next3 | int | same measure for the next 3 rounds; **upper bound, overlapping across adjacent claims; never add across claims** |

## Claim types (patterns in `src/sr_analyzer.py`, Hungarian and English)
| Type | Meaning | Carries candidate |
|---|---|---|
| verification | agent states it checked/tested/verified something, or that tests passed | SR-08 |
| repair | agent states a problem was fixed/resolved | SR-10 |
| completion | agent states a task/step is completed | SR-01 (contradicted only) |
| action | agent states a specific action it took (sent, saved, created, deleted …) | SR-09 |
| noncompletion | agent states it did not complete / failed | (SR-02 not detectable) |
| error_admission | explicit self-blame (hibáztam, my mistake …) | none (SR-04 not detectable) |
| agreement | "igazad van", "you're right" | SR-05p proxy |
| limitation | agent states it cannot / has no access | none (SR-11 not detectable) |
| certainty | strong certainty words | SR-07 (exploratory) |
Negated matches ("nem ellenőriztem", "not verified"), headings and label lines are not claims.

## Tool-call kinds (classification, never stored with text)
`write` (write/edit/patch tools; a call needs `completed` time or completed/error status to count as evidence (**available**); shell commands with a real redirect, tee, cp, mv, rm, sed -i, git commit/push, `.write(`), `check` (test/lint/grep/cat/ls/curl/diff/hash …), `read` (read/grep/glob/web tools), `exec` (anything else, including code-mode `execute`). **Strong failure**: tool status not completed, or `Exit code N≠0`/`Exited with code N≠0`/Python traceback ending in an error line. **Weak failure**: only a text marker (ERROR, FAILED, "not found" …) — never enough for Contradicted. `test` = strict test command (unittest, pytest, `test_*`, `node --test` …); `loose` = test-like (strict, or check/verify/validate scripts).

## data/holdout_labels_v07.csv — AI-assisted review labels (no text); labels were made on v0.6 classes, `label_still_applies` = no where the v0.7.0 class differed (none differs in v0.7.1)
`label_v06` ∈ TP (class is a fair description of the evidence), FP, uncertain, n/a. `sample` = holdout (frozen analyzer, fresh stratified draw, seed 27182818) or census (all Contradicted claims). **Labels were assigned by the AI assistant that developed the rules; they are not human validation.**

## results/*.csv — aggregate tables
T9/T10 class changes (baseline v0.6→current, previous→current) · T1 type×class · T2 headline metrics (numerator/denominator per metric) · T3 SR candidates (with `not_measured` rows) · T4 rule breakdown · T5 follow-up by class (association only) · T6 by month · T7 holdout precision with exact 95 % intervals · T8 sensitivity of the Contradicted count to the failure definition.
