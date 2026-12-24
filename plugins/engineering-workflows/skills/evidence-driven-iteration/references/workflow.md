# Coordinating the evidence and integration

## Record the acceptance contract

Use an explicit table where the user's goal has several independent gates. For each row, specify the scope, expected outcome, test method, exact comparator and unit. A visual metric, semantic guarantee, safety check and deployment observation may all belong in one contract, but they are separate rows.

Pin the input/reference, not an arbitrary desired output that silently changes as the implementation evolves. If there are legitimate reasons to regenerate or rebaseline (a reviewed feature changes expected behavior, a reference was actually corrupted), preserve old evidence and document why the expected result changes. Ask for the user's decision if this would alter their acceptance requirement. Do not discard the baseline to make a failed test pass.

A comparison using a different tool or raster engine can diagnose a measurement issue. Label it as secondary; it cannot replace an agreed primary comparison without a justified, explicit contract change.

## Track a small ledger

Keep one row per gate unit and a concise experiment ledger. Suggested record:

| Field | Purpose |
| --- | --- |
| Target and exact base | Prevent wrong-repository or stale-revision work |
| Reference and test ID | Identify immutable baseline artifact and expected behavior |
| Candidate revision | Tie evidence to one immutable state |
| Method and provenance | Reproduce test, environment and reference |
| Baseline / result / comparator | Distinguish improvement from passing |
| Semantic checks | Preserve correctness beyond the numerical metric |
| Owner / disposition | Distinguish in-flight, retained, rejected, blocked |
| Evidence path | Retrieve logs, diffs, screenshots or exact response |
| Remaining failure | Decide what should happen next |

Use actual counts for progress when gates can be enumerated, such as "14/20 cases passed; 2 fail and 4 remain unrun". An unknown denominator is not 0%. Do not turn estimated completion into a measured percentage. A meaningful status update identifies the last changed result, why it changed, the next test, and whether the user needs to act. Use the cadence the user asked for; do not invent a scheduler frequency or claim a future check exists unless available.

## Freeze and integrate

1. Confirm repository/environment identity again, fetch or check the authorized base and verify what has changed since the baseline. Preserve any unrelated work.
2. Review diffs against the reported hypothesis, owned scope and controls. Reject candidates that pass only by hiding content, suppressing errors, changing input, weakening the threshold or replacing a real interface with a proxy.
3. Integrate compatible candidates into a distinct candidate tree. For conflicting patches, replay the selected behavior and remeasure; do not simply concatenate improvements.
4. Freeze the commit or stable content fingerprint and test environment. Disable hot-reload or concurrent writes during acceptance runs. If content changes, invalidate results from the earlier candidate.
5. Run all agreed acceptance units with the unchanged comparison method; run build, type checks, unit/integration tests and negative/security controls relevant to this defect. Use independent native/client or target-environment checks where local simulation does not establish correctness.
6. Keep needed raw evidence. A failure in an infrastructure step is not a product pass, nor is a pre-check success evidence of a completed suite. Report exactly what ran and what did not.

## Worked example: formatted document export

This is an illustrative fictional experiment, not a published benchmark or a universal threshold.

Requirement: each of two pages must have fewer than 10% changed pixels when comparing the original source to live editor and live editor to editable native export. All views use agreed page boxes and a pinned raster method; the original link destinations and editable text must survive. In addition, the native export must preserve pagination and reading order. The actual threshold was supplied by the hypothetical user.

| Gate unit | Baseline | Candidate A | Candidate B | Requirement |
| --- | ---: | ---: | ---: | --- |
| Source to editor, page 1 | 5.8% | 5.8% | 5.8% | <10% |
| Source to editor, page 2 | 8.3% | 8.3% | 8.3% | <10% |
| Editor to native, page 1 | 7.1% | 7.1% | 7.1% | <10% |
| Editor to native, page 2 | 12.6% | 10.4% | 9.7% | <10% |
| Native editable text and links | fail | pass | pass | pass |
| Native pagination | pass | pass | pass | pass |

Candidate A improved the native export, and the average is below the threshold, but page 2 still fails. A screenshot substituted for editable content is also unacceptable, even if its pixels match. Retain Candidate A only as partial work if justified. Target the remaining discrepancy using a measured source-informed layout hypothesis. Candidate B satisfies the abbreviated example; before claiming completion, verify it on the complete corpus, other affected paths, controls and frozen revision. An independent PDF-to-native diagnostic may be useful, but cannot substitute for editor-to-native.

## Stop and report

The release gate is the user's agreed contract on the exact candidate, not the amount of effort or number of experiments. All local checks green does not grant permission to push or merge, and a merge does not prove deployed behavior. If external action is authorized, verify the destination and exact final content, perform the permitted step, and check the actual release/deployment independently. If unavailable, report that remaining observation without inventing success.

Stop on a passing complete contract, explicit cancellation, permission boundary, exhausted budget, or a blocker that makes further measurements invalid. If measurements plateau, choose a genuinely different causal hypothesis, narrow the fault, or surface the constraint; do not loop identical experiments indefinitely. Preserve reusable findings and unresolved failures, clean up only resources created for this task when safe, and stop any task-specific checkpoint mechanisms.
