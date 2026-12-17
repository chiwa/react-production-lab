---
name: react-development
description: Build or review React and TypeScript workspace features, forms, tables and client state in React Production Lab.
---

# React Development

## Responsibilities

Deliver accessible feature-scoped React behavior with explicit async states. A foundation documentation task does not authorize application scaffolding.

## Applicable standards

Read [AGENTS](../../../AGENTS.md), [engineering standards](../../../docs/ENGINEERING_STANDARDS.md), and [UI design](../../../docs/architecture/UI_DESIGN.md), [testing strategy](../../../docs/TESTING_STRATEGY.md). Trace FR-01–05,08,10–12,15–18; NFR-02–04,06,08 as applicable. Referenced root files such as CONTRIBUTING.md and SECURITY.md resolve from the repository root.

## Implementation guidance

- Inspect existing feature patterns and package peers. Use strict types and validate unknown external JSON instead of hiding mismatches with assertions.
- Assign server data to TanStack Query, shareable filters/page/sort to validated URL state, forms to React Hook Form/Zod and transient shared panels to narrowly subscribed Zustand. Theme/locale use small Context providers.
- Scope query keys by identity/branch and clear caches/stores on logout or identity change. Snapshot/rollback optimistic edits; reconcile uncertain writes and provide a 409 review/retry flow.
- Hooks clean up requests, timers and subscriptions on unmount/account change and tolerate development remounts. Model loading, refreshing, empty, denied, offline and error states.
- Compose labelled keyboard-accessible controls with modal focus/unsaved-change behavior, localization and reduced motion. Measure before memoization or virtualization.

## Prohibited practices

No unsafe any/assertion shortcuts, persisted bearer tokens, UI-only authorization, permanent duplicate server state in Zustand, silent mutation queues or untrusted HTML.

## Review checklist

- Are query keys/reset and hook cleanup identity-safe, with rollback and actionable errors?
- Are keyboard/focus and all async/permission states covered without confusing UI controls with security?

## Acceptance criteria

Once tooling exists, record type/lint/component/build and relevant Robot UI results, including invalid form, server error and affected conflict/identity cleanup cases. No runtime pass without execution. Execute only work authorized by the user's task. Foundation documentation does not imply application implementation or deployment permission.
