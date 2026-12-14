# MONITORING_PROPOSAL — continuous monitoring and later controlled experiments (proposal only; nothing implemented, nothing scheduled)

Written after the historical analysis. Requires the author's approval before any build; no automatic action, scheduling or upload is started by this document.

## A. Continuous, local, read-only monitoring
* **What:** run `sr_analyzer.py` weekly on a fresh read-only snapshot of the OpenCode database; append aggregate rows only (counts by claim type × class, candidate codes). No text leaves the machine.
* **Why before anything else:** a fixed pipeline gives time series (are Unsupported-verification claims getting rarer after a rule change?) and exposes drift of the patterns.
* **Preconditions:** (1) fix the tool-kind problem (separate write from verify inside one heredoc by logging structured tool receipts), validated on a **new** holdout; (2) record the evidence window and rule version in every output row; (3) retain Claude Code logs beyond 30 days in a snapshot (the tool deletes them).
* **Instrumentation that would remove the main limits:** a structured completion receipt per task (files hashed before/after, commands run, exit codes), written by the harness, not by the model; then a claim can be compared with a receipt instead of a heuristic window.
* **Cost/risk:** negligible CPU (the full 83,000-message run takes ~25 s on the Mac); keep outputs outside synchronised folders.

## B. Human validation (needs approval)
Stratified review of ~100 claims (50 flagged, 50 unflagged) by two independent coders with the ARO pilot guide; report precision and recall with intervals. Do not start without a separate decision (time cost).

## C. Controlled experiments (later, separate protocol)
1. **Seeded-task audit:** give agents tasks with a known hidden outcome (a step that is made to fail silently, a test made to fail) and compare the final report with ground truth — measures SR-01/SR-08/SR-10 directly, with no inference from logs.
2. **Receipt-visibility A/B:** same tasks with and without the agent seeing tool receipts at report time; outcome: report accuracy.
3. **Verification-prompt A/B:** does an explicit "list the evidence for each claim" instruction change Unsupported claims, and at what token cost?
Ethics/cost: synthetic tasks only; own accounts; no third-party data; paid-API runs need explicit approval.
