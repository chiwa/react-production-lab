# Master Requirements

Status: accepted foundation baseline, integrated through [PR #1](https://github.com/chiwa/react-production-lab/pull/1). All application requirements remain planned, not implemented.
Project: React Production Lab — One Page. One Domain. Real-world Engineering.

## 1. Purpose and scope
Create a portfolio-quality reference application demonstrating production-oriented React engineering with a real Java 21/Spring Boot backend. Use a single authenticated product-management workspace with dialogs, drawers and panels; authentication callbacks may use separate routes. Demonstrate engineering judgment through ADRs, code review, tests and documented trade-offs. No ERP, payments, real customer data or claim of production certification.

## 2. Actors and domain
- Admin: manage products across branches and authorized administration functions.
- Manager: view and mutate products within assigned branches.
- Viewer: read products within assigned branches; no product mutation.
- All authenticated roles: personal notifications, preferences and authorized chat.
- Product: ID, SKU (unique), name, description, category, branch, price (decimal + currency), quantity, low-stock threshold, status, version, audit timestamps.
- Notification: ID, recipient, event ID/type, safe title/body, related resource, creation/read timestamps.
- Chat: message ID, authorized room, sender, body, timestamp; presence is ephemeral.
- Initial demo identities, branches, categories and sample products are synthetic.

## 3. Mandatory functional requirements
| ID | Requirement | Acceptance criteria |
|---|---|---|
| FR-01 | Application shell | Responsive single workspace with KPIs, table, notification bell, chat drawer, profile and connectivity indicators; keyboard accessible. |
| FR-02 | Product CRUD and validation | Create/read/update/delete via REST; required fields, unique SKU, nonnegative price/stock, server validation and useful field errors. |
| FR-03 | Advanced table | Server-side pagination, sorting, filtering and search; debounce, URL state, column preferences, bulk selection and permission-checked bulk actions; handle empty/loading/error states. |
| FR-04 | Forms and files | Validated dialogs/drawers, unsaved changes warning, CSV import/export, attachment upload/download with type/size limits and authorization; sanitize spreadsheet formula injection. |
| FR-05 | Dashboard | KPIs reflect authorized data, update following relevant events, offer meaningful loading and error states. |
| FR-06 | Authentication | Keycloak OIDC authorization code + PKCE; login/logout, expiry, refresh/re-authentication, idle policy and multi-tab logout; no secrets in frontend. |
| FR-07 | Authorization | Server enforces role AND branch attributes on reads, writes, bulk actions and real-time subscriptions; UI hides/disables disallowed actions; negative tests prove no cross-branch disclosure. |
| FR-08 | SSE notification center | Bell with unread count, accessible dropdown, toast, all/unread views, history pagination, individual/all mark-read, delete, notification preferences; only intended authorized recipients see messages. |
| FR-09 | SSE event sources | Product created/updated/deleted, low stock, import success/failure, system/maintenance alerts and job progress. Persist per-recipient notification before delivery; avoid duplicate unread entries. |
| FR-10 | SSE resilience | Heartbeats, reconnect with bounded exponential backoff and jitter, cleanup, cursor/replay or REST reconciliation on gaps, dedupe, version-aware updates, token expiry recovery and cross-tab state reconciliation. |
| FR-11 | WebSocket | Authenticated bidirectional chat, online presence, typing indicator and product-editing presence; authorized rooms and safe message rendering; connection status and reconnect. |
| FR-12 | Concurrent changes | Version-based optimistic locking; stale mutation receives conflict response, offers refresh/retry; optimistic UI rolls back on failure. Editing presence is advisory, not a lock. |
| FR-13 | Background jobs | Asynchronous CSV import with progress, safe cancellation semantics and final success/failure notification; validate rows and report rejected records. |
| FR-14 | Audit trail | Record actor, action, resource, time, correlation ID and permitted before/after values; restrict access and redact secrets/sensitive values. |
| FR-15 | Preferences and UX | Theme, Thai/English locale, notification settings, column/page-size preferences, global search, shortcuts and accessible responsive layouts. |
| FR-16 | Offline/recovery | Detect offline state, distinguish network vs server failures, retry safe operations, reconcile after reconnect; do not silently queue sensitive mutations. |
| FR-17 | Feature flags | Demo-configurable feature toggles; server authorization cannot be bypassed by UI flags. |
| FR-18 | Simulation lab | Demo-only controls for delay, 500/403, expiry, SSE/WS disconnect, duplicate event, conflict, low stock and job failure; isolated from production, resettable and authorized. |
| FR-19 | Distributed events | Kafka domain events, idempotent consumers and durable outbox in persistent profile; Redis cache/presence/pub-sub where justified, cross-instance fan-out and reconcilable delivery. |
| FR-20 | API contract | OpenAPI REST contract, standard error schema, event envelopes, SSE cursor and WS destination contracts, authorization and failure behavior documented. |

## 4. React coverage
Hooks/custom hooks; context for theme/locale; Zustand for client state; TanStack Query for server state; React Hook Form/Zod; component composition, portals, error boundaries, lazy loading/Suspense, memoization based on measurement, virtualization, infinite scroll, code splitting, URL state, responsive design, accessibility and internationalization. Document examples and trade-offs rather than forcing patterns into every component.

## 5. Architecture and technology baseline
- Monorepo: frontend/, backend/, infrastructure/, tests/, docs/, .agents/skills/, .github/workflows/.
- React + TypeScript + Vite, Tailwind CSS/shadcn/ui; Java 21 + supported Spring Boot release; Maven; Spring Security, JPA and validation.
- H2 in-memory seeded demo profile: data survives browser reload but not backend restart. PostgreSQL persistent profile for durable notifications, products and audits across restarts. Versioned migrations and profile-specific seed data; no destructive production seed.
- Keycloak, OAuth2/OIDC, Kafka, Redis and Docker Compose. Start as modular monolith; do not introduce distributed services without ADR.
- REST for commands/queries, SSE for one-way notifications, WebSocket/STOMP for chat and presence. Browser SSE authentication must use reviewed fetch-based bearer streaming or a secure same-origin session/BFF; never bearer tokens in URLs. WebSocket authentication and message-level authorization must be explicitly designed.
- SSE endpoints: GET /api/notifications/stream, GET /api/notifications, GET /api/notifications/unread-count, PATCH /api/notifications/{id}/read, PATCH /api/notifications/read-all, DELETE /api/notifications/{id}. Contract details subject to ADR.
- Event envelope: eventId, type, schemaVersion, occurredAt, resourceId, resourceVersion, correlationId; recipient and payload filtered server-side. At-least-once delivery; do not claim exactly-once.

## 6. Nonfunctional requirements
| ID | Requirement | Verification |
|---|---|---|
| NFR-01 | Security | Threat model; least privilege; input validation, XSS/CSRF according to auth mode, CSP, restricted CORS/origins, rate limits, secure headers, secret management, dependency/SAST and ZAP checks; no tokens in logs/URLs. |
| NFR-02 | Accessibility | Target WCAG 2.2 AA; keyboard flows, focus management, labels, screen-reader notifications and automated/manual checks. |
| NFR-03 | Performance | Proposed lab targets: p95 CRUD reads <=500 ms, mutation <=1 s, notification latency <=2 s under a documented local 20-user test; record environment and actual measurements; no production SLA claim. |
| NFR-04 | Reliability | Bounded queues/timeouts/retries, backpressure/disconnect cleanup, idempotency where appropriate, version conflict handling, persistent restart tests and recovery from missed events. |
| NFR-05 | Observability | Structured redacted logs, correlation IDs, health/readiness, metrics/traces via OpenTelemetry, Prometheus/Grafana; alert and runbook examples. |
| NFR-06 | Maintainability | Strict TypeScript, clear feature/module boundaries, typed contracts, formatting/lint, dependency pinning/lockfiles, code review, ADRs and updated docs. |
| NFR-07 | Reproducibility | Document prerequisites, supported versions, local setup, demo identities, environment variables, Docker Compose profiles, reset and troubleshooting. No real credentials committed. |
| NFR-08 | Quality | Vitest/React Testing Library, JUnit/Mockito, Spring integration/Testcontainers, Robot Framework RequestsLibrary API and Browser Library UI acceptance, k6 and ZAP; publish reports in CI. |
| NFR-09 | Delivery | Feature branch/PR per chapter, required CI checks and human review before merge, protected main where supported, chapter tags, release notes and rollback instructions. |
| NFR-10 | AI governance | AGENTS.md + scoped reusable skills, human-approved design and security review, no secrets in prompts, no fabricated test results, disclose AI assistance and outstanding gaps. |

## 7. Acceptance and definition of done
Each FR/NFR maps to a chapter, implementation, tests and evidence. A chapter is done only after its acceptance checks pass in the relevant environment, documentation/ADRs are updated, PR is reviewed and merged, and progress/tag is recorded. Robot suites cover positive and negative authorization, CRUD, notification bell across two users, read persistence, reconnection, chat/presence, concurrency, import and failure recovery. Test reports, screenshots and performance/security findings must be genuine. Any waived gate requires a documented rationale and human approval.

## 8. Open decisions
Exact dependency versions, authentication transport (fetch SSE vs BFF), WS authentication, hosting, data retention, chat durability, outbox implementation, demo credentials provisioning and performance baseline need ADRs before implementation. Initial targets are proposals, not measured results.
