---
name: react-development
description: Implement or diagnose React/TypeScript feature UI, forms, tables, hooks and client state. Use for UI behavior; skip backend-only work and dedicated security audits.
metadata:
  version: "2.0"
---

# React Development

## When to use

Use for a product form, table, workspace interaction or client lifecycle defect. Do not use as primary for API contracts, transport protocol implementation or a security audit.

## Composition

Primary for UI behavior. Add `spring-boot-development` only when the API contract changes, `robot-framework` for browser acceptance, or `sse-development` / `websocket-development` for transport work. A dedicated threat review belongs to `security-review`.

## Minimal context

Read the affected feature, adjacent tests, dependency manifest/lockfile and only the relevant [UI state boundaries](../../../docs/architecture/UI_DESIGN.md). Consult [React standards](../../../docs/ENGINEERING_STANDARDS.md#react-and-typescript) for conventions. Relevant IDs: FR-01–05,08,10–12,15–18; NFR-02–04,06,08.

## Workflow

1. Trace the user action through component, hook, query and API boundary. Write visible success, invalid-input, denied, loading/empty and recovery examples before editing.
2. Check installed React, React DOM, types and component/form peers from manifests and lockfiles. If absent, produce a compatible selection proposal; do not assume React 19 candidates are already installed or suppress peer errors.
3. Preserve the `products`, `notifications`, `collaboration` and `preferences` feature modules, with `shared` as their supporting layer. Keep the change inside its owning feature; do not move domain behavior into shared merely for reuse. Put server data in TanStack Query, shareable filters/page/sort in validated URL state, forms in React Hook Form/Zod, theme/locale in small Context providers and transient shared panel state in narrow Zustand subscriptions. Prefer component-local state when sharing is unnecessary.
4. Validate unknown API data and use strict types. Scope query keys by account/branch, cancel stale requests and clear cached data on scope/identity changes. Snapshot optimistic edits, rollback failures and reconcile unknown mutation outcomes before retry.
5. Handle API failures explicitly: field errors, safe 403/404, 409 review/refresh and bounded read retries. Error boundaries cover render/lazy-chunk failures, not fetch/event-handler exceptions; preserve safe drafts and expose a recovery action.
6. Compose accessible labels, focus/unsaved-change behavior, Thai/English formatting and reduced motion. Clean up effects/aborts/timers on remount/unmount and identity changes. Measure render work before memoization/virtualization.

## Decisions and failure handling

If an API contract is missing, stop the dependent binding and return the minimal proposed contract to its owner. If permissions change, purge affected caches and reconcile rather than trusting hidden controls. Do not use any/unsafe casts to conceal contract errors, inject untrusted HTML, duplicate permanent server state in Zustand or silently queue sensitive mutations.

## Verification

Discover existing scripts, then run relevant strict types, lint, component/build checks. Demonstrate keyboard/validation/API-error behavior, cleanup on remount and applicable conflict/account-switch regressions. Add Browser acceptance for the user journey when requested; name missing tools rather than invent commands.

## Output contract

Return changed feature boundaries, state ownership, contract assumptions, observable before/after behavior, executed checks and recovery/accessibility gaps.

## Acceptance and review

- A user can complete the intended flow with keyboard and understand validation/server failures; stale updates cannot silently overwrite newer data.
- Identity-safe query state and deterministic cleanup are tested where affected; React peer compatibility is evidenced by actual resolution/build or explicitly pending.
