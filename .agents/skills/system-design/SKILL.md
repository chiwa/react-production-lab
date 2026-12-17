---
name: system-design
description: Produce architecture decisions, ADRs and trust/data flow designs with explicit alternatives and failure semantics. Use for cross-module decisions; skip routine implementation inside settled boundaries.
metadata:
  version: "2.0"
---

# System Design

## When to use

Use for new boundaries, transport/data ownership changes or material unresolved trade-offs. Do not use as primary for an ordinary feature within an accepted contract.

## Composition

Primary for design decisions. Add only the domain skill affected: `database-design` for storage, `event-driven-architecture` for events, `security-review` for trust/identity or `observability-performance` for capacity assumptions.

## Minimal context

Read the affected requirements and existing ADRs plus the relevant [system section](../../../docs/architecture/SYSTEM_ARCHITECTURE.md), not every architecture document. Use [ADR template](assets/adr-template.md) when recording a material choice. IDs: affected FR/NFR; NFR-06.

## Workflow

1. State decision, actors, constraints, non-goals and observable acceptance, including why the existing modular monolith boundary is insufficient if proposing a split.
2. Trace current data/authorization/transaction ownership and failure recovery. Diagram only affected browser REST/SSE/WSS, discovery/JWKS, DB/outbox/Kafka/Redis paths; label planned versus existing nodes.
3. Compare viable alternatives against security, reliability, operations, compatibility, reversibility and measured scale. Distinguish documented prerequisites from integration evidence.
4. Write the proposed ADR at `docs/architecture/adr/NNNN-short-name.md` using the [existing ADR template](assets/adr-template.md), with consequences, migration/rollback, policy/retry/ordering boundaries, required tests and a reconsideration trigger. Do not silently mark pending bearer/BFF, retention, outbox or hosting decisions accepted.
5. Review contract dependencies with the relevant supporting skill, update traceability and validate links/Mermaid. Return the specific decision still needed before dependent implementation.

## Decisions and failure handling

If evidence or an owner decision is missing, keep the ADR proposed and isolate work that does not depend on it. Prefer the simplest boundary meeting actual requirements; do not invent performance results, microservices or exactly-once guarantees.

## Verification

Validate affected diagrams/links and walk one success, one denied and one recovery flow against the decision. Cite real compatibility or measurement evidence and explicitly list checks not run.

## Output contract

Return decision scope/requirement IDs, alternatives/trade-offs, proposed ADR path/status, affected boundaries, migration/recovery plan, validation and unresolved approval.

## Acceptance and review

- A reviewer can trace affected trust/data/transaction and failure boundaries to observable acceptance.
- ADR status and evidence limits are explicit; alternatives and future reconsideration are actionable without implying implementation.
