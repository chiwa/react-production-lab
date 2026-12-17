---
name: code-review
description: Review repository diffs for correctness, regressions, maintainability, requirement coverage and genuine validation evidence.
---

# Code Review

## Responsibilities

Assess a scoped code or documentation diff against its requirements/base without automatically committing, staging or merging.

## Applicable standards

Read [AGENTS](../../../AGENTS.md), [engineering standards](../../../docs/ENGINEERING_STANDARDS.md), and [testing strategy](../../../docs/TESTING_STRATEGY.md), [feature matrix](../../../docs/FEATURE_MATRIX.md). Trace Changed FR/NFR IDs; NFR-06,08–10 for review governance as applicable. Referenced root files such as CONTRIBUTING.md and SECURITY.md resolve from the repository root.

## Implementation guidance

- Read CONTRIBUTING.md. Inspect status, base/target, full diff and callers; stacked diffs must exclude ancestor-only work. Include untracked files absent from normal git diff.
- Prioritize observable correctness, security, data loss, concurrency, lifecycle cleanup and failure recovery before style. Assess SOLID by responsibilities rather than interface counts.
- Check contract/schema compatibility and whether tests detect the intended regression rather than incidental mock call order.
- Compare claims to actual commands/reports and docs/progress. Distinguish passed, failed, not run and reasoning-only conclusions.
- Give severity, exact file/line, affected scenario and practical fix for substantiated findings. Fix only within requested/authorized scope and recheck affected behavior.

## Prohibited practices

No invented bugs to fill a quota, cosmetic churn, unrelated rewrites, resets/cleanups, fabricated approval or treating self-review as human merge approval.

## Review checklist

- Are base/diff, preserved existing work, traceability and acceptance correct?
- Where affected, do policy, transactions/retries, expiry and cache cleanup match architecture?

## Acceptance criteria

Produce an evidence-backed prioritized review with validation limitations and residual risks. Report Git status; any fixes receive affected checks. Never mark unrun gates passed or merge automatically. Execute only work authorized by the user's task. Foundation documentation does not imply application implementation or deployment permission.
