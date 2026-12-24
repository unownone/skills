# Experiment brief

Use this when assigning an independent lane or recording a substantial experiment. Keep the brief short enough to act on without reading the entire history. Replace example fields with the actual facts; leave unknowns labelled.

## Assignment

```text
Goal: [specific observed user outcome]
Target: [repository/issue URL or service, exact base revision]
Environment: [runtime/tool versions, local or deployed, fixture provenance]
Baseline: [artifact/case/unit, exact repro command, observed failure]
Gate: [metric, comparator, threshold, unit; semantic and negative checks]
Hypothesis: [suspected cause, predicted observation, falsification condition]
Owned scope: [files, worktree, port/database namespace as needed]
Forbidden: [reference/threshold changes, unsupported assumptions, unrelated edits]
Focused checks: [same repro + control + affected regression]
Authority: [allowed local edits; external actions permitted/not permitted]
Budget and stop: [user limits, next checkpoint, condition to stop]
Return: [candidate diff/revision, exact commands and artifact paths,
         before/after measurements, exit status, regressions, limitations]
```

When multiple independent causes exist, assign them on the same verified baseline, not on copies of a moving branch. For shared files, assign non-overlapping changes or use separate candidate trees and have the coordinator reconcile the evidence. An existing owner must relinquish or finish a lane before another takes it over.

## Result record

```text
Experiment ID:
Base revision:
Candidate revision/hash:
Hypothesis:
Measured unit | Baseline | Candidate | Gate | PASS/FAIL
Semantic and negative controls:
Toolchain and invocation:
Artifacts:
Observed regressions:
Decision: retain / reject / blocked / diagnostic only
Reason:
Next action:
```

A result record should identify enough to reproduce the measurement, not display an enormous raw log. Keep original logs and evidence in an authorized workspace. Never include actual secrets, private customer records, or hidden assistant instructions in a public report. Summarize private evidence with aggregate or sanitized examples.

## Choosing a useful falsification

- API: if a retry handler creates duplicate records, isolate a known replay with the same idempotency key and independently count stored records. Check the successful first request and a different key too. A lower latency number is unrelated to this gate.
- UI: if layout changes on revalidation, capture the actual visible state before and after a fetch using controlled dimensions and data. Check retained input and keyboard focus, not just screenshot similarity.
- Performance: if a database index removes a scan, inspect the query plan and compare like-for-like representative measurements (warm/cold conditions, load, dataset, environment). A single favorable run is a diagnostic, not a proven p95 improvement.
- Document transfer: if a format conversion joins two logical fields, determine where the representation first combines them. Confirm separately that the exported artifacts preserve text, links and their intended order, layout and editability.
