---
name: evidence-driven-iteration
description: Investigate and fix a measurable engineering defect with reproducible artifact-level evidence, bounded experiments, and exact-candidate regression checks. Use for multi-step debugging, fidelity, performance, migration, or contract failures with an objective acceptance gate; not for ordinary edits without a measurable defect.
---

# Evidence-driven iteration

Keep the user's goal fixed while changing hypotheses. A candidate is successful only when its observed behavior satisfies the agreed acceptance contract on the intended target. Do not substitute a convenient proxy for the requested behavior.

## 1. Establish the contract

- Verify the actual target: repository identity and issue, deployment/environment, version or commit, and permitted write scope. If work is resumed, verify again. Never carry evidence from a different target into the acceptance record.
- Identify the failing artifact or request and the expected result. Define the unit of comparison (page, API call, transaction, benchmark sample, etc.), reference, measurement method, comparator, and semantic invariants. Record the user's existing acceptance threshold exactly, including strict vs inclusive bounds.
- Preserve baseline inputs, reference artifacts, configuration, and relevant tool versions. Use sanitized or authorized fixtures with provenance. Keep read-only research separate from mutation.
- If an essential criterion is ambiguous, first collect available evidence, then ask a focused question. Do not invent a threshold and represent it as the user's decision.

## 2. Reproduce before fixing

Run the actual failing path on the identified target before editing. Capture command, artifact IDs or hashes, exit status, and failure evidence. Separate product failure from setup, permission, dependency, capacity, or harness failure. If reproduction is unavailable, report that distinction and gather evidence without claiming a fix.

Use diagnostics to locate the failing stage. For example, compare source to intermediate representation separately from intermediate representation to final output. Establish a known-good or negative control where meaningful.

## 3. Run bounded experiments

Select a falsifiable hypothesis: a cause, an expected observation if true, and what would disprove it. Change the smallest justified component. Measure the same baseline and candidate using the unchanged contract. Log failures as well as improvements; reject changes that merely improve a secondary metric or harm semantic correctness.

When independent hypotheses merit parallel work and delegation is available and authorized, assign each lane an exact base, file ownership or isolated worktree, known baseline, allowed changes, focused test, negative/non-regression control, and return format. Otherwise run them serially. Avoid competing writes to one tree. Use [the experiment brief](references/experiment-brief.md) for handoff and evidence.

Prefer local focused tests for rapid iteration when they exercise the real path, followed by target-environment or native validation where relevant. Do not assume a substitute renderer, mock, or benchmark proves production behavior. Pin the environment when measurement depends on it. Never weaken tests, trim the failing corpus, regenerate an unchanged reference, or conceal failing units to reach the goal. A legitimate requirement or reference change needs a separate, recorded acceptance decision.

## 4. Integrate and verify

Designate one coordinator for the integration and acceptance decision. Review candidate diffs and evidence, check overlapping work, and integrate only compatible improvements. Preserve unrelated edits. Freeze the exact candidate revision or content hash; record the actual environment and rerun the complete agreed gate, including unaffected cases and negative controls. A targeted improvement, successful build, average score, or another agent's assertion does not establish acceptance.

Read [the integration workflow](references/workflow.md) when several experiments, release decisions, or checkpoint reports are needed. It includes an evidence ledger and a worked example.

## 5. Close responsibly

At requested checkpoints, report actual measured units passing/total, remaining failures, best accepted candidate, rejected hypotheses, active owners and blockers. Avoid unmeasured percentage estimates or claiming that an agent is actively running without checking. Stop unnecessary tasks when the goal is met, scope is cancelled, or permission/budget is exhausted.

Return what changed, the exact tested revision, reproducible commands, independent checks and their observed results, and remaining limitations. If the complete gate is not satisfied, say what failed and preserve useful partial work. If authorized, ship only the candidate that satisfied the agreed gate; remote writes, merges, deployment and publication each retain their existing permission boundaries. Verify the release or live deployment separately and distinguish that evidence from local success.
