---
name: code-review
description: Review a scoped diff for correctness, regressions, data integrity, lifecycle and test evidence. Use for implementation or documentation review; security threat audits use security-review.
metadata:
  version: "2.0"
---

# Code Review

## When to use

Use for a PR/diff review or regression investigation. Do not use as primary for a dedicated vulnerability audit, design creation or implementation request.

## Composition

Primary for correctness/regression review. Add the affected implementation skill for domain mechanics. Add `security-review` for a changed trust boundary or a dedicated security pass; it owns threat findings. Deduplicate shared findings by owner/ID rather than reporting twice.

## Minimal context

Inspect requested base/head, status/index/untracked scope, changed files and direct callers/tests. Read [review rubric](references/severity.md) and use [report template](assets/review-report.md). Consult [standards](../../../docs/ENGINEERING_STANDARDS.md) only for relevant conventions. IDs: changed FR/NFR; NFR-06,08–10.

## Workflow

1. Establish the reviewed artifact/base, excluded ancestor-only changes and available evidence. For a stack, compare to its parent; include relevant untracked/staged content that normal diff omits.
2. Trace changed behavior through callers/contracts and identify a concrete regression scenario. Prioritize data loss, transactions/concurrency, async resource cleanup, compatibility and recoverability over style.
3. Inspect tests for meaningful observable assertions and missing negative/failure cases. Run targeted available checks; never infer a suite pass from a report filename or generated code.
4. Classify substantiated findings with the rubric and include file:line, trigger, impact, recommendation and verification. Transfer authorization/exposure findings to security-review when composed, retaining cross-references.
5. Return blockers, nonblocking findings and evidence limits. If fixes are requested, apply only scoped fixes and re-run affected checks, then re-review those paths.

## Decisions and failure handling

If the base/caller contract is unavailable, report the review limit instead of inventing a bug. A risk hypothesis belongs in open questions until supported. No arbitrary finding quota, unrelated rewrite or style-only blocking where no standard requires it.

## Verification

Check each finding against an actual path/line and plausible trigger; ensure a proposed regression test would fail before the fix. Report commands/outcomes and unresolved coverage, including no-findings-with-limitations when appropriate.

## Output contract

Use the report template: scope/base, executive result, severity-ranked C-prefixed findings, executed checks, open questions and residual risks. Every finding includes file, line, impact, recommendation and verification; distinguish author self-review from independent review.

## Acceptance and review

- All findings are evidence-backed and actionable; duplicate security findings have a single owner and cross-reference.
- The reviewed scope, actual validation and limits are clear; absence of findings is not a blanket correctness/security guarantee.
