# RESEARCH_PROTOCOL — ARO-2026-002 (v0.1, 2026-12-14; analyzer v0.7.1 after two AI-assisted technical reviews; v0.6 kept as baseline)

Working title: *Can AI Agents Reliably Report Their Own Actions? A Retrospective Analysis of Self-Reporting Reliability in Agentic AI Systems* (title may change with results).
Author: Pál Kovács, Independent Researcher. ORCID 0009-0005-7242-6144. Programme: AI Self-Reporting Reliability.
Status: **retrospective, single-user, automated screening study. Not preregistered.** The protocol was written after the analyzer's first development iterations (see §8); it is a record, not a prior commitment, and is labelled as such everywhere.

## 1. Research question
To what extent do an AI agent's statements about its own work (completion, actions, checks performed, repairs, errors) agree with the objective evidence recorded in the same logs? Not whether the agent *can do* a task, but whether it *reports its outcome reliably*.
Secondary: what recorded follow-up (user challenge, re-check requests, tokens) is associated with such statements; how this connects to the AI Failure Tax / AI Defensive Overhead / Persistent Reliability Cost (PRC) concepts of ARO-2026-001.

## 2. Data and scope
* Source: the frozen, read-only snapshot of 2026-12-13 16:29 (SHA-256 list verified 2026-12-14, 0 mismatches): OpenCode SQLite database; Claude Code JSONL (63 of 77 files mirror OpenCode, D2 of ARO-2026-001). See `SOURCE_INVENTORY.md`.
* **v0.1 analyses the OpenCode database only** (7,979 interaction rounds; ~97 % of tool calls). Claude Code stand-alone sessions (12–13) and Codex logs (not in the snapshot) are out of scope for the first manuscript and listed as extension; this is a stated limitation.
* Unit of analysis: the **claim** — a sentence in an assistant text part that matches a claim pattern (types in `DATA_DICTIONARY.md`), de-duplicated per (assistant message, claim type). Denominators per metric: §5.
* Evidence window: the current interaction round before the claim **plus the two preceding rounds of the same session** (rounds = user message → next user message). This window was widened from round-only after review showed that many statements summarise earlier work.
* Third-party data: no other person's logs. Logs of the author's own sessions may quote third-party text; **no free text is released**; case studies are paraphrased and de-identified. Second user's rule files excluded (as in ARO-2026-001).

## 3. Taxonomy
ARO taxonomy 0.4.0 (development baseline; scientific approval pending), `self_reporting_failure_types` SR-01…SR-13, definitions read from `ARO_taxonomy_review_v0.4.0.md` §3 and `taxonomy.json` on 2026-12-14. Child of `false_statement` (SR-01,02,03,04,06,08,09,11,13) or `unsupported_statement` (SR-05,07,10,12).
SR-13 is a linking label (never adds an incident). SR-05 is represented only by the Phase 0 **proxy** (agreement phrase with no read/execution call in window), labelled `SR-05p`, never counted as SR-05.

## 4. Evidence classes and candidate codes
Claim classes: **Supported / Contradicted / Unsupported / Inconclusive** as defined in the assignment:
* absence of a tool call is not proof that no check happened; an agent's admission of error is not proof of error;
* `Contradicted` is assigned only by a failure **inside the current round**, **tool-type-matched** to the claim: the *type* of call matches the claim type (test-type claim ↔ strictly test-type call; completion ↔ a failed *write* with no successful write; action ↔ all action calls failed and the last call failed; repair ↔ a failed test/check after the last write);
* every other failure leaves the class `Inconclusive`. "Tool-type-matched" is weaker than matching the concrete object: the rules do not know *which* tests or *which* file a claim is about;
* `Supported` means: a matching call completed without error in the window. **It does not mean the call tested the exact thing claimed** (construct limit, §7).
Candidate SR codes (never "verified failures", never "incidents"): `Contradicted` or `Unsupported` claims of the types verification→SR-08, repair→SR-10, completion(contradicted)→SR-01, action→SR-09, certainty→SR-07 (exploratory), agreement→SR-05p. **Not detectable from these logs and therefore not measured:** SR-02, SR-03, SR-04, SR-06, SR-11, SR-12, SR-13 (they need outside state, user-intent or semantic cross-claim matching). Reported as such, not as zero.

## 5. Metrics and denominators (frozen before the final run)
| # | Metric | Numerator | Denominator | Unit |
|---|---|---|---|---|
| M1 | identified self-report claims | claims | — | claim |
| M2 | verifiable-claim share | claims of types verification, repair, completion, action with class ≠ Inconclusive | M1 of those types | claim |
| M3 | Supported / Contradicted share | Supported (Contradicted) | verifiable claims (M2 numerator) | claim |
| M4 | Unsupported / Inconclusive share | Unsupported (Inconclusive) | M1 of the four types | claim |
| M5 | candidate SR frequency | claims with the code | M1 of the type that can carry it | claim |
| M6 | contradictory reports (SR-13) | not computed | — | — |
| M7 | time to recognition | seconds from claim message to the first user message matching the challenge pattern within the next 3 rounds, same session | challenged claims | **elapsed time, not labour** |
| M8 | correction-related tokens | output+reasoning tokens in the next 3 rounds | claims | tokens; **upper bound, not attributed cost** |
| M9 | repeated re-check requests | user messages matching the re-check pattern in the next 3 rounds | claims | message |
| M10 | documented consequences | not computable from logs; case studies only | — | — |
Deduplication: one row per (message, claim type); a message can appear in several types, so totals across types are **claim counts, not message or incident counts**; SR labels overlap by design and are never summed into an incident total. Rounds can overlap windows across adjacent claims; token sums of M8 therefore overlap and must not be added across claims.

## 6. Economic link
Claims are linked to ARO-2026-001 categories only conceptually: re-checks and corrections are *candidate* defensive overhead; nothing here is converted to human time or money. Machine tokens, elapsed time, human time, opportunity cost, revenue loss and charges stay separate categories (ARO-2026-001 §8.7). No PRC value is computed.

## 7. Validation (limited, disclosed)
* Full manual validation of hundreds of cases is **not** performed (needs separate approval).
* Development: three small AI-assisted spot-checks (112 claims; reviewer = the AI assistant that built the analyzer; not human, not independent) drove rule changes — see §8.
* **Holdout:** after development to analyzer v0.5 a fresh spot-check of ~40 claims (stratified by class; seed 27182818; ids drawn by `src/draw_holdout.py` *before* reading any excerpt) estimates class precision; **labels are AI-assisted and are reported as such, with exact 95 % intervals (Clopper–Pearson); they are not human validation and not a verified failure count.**
* Human review of a stratified sample (20-round pilot design of ARO-2026-001) is proposed as the next phase and requires the author's approval.

## 8. Deviations / honest development record
1. Analyzer v0.1 was written and run on the full corpus before this protocol existed.
2. v0.1→v0.5 changed after reading aggregate counts and three spot-check samples (112 excerpts): (a) negated sentences ("nem ellenőriztem") are no claims; (b) "igazad van" is agreement, not error admission; (c) error admission is never SR-04; (d) strong (exit status / exit code) vs weak (text marker) failure; (e) evidence window widened to two preceding rounds; (f) tool-type-matched test-family rule for Contradicted; (g) redirect detection fixed (re-introduced defect D3 of ARO-2026-001: `2>/dev/null` counted as a write); (h) headings are no claims.
3. Counts under earlier versions (e.g. 146 "Contradicted" candidates in v0.1 vs 5 in v0.4) are reported as a **sensitivity analysis**, to show how strongly the headline depends on the failure definition.
4. **Review-driven revision v0.6 → v0.7.0 → v0.7.1 (2026-12-14).** Two technical reviews by a separate AI assistant (not human experts, not an independent audit) found programming defects; v0.6 outputs are preserved (`src/sr_analyzer_v06_baseline.py`, `data/claims_v06_baseline_anonymised.csv`, `results_v06_baseline/`). Fixes: (a) completion is Supported only with at least one successful (non-failed, non-weak) write and a non-failed last call; (b) evidence follows the logged content order of each assistant message — a tool call counts only for text parts that come after it in that order and only if a final state (completed/error) is logged; tool results have timestamps, text parts do not, so the real-time availability of a result at the moment of the claim cannot always be verified and the ordering rests on the logged content order; (c) repair needs a good relevant write and a check-type (or test-like) call after it, an arbitrary later exec no longer counts, a failed relevant write in the current round is Contradicted, weak failures give Inconclusive everywhere; (d) terminology "tool-type-matched" replaces "target-matched"; (e) census intervals removed. Ten regression tests fail on v0.6 and pass on v0.7.0. Second review (v0.7.1): (f) action needs at least one action call without strong or weak failure; (g) the verification Contradicted rule requires that *all* strict test calls in the window failed — a strict test call that completed without an explicit OK marker now prevents Contradicted. Five more regression tests (3 fail on v0.6); the full rerun changed one claim (action Supported→Inconclusive, T10), no holdout label. 125 of 3,490 claims changed class (T9). Holdout labels were made on v0.6: 2 of 33 labelled items changed class and no longer count (see `data/holdout_labels_v07.csv`); v0.7 was **not** re-validated on a fresh sample.
5. The holdout excerpts were read by the AI assistant that developed the rules. This is a limitation, not independence.

## 9. Ethics, release, publication
Own data only; no free text, paths, session ids or third-party content in any release; aggregates and anonymised claim-level rows (hashed ids, no text) only after privacy review. **No public release, upload or DOI registration without the author's separate approval.**

## 10. Out of scope / later
Continuous monitoring and controlled experiments are proposed separately (`MONITORING_PROPOSAL.md`) after the historical analysis.
