---
name: event-driven-architecture
description: Design or review Kafka events, transactional outbox relays, idempotent consumers and recoverable notification fan-out.
---

# Event Driven Architecture

## Responsibilities

Define durable event intent and observable at-least-once recovery, separating Kafka processing from browser/Redis delivery.

## Applicable standards

Read [AGENTS](../../../AGENTS.md), [engineering standards](../../../docs/ENGINEERING_STANDARDS.md), and [system architecture](../../../docs/architecture/SYSTEM_ARCHITECTURE.md), [testing strategy](../../../docs/TESTING_STRATEGY.md), [feature matrix](../../../docs/FEATURE_MATRIX.md). Trace FR-08–10,13–14,19–20; NFR-01,04–05,08 as applicable. Referenced root files such as CONTRIBUTING.md and SECURITY.md resolve from the repository root.

## Implementation guidance

- Specify envelope/schema evolution, event identity, aggregate key/version, ordering scope and minimal safe payload; define unsupported-schema handling.
- Commit business/audit/outbox together, lease pending rows recoverably, publish with acknowledgment then mark. Crash after publish predictably produces duplicates.
- Define relay ordering; partition keys cannot fix already reversed concurrent outbox publication. Consumers handle stale versions or reconcile explicitly.
- Atomically commit processed-event dedupe and durable effects before offset acknowledgment. Notification uniqueness is recipient/event/kind; external effects need their own idempotency contract.
- Bound retries/dead letters, authorize replay and observe outbox age/consumer lag. Redis wake-ups fan out hints; durable scans/history recover loss. Consumer groups do not broadcast to every SSE instance.

## Prohibited practices

No unsafe DB/Kafka dual writes, exactly-once DB-to-browser claims, early offset acknowledgment, endless poison-event retry, sensitive fan-out payloads or Redis-as-durable-queue assumptions.

## Review checklist

- Are crash windows, ordering/dedupe, schema evolution and replay policy documented/tested?
- Does Kafka/Redis loss delay recoverable work rather than silently lose durable notification history?

## Acceptance criteria

Persistent tests cover relay/consumer crashes, duplicates, backlog, schema errors and dropped wake-ups with one logical notification and actual telemetry. Documentation provides these acceptance cases with runtime status pending. Execute only work authorized by the user's task. Foundation documentation does not imply application implementation or deployment permission.
