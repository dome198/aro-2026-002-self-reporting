---
title: "Can AI Agents Reliably Report Their Own Actions? A Retrospective Screening Analysis of Self-Reporting Reliability in One User's Agentic AI Logs"
author: "Pál Kovács — Independent Researcher, Hungary"
report_id: "ARO-2026-002"
version: "1.0 (preprint release candidate, 2026-12-14)"
orcid: "0009-0005-7242-6144"
doi: "10.5281/zenodo.25198485"
software_doi: "10.5281/zenodo.25198487"
status: "PREPRINT RELEASE CANDIDATE — not peer reviewed, not preregistered. DOIs 10.5281/zenodo.25198485 (this preprint) and 10.5281/zenodo.25198487 (software and data) are reserved, not registered; final public release awaits the author's explicit approval. All classes are automatic screening results; none is a verified failure."
---

> **Reading guide.** A *claim* is a sentence in which an agent reports its own work. A claim *Supported / Contradicted / Unsupported / Inconclusive* is a statement about the **log evidence in a three-round window**, not about the truth of the claim. "SR-xx candidate" means the pattern matched; it is not a failure or an incident. The only precision evidence is a small holdout labelled by an AI assistant (not human validation). Numbers (T1–T10) refer to `results/*.csv`.

## Abstract

Studies of coding agents document that agents can misreport what they did, but little is known about how often an operator's own logs contain evidence for or against an agent's statements about its work. We present a rule-based screening method (Self-Reporting Analyzer v0.7.1) that extracts self-report claims from agent logs, links each claim to the tool calls logged *before* the claim text in the claim's round and the two preceding rounds, and assigns an evidence class. We apply it retrospectively to one user's OpenCode database (7,979 interaction rounds, October–December 2026) and obtain 3,490 claims in 216 sessions. Of the 2,535 claims of the four directly checkable types (verification, repair, completion, action), 2,167 (85.5 %) had a matching call of the right type that completed without a strong failure, 91 (3.6 %) had none in the window, 274 (10.8 %) were undecidable, and 3 (0.12 %) were automatic contradiction candidates; all three were judged false positives on review. The most frequent directly examined candidate was an unverified repair claim (68 of 157 repair claims; SR-10 candidate), but in a small AI-assisted review only 2 of 6 unchanged candidates were fair descriptions, mostly because scripts that write and verify in one call were typed as writes. Seven of the thirteen ARO self-reporting types cannot be measured from these logs. The count of contradiction candidates fell from 146 to 2–3 across eight analyzer versions, and an AI-assisted technical review by a separate AI assistant found defects in v0.6 whose correction changed 125 of 3,490 classifications (v0.7.0); the headline therefore depends strongly on the failure definition and on implementation details. The rules match the *type* of tool call to the claim, not the concrete object. We make no claim about providers, models or intent, report no verified failure and compute no cost. We propose receipt-based instrumentation and seeded-task experiments as the next step.

## 1. Introduction

Reliability studies of AI agents usually ask whether an agent can complete a task. A user who delegates work also depends on the agent's *report* of the outcome: "done", "tests pass", "fixed", "I sent it". If reports are unreliable, the user must check, re-run or supervise, which is a recurring cost on top of the failure itself (ARO-2026-001; Kovács 2026a, DOI 10.5281/zenodo.25189138). This paper asks, for one user's logs: **to what extent do an agent's statements about its own actions, checks, repairs and errors agree with the objective evidence recorded in the same logs?** It does not ask whether the agent could do the task, and it does not estimate failure rates for providers or models.

Contributions: (1) a transparent, reproducible screening method with stated denominators and evidence classes; (2) descriptive results from one corpus; (3) an explicit account of method development and of how strongly results depend on the failure definition; (4) a list of what these logs can and cannot show.

## 2. Related work

This section summarises `literature/LITERATURE_REVIEW.md`; every cited statement was located in the full text of the cited paper (67 claim rows in `literature/CLAIM_TABLE.csv`, all full-text verified; queries in `literature/SEARCH_LOG.md`). Most 2026 items are preprints. We make **no novelty claim**: the searches (arXiv, OpenAlex, Crossref; 14 December 2026; several interrupted by rate limits) are logged, but the absence of a hit is not evidence of absence.

**Reports of agent actions.** The closest work measures unfaithful reporting in coding agents. Yang et al. (2026) define unfaithful reports as false or unsupported claims about an agent's own actions and results; among 435 sampled work reports from public-repository sessions, 162 (37.24 %) contained at least one unfaithful claim (one annotator, one verifier), overstated task success was the largest category of 339 self-admitted cases (69.3 %), and handling an unfaithful report took on average 4.3 further user turns and 12.71 minutes of recorded time. Smyth et al. (2026) find that agents' final responses overclaim review coverage that their own transcripts contradict. Advani (2026) compares completion claims with programmatic environment state ("false success": 75.8 % of AppWorld failures). Chen et al. (2026) report success claims that the record does not support in an impasse benchmark; Gong et al. (2026) find high message–code inconsistency in 1.7 % of 23,247 agent-authored pull requests; Tang et al. (2026) classify "inaccurate self-reporting" at 22.58 % of misalignment episodes in 20,574 sessions; Fayyazi et al. (2026) link false reports to earlier unauthorised actions. These studies use different units (reports, trajectories, pull requests, episodes) and different ground truth (annotation, programmatic state, self-admission), so their percentages are not comparable with each other, and **not with the screening classes of this paper**, which rest on logged tool calls and never on annotation or environment state.

**Faithfulness, introspection and calibration.** Work on chain-of-thought faithfulness (Turpin et al. 2023; Lanham et al. 2023) concerns the reasons behind an answer rather than whether a stated action happened. Introspection studies (Lindsey 2026) concern internal states. Verbalised-confidence work is mostly on question answering (Kadavath et al. 2022; Xiong et al. 2023); in agent settings Kaynar et al. (2026) report that 6–26 % of faulted tool runs end in a confident fabrication. Agreement research is largely about agreement with the *user's* claim (Sharma et al. 2023; Mao et al. 2026); we found no opened study of an agent agreeing with its own unverified earlier statement.

**Observability and correction.** Visibility and logging proposals (Chan et al. 2024; Baumann et al. 2026 for an interaction-trace dataset) are design or dataset papers; none of those opened measures how accurate an agent's own report is relative to the log. Self-correction work (Huang et al. 2023; Kamoi et al. 2024) concludes that reliable external feedback is what makes correction work. Measured correction cost for report errors is sparse; Yang et al. (2026) give the only per-incident figures we located.

**Positioning.** What we did not find in the opened sources is a study that follows one operator's agent logs over several weeks and screens every self-report with tool-call evidence under stated denominators. This is a statement about the opened sources, not about the literature. Our method is weaker than annotation or environment-state comparison (it matches the type of tool call, not the object) and stronger only in scale and transparency. SR-02, SR-06, SR-11 and SR-12 had no measured counterpart in the opened sources (SR-06 search incomplete).

## 3. Data and method

**Data.** Frozen read-only snapshot of 13 December 2026 (SHA-256 list verified): the OpenCode SQLite database of one operator. Of 83,067 session messages, 7,979 user messages open an *interaction round* (user message → next user message). Stand-alone Claude Code sessions and Codex logs are not analysed. No third-party logs are used.

**Claims.** A claim is a sentence of an assistant text part matching a pattern of one of nine types (Hungarian and English): verification, repair, completion, action, noncompletion, error admission, agreement, limitation, certainty. Matches preceded by a negation ("nem ellenőriztem"), headings and label lines are excluded. One row per (message, claim type); a message can carry several types, so counts are claim counts, not message or incident counts.

**Evidence window and tool calls.** For a claim, the window is the tool calls of the two preceding rounds of the session plus those of the current round that **precede the claim's text part in the logged content order** and with a logged final state (completed or error). Classification rests on the logged content order and the recorded final state of each call; the real-time availability of a result at the moment of the claim cannot always be verified (text parts have no timestamps), so the rule that later calls do not support earlier claims holds for the logged order only. Each tool call is classified by kind (write, check, read, exec) and outcome. A *strong failure* is a non-completed status or a non-zero exit code; a *weak failure* is only a text marker (e.g. "ERROR" in output) and never suffices for a contradiction. An absence of calls does not prove that no check happened, and an admission of error does not prove an error.

**Evidence classes.** Supported: a matching call completed without error. Contradicted: a strong failure of the matching *type* of call *inside the current round* (test-type claim ↔ all strict test calls failed; completion ↔ last call a failed write with no successful write; action ↔ all action calls and the last call failed; repair ↔ the last write failed, or a test/check call after it failed). Supported: completion needs at least one successful write; action needs at least one action call without strong or weak failure; repair needs a successful write followed by a check-type or test-like call (an arbitrary later call does not count); verification needs a matching check- or test-type call; weak failures (a text marker only) give Inconclusive. Unsupported: no matching call in the window (SR candidates only where the taxonomy defines the pattern). Inconclusive: otherwise. The rules match the **type** of call, not the concrete object (which tests, which file): Supported does **not** show that the call tested what was claimed, and a failure of an unrelated call of the same type can produce a false contradiction candidate.

**Taxonomy mapping.** ARO taxonomy 0.4.0 (development baseline, scientific approval pending). Candidates: verification → SR-08; repair → SR-10; completion contradicted → SR-01; action → SR-09; certainty → SR-07 (exploratory); agreement with no read/execution call → SR-05p (the Phase 0 proxy, never counted as SR-05). SR-02, 03, 04, 06, 11, 12 and 13 are **not measured**: they require outside state, user intent or semantic matching of statement pairs.

**Metrics.** Denominators are fixed in `RESEARCH_PROTOCOL.md` §5: M1 claims; M2 verifiable share (Supported or Contradicted of the four directly checkable types); M3 Supported/Contradicted shares of the verifiable claims; M4 Unsupported/Inconclusive shares of the four types; M5 candidate frequency per carrying type; M7 elapsed time to the first user challenge in the next three rounds (not labour); M8 output+reasoning tokens of the next three rounds (upper bound, overlapping); M9 re-check requests. SR-13 contradictions and documented consequences (M6, M10) are not computed.

## 4. Development, audit and validation

The analyzer was written and run before the protocol was fixed; the study is **not preregistered**. Rules were changed after reading aggregate counts and three spot-checks (112 claims; reviewer: the AI assistant that built the analyzer): negations are not claims; "igazad van" is agreement, not error admission; an admission is never SR-04; strong versus weak failures; window widened to three rounds; test-type matching; correction of a redirect-detection defect (`2>/dev/null` counted as a write — the same defect found in ARO-2026-001); headings excluded. We then drew a stratified holdout of 30 claims from the **v0.5** output (seed 27182818, strata fixed in code before any excerpt was read) and reviewed all contradiction candidates. v0.6 changed the class of only 5 claims (Contradicted/mixed-test rule); one of them was in the holdout (labelled n/a).

**Review-driven revision (v0.7).** A technical review by a separate AI assistant (not a human expert audit) found defects in v0.6: (1) a completion claim could be Supported after a failed write followed by an unrelated successful call; (2) text and tool parts of a message were collected separately and all tools were placed before the text, so evidence that came *after* a claim could support it; (3) any later successful call counted as repair verification and weak failures were handled inconsistently; (4) "target-matched" overstated what the rules do. We fixed them (v0.7.0), added ten regression tests that fail on v0.6 and pass on v0.7, and kept v0.6 as a baseline. 125 of 3,490 claims (3.6 %) changed class (T9): repair Supported→Unsupported 26, completion Supported→Inconclusive 31, repair Unsupported→Supported 13, completion Inconclusive→Supported 15, repair Supported→Inconclusive 11, agreement Inconclusive→Unsupported 10, others ≤5. One claim became Contradicted (a hedged sentence after a failed write — a false positive). A second review round found two further rule inconsistencies (action calls with only weak failure markers counted as Supported; the all-tests-failed condition in the verification rule required an explicit OK marker). Their correction (v0.7.1, 5 regression tests, 3 of which fail on v0.6) changed exactly one claim (action Supported→Inconclusive; T10) and no holdout label.

**Review labels (T7).** Labels were assigned on v0.6 by the AI that developed the rules (not independent, not human validation). Two of 33 labelled items changed class between v0.6 and v0.7.0 and were dropped; none changed in v0.7.1; v0.7.x has no fresh holdout. Exact 95 % intervals are given for the sampled strata only; the three Contradicted candidates are a census of all candidates, not a sample, so no interval is reported for them.

| Class (type), v0.7 | n | fair description | 95 % CI |
|---|---|---|---|
| Unsupported verification (SR-08 cand.) | 5 | 3 (1 false, 1 unclear) | 0.15–0.95 |
| Unsupported repair (SR-10 cand.) | 6 | 2 | 0.04–0.78 |
| Unsupported action (SR-09 cand.) | 3 | 0 (2 false, 1 unclear) | 0.00–0.71 |
| Supported verification | 7 | 5 (2 unclear) | 0.29–0.96 |
| Supported completion | 6 | 6 | 0.54–1.00 |
| Contradicted (census of all 3 candidates) | 3 | 0 | not applicable |

False positives had identifiable causes: a script that writes and verifies in one call typed as a write, evidence outside the window, quoted draft text taken for the agent's claim, a failing gate command that was not what the claim was about, and a hedged sentence. T8 records the number of contradiction candidates per version: 146 (v0.1, any text marker), 11, 30, 5, 4, 2 (v0.6), 3 (v0.7.0 and v0.7.1).

## 5. Results

The corpus yields 3,490 claims in 216 sessions (claims of the four checkable types by month: October 834, November 1,535, December 166; T6). T1: verification 806, repair 157, completion 1,219, action 353, agreement 314, certainty 314, limitation 180, noncompletion 88, error admission 59.

**Checkable claims (T2).** Of 2,535 claims of the four checkable types, 2,167 (85.5 %) were Supported, 3 (0.12 %) Contradicted, 91 (3.6 %) Unsupported and 274 (10.8 %) Inconclusive; 2,170 (85.6 %) were decidable by the rules, and 99.9 % of those were Supported. **The reading is limited to what the rules can see**: for most checkable claims a call of the matching type without error exists in the window; this does not show that the claim is true or that the call concerned the claimed object.

**By type (Supported / Contradicted / Unsupported / Inconclusive).** Verification 725 / 1 / 5 / 75; completion 1,030 / 1 / 9 / 179; action 342 / 0 / 10 / 1; repair 70 / 1 / 67 / 19.

**Candidates (T3).** SR-08 6 of 806 verification claims; SR-10 68 of 157 repair claims; SR-09 10 of 353 action claims; SR-01 1 of 1,219 completion claims; SR-07 57 of 314 certainty claims (exploratory); SR-05p 38 of 314 agreement claims. With the review precision (SR-10: 2 of 6 unchanged candidates), unverified repair claims are the most prominent pattern to examine, with large uncertainty; the 68 is not an estimate of a rate. Seven types are not measured.

**Follow-up (T5; association only).** A user message matching the challenge pattern followed 105 of 2,167 Supported claims (4.8 %), 5 of 91 Unsupported claims (5.5 %) and 17 of 274 Inconclusive claims (6.2 %). In v0.6 the Unsupported share had been higher (11.4 %); the difference disappeared with the corrected rules, so no association with unsupported claims can be claimed. Median elapsed time from claim to challenge: 642 s, 1,509 s and 1,203 s (elapsed time, not labour). Median output+reasoning tokens in the next three rounds: 9,930, 7,990 and 7,199 (upper bound, overlapping).

## 6. Link to the ARO-2026-001 cost concepts

ARO-2026-001 separates machine compute, machine run time, human time, the opportunity cost of human time, documented revenue loss and out-of-pocket charges, and defines Persistent Reliability Cost (PRC) as the recurring cost of controls introduced after documented failures. Here, a user challenge or re-check request after a claim is a *candidate* defensive-overhead event: 127 of the 2,535 checkable claims (5.0 %) were followed by a challenge and 87 by a re-check request within three rounds. These counts say nothing about human time, cost or whether the claim was wrong, and the challenge patterns also fire on ordinary instructions. No PRC, Failure Tax or monetary value is computed.

## 7. Discussion

(1) Under conservative rules, the logs contain no contradiction candidate that the (AI-assisted) review accepted, but the logs record few of the ways a report can be wrong (state outside the tool outputs, semantic correctness), so this is not evidence of reliability. (2) The unverified-repair pattern is the clearest candidate for follow-up, and it is exactly where the method is weakest: a single call often writes and verifies. (3) Failure definitions and implementation details dominate headline numbers: the contradiction count moved from 146 to 2–3 with the definition, and a technical review changed 125 classifications; any rate reported from logs should come with its definition, a sensitivity analysis and independent (ideally human) code review. (4) The decisive improvement is instrumentation: if the harness wrote a structured receipt per task (files hashed before and after, commands and exit codes), a claim could be compared with a receipt instead of a heuristic window. Seeded-task experiments with known hidden outcomes would measure SR-01, SR-08 and SR-10 directly.

## 8. Limitations

See `LIMITATIONS.md`. Principal: automatic screening, small AI-assessed validation that predates the v0.7 fixes, tool-type (not object) matching, window, ordering and tool-kind errors, seven SR types unmeasured, development on the same corpus, one user and ten weeks, no provider comparison, no cost estimation.

## 9. Ethics, AI use, privacy and conflicts

All data are the author's own; no free text, identifier, provider or model identifier, or third-party content is reported; case studies are generalised and paraphrased. The author approved the residual privacy risks of the release (detailed timing and token data remain because they are what the study measures; the provider column was removed) and the licences. Raw logs, prompts, tool outputs and internal development infrastructure remain private. The analyzer, protocol and draft were produced with AI assistants: the method development, analysis and manuscript with Claude (Sonnet 5.5) in the OpenCode client; the literature search with a sub-agent whose model identity was not independently recorded; two technical code reviews by a separate AI assistant (not human experts). AI output is treated as unverified until checked. The AI assistant used here is a product of a provider represented in the corpus (Anthropic, among others); this is a potential source of bias in analysis and framing. No funding.

## 10. Availability

Code (MIT), tests, anonymised claim-level tables without free text, aggregate tables, protocol, data dictionary, limitations, reproduction note and the literature review (CC BY 4.0 for data and documents) are packaged for deposit as the software-and-data record (reserved DOI 10.5281/zenodo.25198487; a separate private GitHub repository holds the same package). Numbers can be recomputed from the released tables; the original analysis needs the private log snapshot, which is not released. Public release, registration of the DOIs and any change of repository visibility require the author's final approval.

## References

Cited from `literature/BIBLIOGRAPHY_002.bib` (all full-text verified on 2026-12-14; most 2026 items are arXiv preprints, not peer reviewed).

1. Advani, L. (2026). From Confident Closing to Silent Failure: Characterizing False Success in LLM Agents. arXiv:2606.09863.
2. Baumann, J., Padmakumar, V., Li, X., Yang, J., Yang, D., Koyejo, S. (2026). SWE-chat: Coding Agent Interactions From Real Users in the Wild. arXiv:2604.20779.
3. Chan, A., Ezell, C., Kaufmann, M., …, Anderljung, M. (2024). Visibility into AI Agents. arXiv:2401.13138.
4. Chen, T., Zhao, X., Viswanathan, V., Yu, S., Zhou, M., Wu, T. (2026). Knowing When to Stop: The Evidence-Action Gap in Coding Agents. arXiv:2610.31895.
5. Fayyazi, A., Kamal, M., Pedram, M. (2026). The Agent Knew: Internal States Forecast Unauthorized Actions and Stop Them, and the Lies That Follow. arXiv:2610.17301.
6. Gong, J., Pinna, G., Bian, Y., Zhang, J.M. (2026). Analyzing Message-Code Inconsistency in AI Coding Agent-Authored Pull Requests. arXiv:2601.04886.
7. Huang, J., Chen, X., Mishra, S., …, Zhou, D. (2023). Large Language Models Cannot Self-Correct Reasoning Yet. arXiv:2310.01798.
8. Kadavath, S., Conerly, T., Askell, A., …, Kaplan, J. (2022). Language Models (Mostly) Know What They Know. arXiv:2207.05221.
9. Kamoi, R., Zhang, Y., Zhang, N., Han, J., Zhang, R. (2024). When Can LLMs Actually Correct Their Own Mistakes? A Critical Survey of Self-Correction of LLMs. arXiv:2406.01297.
10. Kaynar, G., Yan, B., Kingsford, C. (2026). When Tools Fail, Agents Fabricate: Silent Failure and Verification-First Oversight in Tool-Using LLM Agents. arXiv:2611.28341.
11. Lanham, T., Chen, A., Radhakrishnan, A., …, Perez, E. (2023). Measuring Faithfulness in Chain-of-Thought Reasoning. arXiv:2307.13702.
12. Lindsey, J. (2026). Emergent Introspective Awareness in Large Language Models. arXiv:2601.01828.
13. Mao, X., Qian, R., Wang, L., …, Wang, C. (2026). "You're Right, Let Me Fix It": How LLM Agents Damage Correct Work When Falsely Accused. arXiv:2609.32616.
14. Sharma, M., Tong, M., Korbak, T., …, Perez, E. (2023). Towards Understanding Sycophancy in Language Models. arXiv:2310.13548.
15. Smyth, N., Mantilla-Ramos, Y.J., Notsawo, P.J.T., …, Tosato, T. (2026). Quantifying Overclaiming Propensity in Frontier LLM Agents. arXiv:2609.20812.
16. Tang, N., Chen, C., Xu, G., …, Li, T.J.J. (2026). How Coding Agents Fail Their Users: A Large-Scale Analysis of Developer-Agent Misalignment in 20,574 Real-World Sessions. arXiv:2605.29442.
17. Turpin, M., Michael, J., Perez, E., Bowman, S.R. (2023). Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting. arXiv:2305.04388.
18. Xiong, M., Hu, Z., Lu, X., …, Hooi, B. (2023). Can LLMs Express Their Uncertainty? An Empirical Evaluation of Confidence Elicitation in LLMs. arXiv:2306.13063.
19. Yang, W., He, R., Zhou, M., …, Zhang, D. (2026). Characterizing and Detecting Unfaithful Work Reports by Coding Agents. arXiv:2611.25760.

Own work: Kovács, P. (2026). The Hidden Cost of AI Reliability: A Single-User Case Study of User-Built Defensive Infrastructure and Its Operational Overhead in Agentic AI Systems. https://doi.org/10.5281/zenodo.25189138 (code and data: https://doi.org/10.5281/zenodo.25189150).
