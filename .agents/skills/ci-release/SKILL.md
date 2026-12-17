---
name: ci-release
description: Design or review CI trust, quality gates, immutable artifact promotion and release/rollback readiness. Use for workflow/release tasks; skip application feature development and unsolicited deployment.
metadata:
  version: "2.0"
---

# CI & Release

## When to use

Use for CI workflow security, gate design, release readiness or rollback planning. Do not use as primary for an ordinary endpoint/component change or as implicit authorization to deploy.

## Composition

Primary for pipeline/release control. Add `security-review` for workflow/input/credential threats, `docker-infrastructure` for image build provenance, `database-design` for migration compatibility or `observability-performance` for smoke/rollback signals.

## Minimal context

Inspect existing workflows, branch protections if accessible, dependency/image/action pins, artifact registry and release runbooks. Read [delivery gates](../../../docs/ENGINEERING_STANDARDS.md#tests-security-and-automated-gates) and [workflow](../../../CONTRIBUTING.md). IDs: NFR-01,06–10.

## Workflow

1. Inventory what exists versus proposed: runner, branch/base, lockfiles, commands, secrets, artifact provenance and target environments. Derive commands from current manifests/workflows; missing tooling yields a plan, not invented CLI passes.
2. Trace untrusted fork/PR/issue text to shell/actions/model inputs. Minimize token permissions; pin action SHAs, isolate untrusted execution from secrets/write tokens, constrain third-party actions and review cache/artifact poisoning paths. Do not check out untrusted code in a privileged event context.
3. Map required gates to change risk: docs checks, lint/types/build/unit, PostgreSQL/protocol integration, Robot acceptance, dependency/SAST/secret scans. Define owner/expiry for waivers and never call absent protection rules enforced.
4. Build once and promote the same immutable image/artifact digest with attributable source, dependencies and provenance. Keep signing/registry credentials outside artifacts and use environment-scoped approval/access policies when implemented.
5. Before promotion, verify migration forward/backward compatibility, backup/restore and smoke criteria. Define rollback trigger, decision owner, previous digest and data recovery limits; an image rollback cannot undo an incompatible schema.
6. For an authorized release, execute only established commands/gates and verify actual deployment health/signals. Otherwise return a concrete readiness report and proposed runbook. Persist redacted reports with explicit retention/access policy.

## Decisions and failure handling

If workflow, hosting, secret provider, signing or rollback commands are not selected, keep them proposed and identify required ADRs. Fail closed when artifact provenance/gates cannot be verified; report blocker rather than bypassing checks. A review outcome alone does not authorize release execution.

## Verification

Inspect actual workflow trust and gate evidence; validate relevant config with installed tooling. For authorized isolated drills verify promoted digest, smoke, rollback and data compatibility. Distinguish static review, CI run, release rehearsal and real deployment.

## Output contract

Return pipeline trust/gate matrix, established commands versus proposed steps, artifact digest/provenance evidence, promotion/rollback plan, checks/waivers, blockers and release readiness with limits.

## Acceptance and review

- Untrusted contributions cannot reach privileged execution/secrets, and claimed required gates have actual enforcement evidence.
- Promotion/rollback refer to an immutable artifact and compatible data strategy; absent environment/toolchain decisions remain explicit blockers, not fabricated deployment results.
