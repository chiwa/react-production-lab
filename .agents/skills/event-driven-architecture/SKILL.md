---
name: event-driven-architecture
description: Build or diagnose Kafka domain-event pipelines, transactional outbox relays, idempotent consumers, retry and dead-letter recovery. Skip direct REST-only changes and ephemeral presence-only work.
metadata:
  version: "2.0"
---

# Event Driven Architecture

## When to use

Use for durable async processing or notification fan-out recovery. Do not use as primary for plain CRUD transactions without event intent or Redis typing-only updates.

## Composition

Primary for publication/consumption behavior. Add `database-design` for atomic outbox/dedupe persistence, `sse-development` for browser notification delivery, or `observability-performance` for backlog/latency evidence.

## Minimal context

Inspect producer/relay/consumer boundaries, event schemas, migrations and selected client/broker config. Read [event flow](../../../docs/architecture/SYSTEM_ARCHITECTURE.md#mutation-events-and-notification-center). IDs: FR-08–10,13–14,19–20; NFR-01,04–05,08.

## Workflow

1. Specify eventId, type, schemaVersion, occurredAt, resourceId, applicable resourceVersion, correlationId and a minimal safe typed payload. Separate event identity, aggregate version and recipient replay cursor.
2. Map transaction and ordering scope. Commit business/audit/outbox atomically, then lease pending relay rows recoverably, publish by resource key with broker acknowledgment and mark published only afterward.
3. Model crash after publish/before mark as duplicate publication. Enforce required relay order; a Kafka partition key cannot repair reversed concurrent DB publication. Define stale/gapped resource-version reconciliation.
4. Commit consumer processed-event key and durable effects together before acknowledging offsets. Set the actual acknowledgment mode against selected Spring Kafka/broker versions; external effects require their own idempotency contract. Notification uniqueness is recipient/event/kind.
5. Classify transient versus permanent/schema failures, cap retry/backoff, and define dead-letter metadata, retention, alerting and authorized idempotent replay. Preserve enough context to diagnose without sensitive payloads.
6. Separate processing groups from connection fan-out: consumer groups load-balance, Redis wake-ups are lossy hints, and durable scans/history reconcile missed instance notifications. Instrument outbox age, lag, attempts and commit-to-delivery segments.

## Decisions and failure handling

If ack mode, relay leases/order, retry budget or schema policy is unresolved, propose alternatives and test gates; do not freeze a library default. On broker loss retain pending durable intent; on poison events bound retries and expose recovery. No dual-write shortcut, early offset acknowledgment, endless poison retry or exactly-once DB-to-browser claim.

## Verification

Exercise PostgreSQL/Kafka relay/consumer crash windows, duplicates, reordered/stale versions, poison schemas, lost Redis hints and backlog restart. Assert one logical durable recipient effect, not one network delivery.

## Output contract

Return envelope/version contract, DB/broker/consumer commit boundaries, ordering/ack decisions, retry/DLQ/replay plan, telemetry and actual crash/dedupe evidence.

## Acceptance and review

- A crash/duplicate cannot lose durable intent or create duplicate logical notification state.
- Failures reach a bounded observable recovery path; ordering and acknowledgment are explicit and tested against selected infrastructure or marked pending.
