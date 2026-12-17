---
name: robot-framework
description: Create or review Robot RequestsLibrary API and Browser Library UI suites with isolated identities and reproducible evidence.
---

# Robot Framework

## Responsibilities

Express user/API acceptance and denied cases without duplicating implementation tests. Use reviewed helpers/integration tests for raw protocol gaps.

## Applicable standards

Read [AGENTS](../../../AGENTS.md), [engineering standards](../../../docs/ENGINEERING_STANDARDS.md), and [testing strategy](../../../docs/TESTING_STRATEGY.md), [feature matrix](../../../docs/FEATURE_MATRIX.md), [security architecture](../../../docs/architecture/SECURITY_ARCHITECTURE.md). Trace NFR-08 and scenario-specific FR/NFR IDs as applicable. Referenced root files such as CONTRIBUTING.md and SECURITY.md resolve from the repository root.

## Implementation guidance

- Inspect existing runners before choosing commands. Pin Robot/Python/libraries, Node/browser binaries and services; record profile/tool versions.
- Tag cases by requirement/chapter/layer, reuse business keywords and isolate synthetic IDs. Assert observable body/status/UI, including negative role/branch cases.
- RequestsLibrary uses a reviewed test identity/token flow with explicit expected statuses. Do not weaken the public SPA client or enable password grants for convenience; redact keyword logs/artifacts.
- Browser Library uses accessible/stable selectors, independent contexts per user and pages for tab behavior. Assert both recipient bell/chat delivery and nonrecipient isolation.
- Wait on observable event/count/job state with bounded polling/assertions; teardown contexts/connections even on failure. Keep output in ignored report directories and diagnose flakes.

## Prohibited practices

No fixed sleeps as synchronization, shared mutable login across users/tests, production data/resets, exposed tokens, duplicate standalone Playwright suites without rationale or fabricated pass/report links.

## Review checklist

- Are fixtures independent, waits state-based and failure cleanup reliable?
- Do reports prove positive/negative behavior without secrets, and are raw streaming test gaps explicit?

## Acceptance criteria

Required API/UI cases pass in the recorded environment with redacted output.xml/log.html/report.html and relevant artifacts when runners exist. Missing services/tooling means pending evidence, not passed tests; docs-only tasks provide the scenario plan. Execute only work authorized by the user's task. Foundation documentation does not imply application implementation or deployment permission.
