---
name: documentation
description: Maintain English repository documentation, ADR links, FR/NFR coverage and evidence ledgers; run deterministic Markdown, skill, Mermaid and gitignore checks. Skip application feature implementation.
metadata:
  version: "2.0"
---

# Documentation

## When to use

Use for documentation/refactoring, skill resource links, requirement traceability or doc-tool checks. Do not use as primary for application behavior or a substantive security audit.

## Composition

Primary for documentation/tooling. Add `system-design` for new architecture decisions, `code-review` for correctness review or `security-review` for threat claims; skill-creator guidance applies when creating/refactoring skills.

## Minimal context

Read changed docs and direct references plus affected requirement rows/status evidence. Load [validation usage](../../../tools/docs/README.md) only when running checks, and [skill system guide](../../../docs/AGENT_SKILLS.md) for routing/format changes. IDs: NFR-06,09–10 and affected requirements.

## Workflow

1. Establish artifact scope, evidence date/base and which claims change. Preserve prior evidence as historical rather than silently rewriting it to current status.
2. Write concrete scope/status, requirement coverage, alternatives/open decisions and observable acceptance. Link canonical standards/design instead of duplicating complete policy.
3. For compatibility/discovery claims, inspect official sources and date them; source compatibility is not a successful dependency install or runtime test.
4. Run the maintained validators from tools/docs for relative links/anchors, fenced blocks, FR/NFR rows, skill metadata/structure, Mermaid parsing and gitignore assertions. Use the documented isolated tool environment; do not rely on a developer-specific /tmp path.
5. Fix diagnostics at file/line and rerun affected checks. For tool absence return exit-2 dependency guidance and report not-run rather than silently skipping. Validate new scripts with adversarial fixtures, not only current docs.
6. Update progress with exact commands/results, environment, limits and open decisions; use the standard output contract below. For branch-dependent docs ensure references resolve in the reviewed tree.

## Decisions and failure handling

If a referenced resource is planned, name it as planned text instead of a broken link presented as existing evidence. Keep Mermaid syntax and visual review distinct. Do not promote implemented/verified/chapter-complete status without its evidence or report a failed/unavailable check as passing.

## Verification

Run python tools/docs/validate.py --root . for the full documented check set after dependency setup, plus python -m unittest discover -s tools/docs/tests. Report each result and any unsupported Markdown constructs; no validator is a full security or prose-quality audit.

## Output contract

Return changed documents/resources, FR/NFR coverage, validation commands/counts/exit codes, actual evidence limits, unresolved decisions and handoff readiness.

## Acceptance and review

- Links/anchors, fences, requirement coverage, skill format, Mermaid and ignore rules pass or have explicitly reported actionable failures.
- Maintained validators detect representative malformed fixtures, and documentation status matches evidence without claiming application/runtime verification.
