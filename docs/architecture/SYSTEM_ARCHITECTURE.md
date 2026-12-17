# System Architecture — Chapter 00.3

Status: proposed target, not implemented. This document refines [requirements](../REQUIREMENTS.md) without changing their status. [Stack](../TECH_STACK.md), [security](SECURITY_ARCHITECTURE.md), [UI](UI_DESIGN.md) and [traceability](../FEATURE_MATRIX.md) form one design set.

## Scope and boundaries

One authenticated product-management workspace, one Spring Boot modular monolith, synthetic data. Separate deployment of Keycloak, database and brokers does not turn domain modules into microservices. The future monorepo layout is `frontend/`, `backend/`, `infrastructure/`, `tests/`, `docs/`, `.agents/skills/` and `.github/workflows/`; documentation, agent resources and documentation-validation tooling exist today; application directories remain planned.

All nodes below represent planned components. Dashed links are operational traffic.

```mermaid
flowchart LR
    U[Browser: React and TypeScript] -->|OIDC code and PKCE| K[Keycloak]
    U -->|HTTPS REST and bearer SSE| P[Same-origin reverse proxy]
    U -->|WSS and STOMP| P
    P --> B[Spring Boot modular monolith]
    B -->|OIDC Discovery and JWKS HTTPS| K
    B --> D[(H2 demo OR PostgreSQL persistent)]
    K --> I[(Separate identity database)]
    B -->|Outbox relay publishes| Q[Kafka]
    Q -->|Domain event consumers| B
    B <-->|Cache, presence TTL and wake-ups| R[Redis]
    B --> F[Authorized attachment storage]
    B -.-> O[OTel collector and redacted logs]
    B -.-> M[Prometheus and Grafana]
```

Browser traffic cannot access DB, Kafka or Redis directly. Keycloak has separate credentials/schema/storage from application data. H2 refers only to the application demo profile. A reverse proxy serves the static frontend, forwards `/api` and `/ws`, allows upgrades and disables buffering for SSE; Vite is a development server. Production hosting remains open.

## Module and data ownership

| Backend module | Owns | Boundary rules |
|---|---|---|
| Identity/policy | Validated principal, role mapping, local branch assignments and room membership policy | Keycloak owns credentials; backend owns resource authorization. Deny if policy state is unavailable. |
| Products | Products, SKU constraint, price/currency, quantity/status, version | Service performs RBAC/ABAC before queries/mutations; DTOs, not JPA entities, cross APIs. |
| Files/jobs | Attachment metadata, import job/row outcomes and cancellation state | Storage outside public webroot; authorized download handler; bounded workers and row limits. |
| Notifications | Per-recipient notification, preference, read/deleted state and replay sequence | Never infer recipient from a browser field; permission-filter related resources at read/delivery time. |
| Collaboration | Authorized rooms/chat and ephemeral online/typing/editing sessions | Redis TTL presence; proposed retained chat history in PostgreSQL, subject to retention ADR. |
| Audit/events | Audit records, outbox and processed-event records | Business mutation + audit + outbox commit together; immutable audit with restricted read access. |

Modules call service interfaces or consume versioned events; no controller-to-repository shortcuts or cross-module table updates. One deployable initially; split only with an ADR and evidence. Frontend feature modules mirror products, notifications, collaboration and preferences, with a small shared UI/transport layer.

H2 is process-lifetime demo storage: browser reload retains data, backend restart resets it. PostgreSQL has migrations, persistent volumes and backup/restore gates. Use relational constraints, decimal amounts, UTC instants and version-based optimistic locking in both profiles. H2 PostgreSQL mode does not verify dialect, locking or migration equivalence ([H2 reference](https://h2database.com/html/features.html)). Persistent acceptance uses PostgreSQL containers. H2 console and destructive seeds are development-only. Profile-specific migrations must preserve the same logical invariants.

## Transport contracts (proposed)

| Transport | Contract | Failure/ownership behavior |
|---|---|---|
| REST | `/api/products` CRUD/search, `/api/jobs` import/cancel, attachments, preferences, scoped KPI queries | JSON DTOs; bounded pagination/sort allowlist. Error fields: `code`, `status`, `message`, `fieldErrors`, `correlationId`. 400 validation, 401 auth, 403 action denial, 404 missing/inaccessible resource, 409 stale version/unique conflict, 429 rate limit. No stack traces. |
| Notification REST | `GET /api/notifications`, `GET /api/notifications/unread-count`, `PATCH /api/notifications/{id}/read`, `PATCH /api/notifications/read-all`, `DELETE /api/notifications/{id}` | Principal owns records; read-state updates idempotent. Mark-all applies to a captured sequence boundary so later arrivals stay unread. History cursor, unread count and boundary are reconciled from the server. |
| SSE | `GET /api/notifications/stream`, bearer header, `Accept: text/event-stream`; `Last-Event-ID` on resume | Server-issued opaque recipient-bound sequence cursor is SSE `id`; JSON event envelope in `data`; heartbeat comments have no ID. Cursor is not authorization. Invalid/expired cursor requires REST reconciliation. |
| WebSocket/STOMP | `/ws`; SEND `/app/rooms/{roomId}/chat`, `/app/rooms/{roomId}/typing`, `/app/products/{id}/editing`; SUBSCRIBE `/topic/rooms/{roomId}`, `/topic/products/{id}/presence`, `/user/queue/errors` | Authenticate CONNECT; authorize every SEND/SUBSCRIBE and outbound recipient. Clients cannot SEND to `/topic/**` or choose another user's queue. Bounded frames and pre-auth timeout. |

Freeze the OpenAPI and event/destination schemas before the relevant implementation chapters. Envelope fields: `eventId`, `type`, `schemaVersion`, `occurredAt`, `resourceId`, `resourceVersion`, `correlationId`, plus a safe typed payload. Notification cursor/order is separate from UUID event identity; not every event has a product version. Consumers reject unsupported schemas into an operational failure path, not an endless retry loop.

## Mutation, events and Notification Center

```mermaid
sequenceDiagram
    participant UI as React workspace
    participant API as Spring Boot API
    participant DB as PostgreSQL
    participant Relay as Outbox relay
    participant Kafka
    participant N as Notification consumer
    participant Redis
    participant Stream as Owning SSE instance
    UI->>API: REST mutation with bearer and expected version
    API->>API: Validate JWT, role, branch and input
    API->>DB: One transaction: product, audit, outbox
    DB-->>API: Commit
    API-->>UI: Updated product and version
    Relay->>DB: Claim pending outbox rows
    Relay->>Kafka: Publish keyed versioned event
    Kafka-->>Relay: Broker acknowledgment
    Relay->>DB: Mark published
    Kafka->>N: At-least-once consumption
    N->>DB: Transaction: dedupe and per-recipient notification
    DB-->>N: Commit
    N->>Redis: Best-effort notification wake-up
    Redis->>Stream: Wake-up across instances
    Stream->>DB: Read after cursor, recheck recipient policy
    Stream-->>UI: SSE envelope and cursor
    UI->>API: REST history/count reconciliation on gaps
```

Use a polling outbox relay candidate: lease/claim rows with a recoverable timeout, publish by resource ID key, mark only after broker acknowledgment. Crash after publish but before mark creates a duplicate. A consumer transaction atomically records processed `(consumer,eventId)` and notifications unique by `(recipient,eventId,notificationKind)`, then acknowledges Kafka. No exactly-once claim across DB, broker and browser; [Kafka delivery design](https://kafka.apache.org/41/design/design/) motivates explicit end-to-end idempotency. Define retry budget, dead-letter handling and authorized replay in Chapter 15.

Kafka consumer groups distribute processing, not delivery to every SSE instance. Redis wake-ups fan out to local connection registries; they are hints, not notification bodies or a durable queue. Redis Pub/Sub can lose messages ([official semantics](https://redis.io/docs/latest/develop/pubsub/)). Active stream instances periodically scan durable sequence gaps; reconnect and foreground clients reconcile history/count via REST. A crash between notification commit and wake-up therefore delays delivery without losing persistent history. Multi-instance latency and scan cost require measurement.

Persist product/low-stock/import/system notifications and checkpointed job progress before delivery. Coalesce progress to bound record volume; terminal success/failure/cancel state is durable. Server preference policy chooses recipients and allowed channels; progress owner cannot be supplied by the client. A deletion event carries a minimal tombstone and branch context sufficient for policy checks without exposing deleted sensitive content. Replay retention and count semantics need a contract ADR.

## Streaming and collaboration lifecycle

SSE uses fetch with Authorization, an incremental SSE parser, AbortController, bounded queue, jittered exponential reconnect and a heartbeat/idle watchdog. Parse arbitrary network chunk boundaries and multiline data. Authenticate before opening; close at token expiry, then refresh and reconnect with cursor. Do not merely validate the opening HTTP request. Disable proxy buffering/cache and set proxy idle timeout above heartbeat interval. REST remains authoritative for history/read state and KPI refresh; dedupe events and ignore stale resource versions.

WS uses STOMP CONNECT bearer authentication after an origin-checked HTTP upgrade; unauthenticated sockets have a short deadline and cannot send application frames. Reconnect with fresh token, resubscribe only to still-authorized rooms and refetch missed retained chat. Server stamps sender/time and supports a client message ID unique per sender for retry dedupe. Chat durability is proposed PostgreSQL persistence before acknowledgment/broadcast; replay/history endpoint and retention are not yet frozen. Typing/editing events are rate-limited, short-lived and never queued for replay.

Apply current membership/branch checks to every SEND/SUBSCRIBE and to delivery for existing subscribers. Spring's default inbound authorization does not provide outbound filtering: use server-filtered recipients or an explicit outbound policy layer and cross-instance subscription eviction. Close SSE/WS on scheduled token deadlines, even when idle. The [security architecture](SECURITY_ARCHITECTURE.md) defines the CONNECT CSRF decision, JWT checks and policy-revocation gates; no claim of instant JWT revocation is made.

Chapter 19 can use a local simple STOMP broker for a single instance. Chapter 20 explicitly adds Redis fan-out to each instance's local broker, including dedupe of origin echo; Redis is not a STOMP broker relay. Multi-instance durable chat recovery reads persisted history. Presence keys include principal + session + resource with server-managed TTL; aggregate online state across tabs and expire after disconnect/network loss. Editing presence is advisory; only product version checks protect writes.

## Jobs, operations and delivery

Import jobs commit bounded batches with explicit per-row results. Cancellation stops uncommitted work at a checkpoint; already committed rows are reported, not silently rolled back. Export escapes spreadsheet formulas; uploads have size/type checks, random storage keys and authorization on every download. Storage provider, quotas and malware-scanning approach remain open before Chapter 13.

Start Compose with explicit application data profiles (`demo` or `persistent`), identity dependencies, then optional event/observability services as chapters land. Missing required services fail readiness; liveness must not restart a healthy process just because Kafka is down. DB mutations can commit with pending outbox while Kafka is unavailable; expose backlog and degraded event status. Redis loss makes presence unknown; do not present stale users as online. Bounded queues disconnect slow streams; recovery reads durable state. DB outage fails commands rather than accepting uncommitted work.

Structured logs redact bearer/CONNECT headers and personal payloads. Propagate trusted/generated correlation IDs through REST, outbox and event processing. Micrometer observations export traces through OpenTelemetry and metrics to Prometheus/Grafana; protect Actuator endpoints. Track HTTP p95, auth failures, outbox age, consumer lag, notification commit-to-delivery time, reconnects, active streams, queue drops and presence expiry. Avoid user/resource IDs as metric labels. [Boot observability](https://docs.spring.io/spring-boot/reference/actuator/observability.html) describes the instrumentation foundation; dashboards and alert thresholds are planned.

```mermaid
flowchart LR
    PR[Chapter feature branch PR] --> C[Docs, types, lint, unit and scans]
    C --> I[Integration containers and migration tests]
    I --> A[Robot API and Browser acceptance]
    A --> E[Reports, security and load evidence]
    E --> H[Human review and required checks]
    H --> R[Approved merge and immutable release artifact]
    R --> D[Deployment approval, smoke and rollback]
```

CI baseline arrives in 03; suites expand with each feature and consolidate in 27–30. Pin tools/actions, isolate synthetic identities, store genuine reports and redact artifacts. Release promotion uses immutable image digests, migrations with forward/backward compatibility and a tested rollback/restore procedure. Hosting, deployment environment and secrets provider need an ADR; no pipeline or deployment exists today. This documentation task creates no merge, release or tag.

## Acceptance gates and unresolved decisions

Design acceptance: all FR/NFR IDs trace through [FEATURE_MATRIX](../FEATURE_MATRIX.md); the diagrams identify browser-to-API and backend-to-Keycloak traffic; durability and fan-out boundaries are explicit. This is a review criterion, not Chapter 00 merge completion.

Runtime gates (all pending): PostgreSQL restart retains products/audits/notifications; duplicate/crashed outbox processing creates one logical notification; two instances deliver/reconcile without cross-recipient leakage; stream token expiry stops output; concurrent edits return 409; Robot proves two-user bell/read-state/chat/reconnect behavior. At 20 synthetic users measure proposed p95 reads ≤500 ms, writes ≤1 s, notifications ≤2 s with hardware/data/load methodology recorded. No measurements exist yet.

Record ADRs before owning chapters: exact versions (01–02); auth transports/policy freshness (05–06); storage (13); job cancellation (14); outbox/retry/event schemas (15); notification retention/cursors (16); chat durability/history (19); multi-instance limits (20); observability budgets (26); hosting, retention/backups and rollback (30). The next chapter must resolve its dependencies rather than treating these proposals as approved implementation.
