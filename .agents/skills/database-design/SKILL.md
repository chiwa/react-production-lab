---
name: database-design
description: Design or review schema, migrations, scoped queries, transactions and optimistic concurrency for H2 demo and PostgreSQL profiles.
---

# Database Design

## Responsibilities

Preserve domain invariants, data ownership and durable recovery. PostgreSQL is authoritative for persistent acceptance.

## Applicable standards

Read [AGENTS](../../../AGENTS.md), [engineering standards](../../../docs/ENGINEERING_STANDARDS.md), and [system architecture](../../../docs/architecture/SYSTEM_ARCHITECTURE.md), [security architecture](../../../docs/architecture/SECURITY_ARCHITECTURE.md), [testing strategy](../../../docs/TESTING_STRATEGY.md). Trace FR-02–05,07–09,12–14,19; NFR-01,04,06–08 as applicable. Referenced root files such as CONTRIBUTING.md and SECURITY.md resolve from the repository root.

## Implementation guidance

- Map tables/constraints to modules/invariants: unique SKU, nonnegative values, decimal money/currency, UTC timestamps and versions. Separate identity storage.
- Use versioned migrations and synthetic profile-bound seeds; validate fresh and upgrade paths with compatible rollback/restore strategy for destructive changes.
- Apply scope before count/page/aggregation; check old/target branch and protect policy check-write races transactionally.
- Commit business/audit/outbox coherently with bounded transactions and no remote calls under locks. Reject stale versions as 409; import batches report partial commit/cancellation.
- Use durable unique dedupe keys and measured scoped-query indexes. Define recipient cursor allocation/commit ordering so concurrent notification commits cannot be skipped.

## Prohibited practices

No H2-as-PostgreSQL proof, rewritten applied migrations, destructive persistent auto-schema/seed, floating-point money, unbounded queries, cross-module direct writes or internal DB errors in APIs.

## Review checklist

- Are constraints/policy and same-version/branch-change races verified under concurrent transactions?
- Are migration/restart, dedupe/cursor ordering and backup/restore implications explicit?

## Acceptance criteria

PostgreSQL integration demonstrates migration/invariant preservation, conflict rejection, rollback and restart durability. Report H2 smoke/reset separately. Without application tooling, schemas remain designs with pending integration evidence. Execute only work authorized by the user's task. Foundation documentation does not imply application implementation or deployment permission.
