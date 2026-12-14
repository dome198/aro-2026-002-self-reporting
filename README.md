# ARO-2026-002 — Self-Reporting Analyzer and aggregate data (RELEASE CANDIDATE, NOT RELEASED)

Status: **release candidate. Licences (MIT / CC BY 4.0) and the privacy decisions are author-approved; the DOIs 10.5281/zenodo.25198485 (preprint) and 10.5281/zenodo.25198487 (software and data) are reserved, not registered; nothing is public yet. Final public release awaits the author's approval.**
Companion to the preprint *Can AI Agents Reliably Report Their Own Actions? A Retrospective Screening Analysis of Self-Reporting Reliability in One User's Agentic AI Logs* (version 1.0 release candidate; not peer reviewed; not preregistered). First study: https://doi.org/10.5281/zenodo.25189138 (code and data https://doi.org/10.5281/zenodo.25189150).

**What this is:** a rule-based screening of an agent's self-report claims against logged tool calls. All classes are automatic; an "SR candidate" is **not** a verified failure. The method matches the *type* of tool call to the claim, not the concrete object. Review labels are AI-assisted (not human validation). Read `LIMITATIONS.md` first.

| Path | Content |
|---|---|
| `src/` | analyzer v0.7.1 (stdlib only), v0.6 baseline, result tables, holdout draw, local-only excerpt tool |
| `tests/` | 93 synthetic tests incl. regression tests; manuscript number check |
| `data/` | anonymised claim-level tables (v0.7.1; v0.7.0 and v0.6 kept), review labels — **no free text** |
| `results/` | tables T1–T10; `results_v07_0/`, `results_v06_baseline/` = earlier versions |
| `cases/` | five paraphrased case studies |
| `literature/` | review, bibliography, claim table, search log (all sources full-text verified) |

**Not included:** raw logs, prompts, tool outputs, session identifiers, review excerpts, the private snapshot, the internal source inventory.
**Reproducing the numbers** from the private snapshot needs the original OpenCode database; from `data/` the tables T1–T10 can be recomputed (see `REPRODUCE.md`).
```
python3 -B -I tests/test_sr_analyzer.py
python3 -I tests/check_manuscript_numbers.py
```
