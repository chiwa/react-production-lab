# Development Roadmap

Status: accepted foundation roadmap; no application implementation chapter is complete. Requirements: [Master Requirements](REQUIREMENTS.md).
One chapter = one focused feature branch, reviewed PR, acceptance evidence and tag after merge. Dependencies are ordered below; parallel work requires an explicit dependency review.

| Chapter | Deliverable | Acceptance evidence | Requirements |
|---|---|---|---|
| 00 | Project foundation: requirements, roadmap, architecture, stack decisions, feature matrix, standards, AGENTS.md, skills, contribution and progress docs | Human-reviewed foundation PR; open decisions recorded | NFR-06,09,10 |
| 01 | Monorepo, Java 21/Maven Spring Boot and React/TS/Vite skeleton; lock dependencies | Both builds and smoke tests pass | NFR-06,07,08 |
| 02 | Docker Compose profiles, H2 seed, PostgreSQL migrations, Redis/Kafka/Keycloak local configuration | Documented startup/reset; health checks; no committed secrets | NFR-07 |
| 03 | CI baseline: lint, types, unit tests, dependency scanning, PR template | CI run and reports; branch protection verified where supported | NFR-08,09 |
| 04 | Responsive application shell, design tokens, accessible components, theme | Keyboard and responsive smoke tests | FR-01,15; NFR-02 |
| 05 | Keycloak login/logout and OIDC PKCE, authentication transport ADR | Auth flow and expired-session tests | FR-06; NFR-01 |
| 06 | Server role/branch authorization, permission-aware UI | Negative RBAC/ABAC tests including cross-branch access | FR-07; NFR-01 |
| 07 | Product schema, seed, repository, DTO, REST read/write, OpenAPI and error contract | Integration tests and published API contract | FR-02,20 |
| 08 | TanStack Query and typed API client; table and loading/error/empty states | Component tests and API integration | FR-01,03 |
| 09 | Product forms with React Hook Form/Zod, create/edit/delete dialogs, portals | Positive and invalid-input CRUD tests | FR-02,04 |
| 10 | Search/filter/sort/pagination, debounce, URL state, selection and bulk operations | Shareable filters and server-side authorization tests | FR-03,07 |
| 11 | Optimistic UI, version conflicts, unsaved changes and audit trail | Concurrent two-client update and rollback tests | FR-12,14 |
| 12 | KPI dashboard and measured React rendering optimization | Correct branch-scoped aggregates and profiling evidence | FR-05; NFR-03 |
| 13 | Attachment upload/download and safe CSV export | File limits, authorization and formula-injection tests | FR-04 |
| 14 | Async CSV import, cancellation, progress and row error reports | Import success/failure/cancel tests | FR-13 |
| 15 | Kafka events, schema versions, transactional outbox and idempotent consumption | Restart/duplicate tests on persistent profile | FR-19; NFR-04 |
| 16 | Notification persistence, recipients, preferences, history and read-state REST APIs | Recipient isolation and persistence tests | FR-08,09 |
| 17 | Authenticated SSE stream and notification bell, toast, dropdown and unread counts | Two-user end-to-end event-to-bell demonstration | FR-08,09,20 |
| 18 | SSE heartbeat, backoff/jitter, reconciliation, dedupe and cross-tab state | Disconnect, missed event, duplicate, expiry and cleanup tests | FR-10; NFR-04 |
| 19 | WebSocket/STOMP chat and room authorization | Two-user chat and unauthorized subscription/message tests | FR-11,20 |
| 20 | Online/typing/editing presence, reconnect and Redis-backed fan-out | Multi-instance presence expiry and reconnect tests | FR-11,12,19 |
| 21 | User preferences, localization, global search, shortcuts, tab logout | Preference persistence and keyboard tests | FR-06,15 |
| 22 | Offline recovery, error boundaries, lazy loading/Suspense and code splitting | Failure recovery and bundle-size evidence | FR-16; NFR-03,04 |
| 23 | Large table virtualization and notification infinite scroll | Measured large-data rendering and paginated history | FR-03,08; NFR-03 |
| 24 | Feature flags and isolated production simulation drawer | Demo-only access and reset; fault scenarios verified | FR-17,18 |
| 25 | Security hardening, threat model, secure headers, CSP, rate limits, CORS/CSRF | Negative security tests, dependency/SAST and ZAP report | NFR-01 |
| 26 | Observability: health/readiness, redacted logs, traces, metrics, dashboards | Correlation across HTTP/events and sample troubleshooting | NFR-05 |
| 27 | Robot Framework API acceptance suite (RequestsLibrary) | Reports for auth, CRUD, errors and authorization | NFR-08; FR-02,06,07 |
| 28 | Robot Browser Library UI suite (Playwright-backed) | Reports for CRUD, notification bell, two-user chat, concurrency and resilience | NFR-08; FR-08,10,11,12,13,16 |
| 29 | k6 load tests, accessibility review and restart/recovery drills | Measured results, limitations, remediation and runbooks | NFR-02,03,04,08 |
| 30 | CI release gates, Robot report artifacts, demo packaging, handbook and portfolio | Reproducible release, rollback guide, verified feature matrix and human approval | NFR-06,07,09,10 |

## Milestones
- M0: Foundation (00).
- M1: Runnable platform (01–03).
- M2: Secure CRUD and core React patterns (04–12).
- M3: Event-driven processing (13–16).
- M4: Real-time SSE and WebSocket (17–20).
- M5: Advanced UX and resilience (21–24).
- M6: Security, observability and release quality (25–30).

Testing is continuous: chapters add unit, component, integration and acceptance coverage as functionality lands; chapters 27–28 consolidate and expand suites, not postpone testing. Robot Browser is the principal UI acceptance runner; avoid duplicating the same UI cases in standalone Playwright unless justified. Use polling/assertion waits, isolated test data and independent browser contexts for multi-user scenarios, never fixed sleeps as synchronization.

## Workflow
1. Review requirements and relevant ADRs; write chapter scope, design and acceptance checks.
2. Branch from reviewed main (feature/NN-short-name); define AI-agent task boundaries. The explicit foundation dependency exception and ancestor-first stacked merge order are documented in [CONTRIBUTING](../CONTRIBUTING.md); record each parent/base and retarget after its parent merges.
3. Implement a small vertical slice, tests and docs; record decisions and actual evidence.
4. Run relevant checks and submit PR with risk, test evidence, AI assistance and rollback notes.
5. Human review, fix findings, merge after gates pass and tag chapter-NN only after merge; update progress and feature coverage.
6. Do not mark any item complete on the basis of generated code alone.

## Planning assumptions
The roadmap contains 31 chapters including foundation. Sequence is dependency-driven, not a promised calendar schedule. Exact tool versions and transport/security decisions require ADRs. Proposed performance targets are laboratory targets from REQUIREMENTS.md, not measured results. Infrastructure and security gates should be introduced incrementally and tested from the first relevant slice.

Chapter 00.4 [engineering standards](ENGINEERING_STANDARDS.md), [testing strategy](TESTING_STRATEGY.md), [agent instructions](../AGENTS.md) and [progress ledger](PROGRESS.md) define preparation/review rules; their presence does not complete Chapter 00 or implement CI.
