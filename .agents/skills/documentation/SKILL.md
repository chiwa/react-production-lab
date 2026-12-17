---
name: documentation
description: Create or update English repository docs, diagrams, requirement traceability and evidence-based chapter progress.
---

# Documentation

## Responsibilities

Keep requirements/design/standards/evidence consistent, preserving drafts and honestly labelling future capabilities.

## Applicable standards

Read [AGENTS](../../../AGENTS.md), [engineering standards](../../../docs/ENGINEERING_STANDARDS.md), and [requirements](../../../docs/REQUIREMENTS.md), [roadmap](../../../docs/ROADMAP.md), [feature matrix](../../../docs/FEATURE_MATRIX.md), [progress](../../../docs/PROGRESS.md). Trace NFR-06,09–10 and affected FR/NFR IDs as applicable. Referenced root files such as CONTRIBUTING.md and SECURITY.md resolve from the repository root.

## Implementation guidance

- Inspect relevant docs, refs/status and untracked work before editing. Separate historical evidence from current state and preserve unrelated drafts/machine settings.
- State scope/status, requirement IDs, alternatives, open decisions and observable acceptance. Link canonical architecture/standards rather than duplicating full policy.
- Align Mermaid with trust/data/operational flows and planned components. Verify new/changed compatibility claims against official dated sources; source review is not integration testing.
- Validate relative links, metadata, fences/tables, requirement rows and Mermaid syntax. Record parser/tool versions and limitations; syntax is not visual rendering review.
- Update progress/feature status only with implementation/test/merge evidence. Commit concise redacted conclusions, not generated reports; describe observed and intended branch stack separately.

## Prohibited practices

No invented runtime/CI/security passes, fabricated approval, premature completion, secrets in examples, placeholders posed as evidence or automatic merge/tag actions.

## Review checklist

- Are Java 21, transport/auth contracts and documented/planned/verified states consistent?
- Do links/diagrams/traceability resolve and do outcomes expose missing gates and open decisions?

## Acceptance criteria

Required docs/metadata exist, relative links/fences/diagram syntax validate, coverage is preserved and evidence limits are explicit. Report changes, checks, issues and Git status; local validation does not satisfy human review/merge. Execute only work authorized by the user's task. Foundation documentation does not imply application implementation or deployment permission.
