---
name: system-design
description: Design or review module boundaries, transport and data flows, architecture trade-offs and ADRs.
---

# System Design

## Responsibilities

Translate requirements into reviewable boundaries and failure semantics, separating target design, accepted decision and measured implementation.

## Applicable standards

Read [AGENTS](../../../AGENTS.md), [engineering standards](../../../docs/ENGINEERING_STANDARDS.md), and [system architecture](../../../docs/architecture/SYSTEM_ARCHITECTURE.md), [security architecture](../../../docs/architecture/SECURITY_ARCHITECTURE.md), [UI design](../../../docs/architecture/UI_DESIGN.md), [feature matrix](../../../docs/FEATURE_MATRIX.md). Trace Affected FR-01–20 and NFR-01–10 as applicable. Referenced root files such as CONTRIBUTING.md and SECURITY.md resolve from the repository root.

## Implementation guidance

- Identify actors, owned modules/data, trust boundaries, requirement IDs and non-goals. Preserve the modular monolith unless an ADR justifies a change.
- Diagram REST/SSE/WSS, backend-to-Keycloak discovery/JWKS, storage, outbox/Kafka and Redis. Label planned components and operational traffic.
- For each flow specify transaction/durability boundaries, authorization at access/delivery, retry/dedupe, overload and recovery after network/process loss.
- Compare meaningful alternatives for material decisions, with benefit, cost, reconsideration trigger and unresolved dependency. Record status/security/data consequences in ADRs.
- Assign observable acceptance examples and owning chapters, updating traceability without implying human approval.

## Prohibited practices

No diagram-only security assurance, unsupported exact compatibility, invented load results, exactly-once DB-to-browser claims or unjustified service/transport scope expansion.

## Review checklist

- Can a reviewer locate data owners, discovery/JWKS, trust boundaries and failure/revocation paths?
- Are trade-offs, open decisions, acceptance and actual evidence clearly distinguished?

## Acceptance criteria

Affected requirements trace to a coherent design and future tests; links and Mermaid syntax validate. Material decisions have reviewable ADR status and alternatives; approval is pending unless evidenced. Execute only work authorized by the user's task. Foundation documentation does not imply application implementation or deployment permission.
