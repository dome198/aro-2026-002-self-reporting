# Privacy review — ARO-2026-002 release candidate (prepared and author-approved 2026-12-14)

Scope: every file of the package was scanned for 26 pattern classes (names of the author's accounts, machines, internal systems and correspondents; e-mail addresses; home-directory and local-folder paths; session/UUID identifiers; credential-like strings; internal hostnames; IP addresses). Result: **0 hits** in the package. The scanner itself is not shipped because its pattern list names third parties.

## Measures
No free text, prompts, tool outputs, paths or session identifiers are in any table; claim and session ids are truncated hashes; case studies are paraphrased; no third party's logs were used; a second user's rule files are excluded; the literature search log notes that early arXiv requests carried the author's e-mail address (the script no longer does).

## Residual risks — author decision of 2026-12-14: accepted, with the changes noted
| # | Risk | Note |
|---|---|---|
| R1 | The claim-level table carries month, token counts and timing per claim: a possible fingerprint of the author's working pattern | **accepted**: tokens and times are what the study measures |
| R2 | Provider identifiers could be read as a provider comparison | **resolved**: the `provider` column was removed from the analyzer output and all released tables; classes unchanged |
| R3 | Claim-pattern lists and code comments are partly Hungarian | **accepted**, no personal data |
| R4 | The scan cannot detect re-identification from context | **accepted** on the condition (met on 2026-12-14) that the case studies contain no trade secret or third-party-traceable information; they were generalised and re-read for this |
| R5 | Author name, ORCID and AI-use disclosure appear in the manuscript | **accepted**, consistent with study 1 |
| R6 | Review labels were assigned by the AI that built the rules | **accepted**; labelled AI-assisted everywhere, the documented methodological and privacy limits remain in the publication |

Not a legal opinion. Raw logs, private conversations, access credentials and internal development infrastructure stay private.
