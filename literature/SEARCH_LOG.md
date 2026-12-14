# SEARCH_LOG — ARO-2026-002 literature search

Every query issued through scripts/lit.py is appended automatically. Columns: timestamp (Europe/Budapest) | database | exact query | reported total hits | note.

| time | database | query | total hits | note |
|---|---|---|---|---|
| 2026-12-14 14:51 | arxiv | `all:"self-report" AND all:"language model" AND all:reliability` | 54 | top 8 listed |
| 2026-12-14 14:51 | arxiv | `abs:"self-reporting" AND abs:"language models"` | 269 | top 8 listed |
| 2026-12-14 14:52 | arxiv | `abs:introspection AND abs:"language models" AND abs:"self-report"` | 13 | top 8 listed |
| 2026-12-14 14:52 | arxiv | `abs:agent AND abs:misreport*` | 125 | top 8 listed |
| 2026-12-14 14:52 | arxiv | `abs:agents AND abs:"report their own actions"` | 0 | top 8 listed |
| 2026-12-14 14:52 | arxiv | `abs:agent AND abs:unfaithful AND abs:actions AND abs:report` | 1 | top 8 listed |
| 2026-12-14 14:52 | arxiv | `all:"coding agents" AND all:"work reports"` | 6 | top 8 listed |
| 2026-12-14 14:52 | arxiv | `abs:"coding agent" AND (abs:"false claim" OR abs:"falsely claim" OR abs:"claims success" OR abs:"false success")` | 5 | top 8 listed |
| 2026-12-14 14:52 | arxiv | `abs:agent AND abs:"task completion" AND abs:"self-reported" AND abs:verification` | 1 | top 8 listed |
| 2026-12-14 14:52 | arxiv | `abs:"AI agents" AND abs:deception AND abs:"actions" AND abs:honest*` | 1 | top 8 listed |
| 2026-12-14 14:52 | arxiv | `ti:"faithfulness" AND abs:"chain-of-thought"` | 85 | top 8 listed |
| 2026-12-14 14:52 | arxiv | `ti:"say what they think"` | 3 | top 8 listed |
| 2026-12-14 14:52 | arxiv | `abs:"unfaithful" AND abs:"explanations" AND abs:"language models"` | 27 | top 8 listed |
| 2026-12-14 14:52 | arxiv | `abs:agent AND abs:"claimed" AND abs:"tests" AND abs:"actually"` | 20 | top 8 listed |
| 2026-12-14 14:53 | arxiv | `abs:"fabricat*" AND abs:"tool" AND abs:"agent" AND abs:"claims"` | 0 | top 8 listed |
| 2026-12-14 14:53 | arxiv | `ti:sycophancy AND abs:"language models"` | 131 | top 8 listed |
| 2026-12-14 14:53 | arxiv | `abs:sycophancy AND abs:agents AND abs:"coding"` | 9 | top 6 listed |
| 2026-12-14 14:53 | arxiv | `abs:"false agreement" OR abs:"caving" AND abs:"language models" AND abs:user` | 9 | top 6 listed |
| 2026-12-14 14:53 | arxiv | `ti:"verbalized confidence"` | 26 | top 6 listed |
| 2026-12-14 14:53 | arxiv | `abs:"express uncertainty in words" OR abs:"verbalized" AND abs:calibration AND abs:"language models"` | 115 | top 8 listed |
| 2026-12-14 14:53 | arxiv | `abs:"overconfidence" AND abs:"LLM agents" AND abs:calibration` | 4 | top 6 listed |
| 2026-12-14 14:53 | arxiv | `abs:observability AND abs:"LLM agents"` | 882 | top 8 listed |
| 2026-12-14 14:53 | arxiv | `abs:auditability AND abs:"AI agents" AND abs:logging` | 31 | top 6 listed |
| 2026-12-14 14:53 | arxiv | `ti:"visibility into AI agents"` | 1 | top 3 listed |
| 2026-12-14 14:53 | arxiv | `ti:AgentOps AND abs:observability` | 1 | top 5 listed |
| 2026-12-14 14:54 | arxiv | `ti:observability AND abs:agents AND abs:LLM` | 107 | top 8 listed |
| 2026-12-14 14:54 | arxiv | `ti:"infrastructure for AI agents"` | 4 | top 3 listed |
| 2026-12-14 14:54 | arxiv | `abs:"tool hallucination" AND abs:LLM` | 6 | top 6 listed |
| 2026-12-14 14:54 | arxiv | `abs:"tool" AND abs:"misread" OR abs:"ignore" AND abs:"tool outputs" AND abs:"agents" AND abs:unfaithful` | 23 | top 6 listed |
| 2026-12-14 14:54 | arxiv | `ti:"tau-bench" OR ti:"τ-bench"` | 5 | top 4 listed |
| 2026-12-14 14:54 | arxiv | `abs:"tool-use" AND abs:reliability AND abs:agents AND abs:benchmark AND abs:consistency` | 74 | top 6 listed |
| 2026-12-14 14:54 | arxiv | `ti:"cannot self-correct reasoning yet"` | 1 | top 3 listed |
| 2026-12-14 14:54 | arxiv | `ti:"correct their own mistakes"` | 1 | top 4 listed |
| 2026-12-14 14:54 | arxiv | `abs:"self-correction" AND abs:"coding agents" AND abs:cost` | 3 | top 6 listed |
| 2026-12-14 14:54 | arxiv | `abs:"error detection" AND abs:"LLM agents" AND abs:trajectories AND abs:"verify"` | 1 | top 6 listed |
| 2026-12-14 14:54 | arxiv | `ti:"Measuring Faithfulness in Chain-of-Thought Reasoning"` | 1 | top 3 listed |
| 2026-12-14 14:54 | arxiv | `ti:"Towards Understanding Sycophancy in Language Models"` | 1 | top 3 listed |
| 2026-12-14 14:54 | arxiv | `ti:"Can LLMs Express Their Uncertainty"` | 1 | top 3 listed |
| 2026-12-14 14:54 | arxiv | `ti:"Teaching Models to Express Their Uncertainty in Words"` | 1 | top 3 listed |
| 2026-12-14 14:55 | arxiv | `ti:"Language Models (Mostly) Know What They Know"` | 1 | top 3 listed |
| 2026-12-14 14:55 | arxiv | `ti:"Monitoring Reasoning Models for Misbehavior"` | 1 | top 3 listed |
| 2026-12-14 14:55 | arxiv | `ti:"in-context scheming"` | 2 | top 3 listed |

**Note (2026-12-14):** All requests logged above this line were sent with a User-Agent header (and, for OpenAlex/Crossref, a `mailto` parameter) that contained the author's personal e-mail address. In the logged session this concerned the arXiv API/PDF requests above (no OpenAlex/Crossref request had been issued yet). The script was then changed to a generic User-Agent (`ARO-2026-002-litsearch/0.1 (research script)`) and no `mailto`; all later requests use the generic form.


| time | database | query | total hits | note |
|---|---|---|---|---|
| 2026-12-14 15:16 | arxiv | `ti:"How Coding Agents Fail Their Users"` | 1 | top 3 listed |
| 2026-12-14 15:16 | arxiv | `ti:"SWE-chat"` | 1 | top 3 listed |
| 2026-12-14 15:16 | arxiv | `ti:"Towards a Science of AI Agent Reliability"` | 1 | top 3 listed |
| 2026-12-14 15:16 | arxiv | `abs:"agent" AND abs:"claims" AND abs:"unverified" AND abs:"verification" AND abs:"coding"` | 3 | top 6 listed |
| 2026-12-14 15:17 | arxiv | `abs:"reward hacking" AND abs:"agents" AND abs:"falsif*" AND abs:"test*"` | 0 | top 6 listed |
| 2026-12-14 15:17 | arxiv | `abs:"honesty" AND abs:"agentic" AND abs:"misreport*" OR abs:"misrepresent*" AND abs:"tool calls"` | 1 | top 6 listed |
| 2026-12-14 15:18 | openalex | `coding agent unfaithful report of own actions` | 7714 | top 6 listed |
| 2026-12-14 15:18 | openalex | `language model agent false claim of task completion` | 70443 | top 6 listed |
| 2026-12-14 15:18 | openalex | `faithfulness chain-of-thought explanations language models` | 47432 | top 5 listed |
| 2026-12-14 15:18 | openalex | `sycophancy language models user agreement` | 4605 | top 5 listed |
| 2026-12-14 15:18 | crossref | `LLM agent observability audit logging` | 449986 | top 5 listed |
| 2026-12-14 15:18 | crossref | `AI agent self-reported task completion verification` | 2718614 | top 5 listed |
| 2026-12-14 15:18 | openalex | `tool-use LLM agent misreading tool output` | 3745 | top 5 listed |
| 2026-12-14 15:19 | arxiv | `abs:agent AND abs:"tool output" AND (abs:ignore OR abs:contradict OR abs:misinterpret*) AND abs:LLM` | 7 | top 8 listed |
| 2026-12-14 15:19 | arxiv | `abs:"verification" AND abs:"claims" AND abs:"coding agents" AND abs:"test*" AND abs:"did not run"` | 0 | top 6 listed |
| 2026-12-14 15:19 | arxiv | `abs:"agents" AND abs:"hallucinat*" AND abs:"actions" AND abs:"never"  AND abs:"executed"` | 0 | top 6 listed |
| 2026-12-14 15:21 | arxiv | `abs:agent AND (abs:underclaim* OR abs:"understat*" OR abs:"under-report*") AND abs:"task" AND abs:LLM` | 2 | top 6 listed |
| 2026-12-14 15:21 | arxiv | `abs:LLM AND abs:agent AND abs:"denies" AND abs:"error" AND abs:"mistake"` | 0 | top 6 listed |
| 2026-12-14 15:25 | arxiv | `abs:"hallucinated references" AND abs:"language models"` | ERROR | __ERR__ HTTP 429 |
| 2026-12-14 15:26 | arxiv | `abs:LLM AND abs:agent AND abs:"false refusal" AND abs:capabilit*` | 0 | top 6 listed |
| 2026-12-14 15:27 | arxiv | `abs:LLM AND abs:"self-contradict*" AND abs:agent AND abs:summary` | 0 | top 6 listed |
| 2026-12-14 15:27 | openalex | `LLM coding agent claims tests pass but did not run tests` | 21679 | top 6 listed |
| 2026-12-14 15:27 | openalex | `AI assistant incorrectly admits mistake when user challenges` | 2659 | top 5 listed |
| 2026-12-14 15:27 | openalex | `fabricated references hallucinated citations large language model` | 4266 | top 5 listed |
| 2026-12-14 15:28 | arxiv | `abs:"hallucinated references" AND abs:"language models"` | 22 | top 6 listed |
| 2026-12-14 15:28 | arxiv | `abs:"fabricated" AND abs:"citations" AND abs:"LLM"` | 49 | top 6 listed |

## Notes on the search procedure (2026-12-14)

- Every query was run through `scripts/lit.py search` (auto-logged above). Only the top 3–10 listings per query were read (the "top N listed" column); total-hit counts are the database's own counts and are not a measure of relevance. arXiv queries use field-qualified boolean syntax (`abs:`, `ti:`, `all:`), which is strict and can return 0 for relevant papers phrased differently; a 0 or low count is therefore **UNVERIFIED as a negative** (single access mode per query).
- Semantic Scholar was not queried. Google Scholar, ACM DL, IEEE Xplore, SSRN and Zenodo were not searched directly (SSRN/Zenodo items appear only if surfaced via Crossref/OpenAlex).
- arXiv returned HTTP 429 / timeouts several times; rows marked ERROR failed. The failed `hallucinated references` query was re-run later (2 rows).
- Known-item title lookups (rows with `ti:"…"`) were used to resolve arXiv IDs of papers already known to the researcher from the field or cited in an opened paper; those papers were still opened and checked.
- Retrievals (not queries; not logged by the script): arXiv full-text PDFs for 39 IDs (2605.29442, 2604.20779, 2602.16666, 2610.17301, 2611.25760, 2609.20812, 2606.09863, 2610.31895, 2601.04886, 2612.01056, 2607.26451, 2305.04388, 2505.05410, 2307.13702, 2310.13548, 2306.13063, 2205.14334, 2207.05221, 2310.01798, 2406.01297, 2401.13138, 2411.05285, 2412.04141, 2406.12045, 2412.04984, 2503.11926, 2606.23671, 2601.01828, 2509.03730, 2609.32616, 2610.36346, 2602.10133, 2501.10114, 2610.04409, 2601.07767, 2608.11772, 2504.14150, 2611.28341, 2612.04866); one attempted download (2510.22977) hung and was not retained.
