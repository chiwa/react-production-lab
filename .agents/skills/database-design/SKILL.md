---
name: database-design
description: Design or change relational schema, migrations, scoped queries, JPA fetch plans, transactions and optimistic locking. Use for persistence invariants; skip UI state and broker-only routing.
metadata:
  version: "2.0"
---

# Database Design

## When to use

Use for migrations, query shape, decimal precision, transaction races or persistence performance. Do not use as primary for a UI cache defect or Kafka-only delivery design.

## Composition

Primary for DB invariants/transaction boundaries. Add `event-driven-architecture` when the transaction owns outbox/dedupe state, `spring-boot-development` for service/HTTP mapping, or `observability-performance` for measured SQL/query cost.

## Minimal context

Read the affected entities, repository queries, service transactions, applied migrations and profile config. Consult [database standards](../../../docs/ENGINEERING_STANDARDS.md#database-concurrency-and-event-processing). IDs: FR-02–05,07–09,12–14,19; NFR-01,04,06–08.

## Workflow

1. List owned data, uniqueness/check/FK invariants, role/branch predicates and affected read/write paths. Define concurrent and rollback examples before selecting locks/isolation.
2. Inspect existing migration history and naming. For selected Flyway use V<version>__<description>.sql and never edit applied migrations; if another tool is selected follow its convention. Test empty-schema and representative upgrade paths.
3. Define decimal precision/scale and rounding by domain contract, using BigDecimal/NUMERIC plus currency, not float/double. Enforce unique SKU, nonnegative values, UTC instants and version constraints at DB and service boundaries.
4. In persistent/production profiles use versioned migration plus schema validation, never create/update/create-drop as an implicit migration. Keep H2 seeds/profile behavior separate and synthetic; PostgreSQL is authoritative for dialect/locking/migration acceptance.
5. Require `spring.jpa.open-in-view=false`: the persistence context must not remain open through controller serialization. Fetch required associations/projections and map DTOs within the appropriate service transaction; do not rely on lazy loads in controllers, serializers or after the transaction closes. Bound each business transaction with audit/outbox where required; avoid network calls under locks. Reject stale versions as 409 through the API adapter. Protect policy check-write races, old/target branch and checkpointed import/bulk partial outcomes.
6. Inspect JPA fetch plans for N+1 on paged lists: measure query counts, use explicit fetch/projection/batch strategies and verify count/pagination correctness. Index scoped access paths from observed plans; do not add indexes or collection fetch joins to pagination blindly.
7. Define commit-safe recipient cursor allocation and durable dedupe keys. For outbox work, ensure business/audit/event intent share one commit and rollback; delegate publication/acknowledgment semantics to event-driven-architecture.

## Decisions and failure handling

For destructive migration, return expand/contract, restore and compatibility options before proceeding. If decimal policy, isolation, bulk atomicity or cursor ordering is unsettled, record a proposed ADR/contract rather than fixing a silent default. Do not claim H2 proves PostgreSQL parity or use presence as a lock.

## Verification

Run selected migration validation and PostgreSQL integration: clean/upgrade schema, constraints, concurrent same-version writes, rollback/outbox atomicity and restart durability. Verify open-in-view is disabled and required associations are fetched/mapped inside service transaction boundaries; serialization after return must trigger neither lazy-loading errors nor additional SQL. Use query-count/plan evidence for N+1 fixes; report H2 reset smoke separately.

## Output contract

Return schema/migration delta, invariants and precision choices, transaction/isolation scope, query-count evidence, compatibility/restore plan, checks and unresolved decisions.

## Acceptance and review

- Affected invariants and transaction rollback hold under PostgreSQL concurrency; persistent startup validates schema without destructive recreation.
- Query changes avoid N+1 with measured counts and preserve scoped pagination; schema/precision/ordering choices are approved or visibly proposed.
