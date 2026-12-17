# Feature Matrix — Chapter 00.3

Status: design proposal, documentation only. **Every runtime capability below is planned; none is implemented or runtime-verified.** Requirements/roadmap and the five Chapter 00.3 documents describe a target architecture. Chapter 00.4 adds authored standards and skills; see [engineering standards](ENGINEERING_STANDARDS.md), [testing strategy](TESTING_STRATEGY.md) and [progress](PROGRESS.md). No application directories, application dependency manifests, application test reports or workflows exist at this review. Chapter 00.4.1 adds [documentation-only validators and tooling dependencies](../tools/docs/README.md), not application implementation.

This matrix refines [Master Requirements](REQUIREMENTS.md) and preserves the chapter ownership in [Roadmap](ROADMAP.md). Acceptance statements below are future checks, not reported results. Design references: [Stack](TECH_STACK.md), [System](architecture/SYSTEM_ARCHITECTURE.md), [Security](architecture/SECURITY_ARCHITECTURE.md), [UI](architecture/UI_DESIGN.md).

## Functional traceability

| Requirement | Planned capability / design owner | Delivery chapters | Required acceptance evidence |
|---|---|---|---|
| FR-01 | Responsive shell, KPIs, products, bell, chat and connectivity — UI | 04,08 | Robot Browser keyboard/mobile flows and loading/error screenshots. |
| FR-02 | Validated REST product CRUD — System, Security | 07,09 | JUnit/PostgreSQL integration + Robot API CRUD; unique SKU and negative price/stock rejection. |
| FR-03 | Server table, URL filters, bulk actions, preferences, virtualization — UI, System | 08,10,23 | Share/reload URL, pagination/sort/search correctness, bulk permission denial and measured large-table behavior. |
| FR-04 | Forms, unsaved changes, CSV and authorized files — UI, Security, System | 09,13 | Invalid form and leave-warning flows; denied downloads, size/type limits and spreadsheet formula tests. |
| FR-05 | Authorized KPI aggregation and refresh — System, UI | 12 | Two branch identities see correct totals after mutation/event; profiling report. |
| FR-06 | OIDC PKCE, token/idle lifecycle and tab logout — Security, UI | 05,21 | Login/logout, failed refresh, expiry, idle policy, blocked silent SSO and multi-tab cleanup tests. |
| FR-07 | Role AND branch policy on REST, bulk and streams — Security | 06,10,17,19–20 | Admin/Manager/Viewer positive and negative cases, cross-branch queries/IDs, room and subscription denial. |
| FR-08 | Notification bell, history/read/delete/preferences — UI, System | 16–17,23 | Two-user bell/dropdown/toast, unread/history pagination, individual/all read, delete and preference persistence. |
| FR-09 | Durable recipient-filtered product/stock/job/system events — System | 14–17 | Persist-before-stream assertion and duplicate consumption; one logical unread entry per intended recipient. |
| FR-10 | SSE heartbeat/retry/cursor/reconcile/expiry/tab recovery — System, Security, UI | 18 | Split-chunk parsing, disconnect/gap/duplicate/expiry, bounded retry and unmount cleanup tests. |
| FR-11 | STOMP chat, typing, online/editing presence — System, Security, UI | 19–20 | Two-user chat, unauthorized SEND/SUBSCRIBE, policy revocation, reconnect and TTL expiry across instances. |
| FR-12 | Version conflict and rollback; advisory editing presence — System, UI | 11,20 | Two clients update one version; loser receives 409 and can refresh/retry; no silent overwrite. |
| FR-13 | Asynchronous import, row results and cancellation — System, UI | 14 | Success/failure/cancel cases; committed rows and rejected rows reported; terminal notification durable. |
| FR-14 | Restricted, redacted actor/action/resource audit — Security, System | 11 | Mutation audit transaction and access denial; correlation and redaction assertions. |
| FR-15 | Theme, Thai/English, search, shortcuts and preferences — UI | 04,21 | Preference persistence, translated labels/numbers, keyboard flows and focus checks. |
| FR-16 | Offline detection, safe retry, explicit recovery — UI, System | 22 | Offline/server-error distinction, reconnect refetch and no silent sensitive mutation queue. |
| FR-17 | Demo feature flags with server enforcement — Security, UI | 24 | Toggle changes presentation; forged API call still denied by policy. |
| FR-18 | Authorized, resettable demo simulation controls — Security, UI | 24 | Delay, 500/403, expiry, disconnects, duplicate, conflict, low stock and job failure; absent in production profile. |
| FR-19 | Kafka/outbox/idempotency and Redis multi-instance coordination — System, Stack | 15,20 | PostgreSQL restart, relay crash/duplicates, consumer retry and Redis outage/fan-out reconciliation. |
| FR-20 | OpenAPI, errors, events, SSE and WS contracts — System, Security | 07,17,19 | Versioned schema/contract checks; cursor rules, expiry/errors and forbidden destinations tested. |

## Nonfunctional traceability

| Requirement | Planned approach / design owner | Delivery chapters | Required acceptance evidence |
|---|---|---|---|
| NFR-01 | Threat model, JWT/RBAC/ABAC, origin/CSRF/CSP, quotas and secrets — Security | 05–06,25; incremental | Negative auth matrix, rotation/expiry tests, dependency/SAST/secret and ZAP reports with remediations. |
| NFR-02 | WCAG 2.2 AA target — UI | 04 onward,29 | Automated findings plus manual keyboard/screen reader, contrast, focus, zoom and mobile checks. |
| NFR-03 | Lab latency/rendering targets — System, UI | 12,22–23,29 | k6 at 20 synthetic users: proposed p95 read ≤500 ms, write ≤1 s, notification ≤2 s; hardware/data/method recorded. |
| NFR-04 | Timeouts/backpressure/outbox/idempotency/recovery — System | 11,15,18,20,22,29 | Persistent restart, missed-event, overload/slow-client and retry-budget drills with observed outcomes. |
| NFR-05 | Redacted logs, Actuator, Micrometer/OTel, Prometheus/Grafana — Stack, System | Early baseline,26 | One correlated HTTP-to-event trace, dashboards, protected health/metrics and tested alert/runbook example. |
| NFR-06 | Typed modular boundaries, pinned dependencies, ADRs/docs/review — Stack, System, UI | 00–01; continuous,30 | Clean build/types/lint, lockfiles/BOM, reviewed ADRs and up-to-date matrix linking real evidence. |
| NFR-07 | H2 demo/PostgreSQL persistent Compose profiles — Stack, System | 01–02,30 | New-machine startup/reset, migration/restart, image/tool pins and synthetic identity setup instructions. |
| NFR-08 | Vitest/RTL, JUnit/Mockito, Testcontainers, Robot, k6/ZAP — Stack | Continuous; 27–29 consolidate | Genuine CI reports for API/UI/integration/security/load; isolated data and separate multi-user contexts. |
| NFR-09 | Chapter branch/PR, required gates, review, tags/rollback — System | 03,30; each chapter | CI run + human review, main protection where supported, tag after merge and release/rollback drill. |
| NFR-10 | Human-approved design/security, agent rules, honest evidence — Stack | 00; continuous | AGENTS.md/scoped skills authored in 00.4; human approval and runtime governance evidence pending. AI disclosure/gaps required; no fabricated pass/approval claims. |

## React engineering coverage

All entries are planned. [UI design](architecture/UI_DESIGN.md) assigns state ownership and lifecycle boundaries; patterns must serve a measured or functional need.

| Pattern | Intended example | Chapters / verification |
|---|---|---|
| Hooks/custom hooks | Auth, notifications and collaboration lifecycle | 05,17–20; cleanup and reconnect tests |
| Context and Zustand | Theme/locale context; panel/selection state store | 04,08,21; scoped rerender and reset checks |
| TanStack Query | Server-owned products, KPIs, history/read count | 08,12,16–18; invalidation, rollback and identity isolation |
| React Hook Form + Zod | Product/import forms; server validation still authoritative | 09,14; field and API error tests |
| Composition and portals | Table toolbar, product dialog, bell and drawers | 04,09,17; focus/keyboard tests |
| URL state | Search, filters, sort and page | 10; share/reload/back-navigation tests |
| Error boundaries and lazy/Suspense | Isolate optional collaboration panel and load on demand | 22; render/chunk failure recovery |
| Measured memoization and virtualization | Large product tables | 12,23; profiling evidence, keyboard and scroll checks |
| Infinite scroll | Notification history with explicit load-more alternative | 23; cursor/dedupe/focus tests |
| Responsive design, accessibility, i18n | One workspace across viewport, theme and Thai/English | 04,21,29; automated + manual review |

## Status and documentation acceptance

- Planned: specified behavior without application evidence. Implemented: code exists and is linked. Verified: acceptance evidence exists for the relevant profile/version. Chapter complete additionally requires the roadmap's reviewed merge and progress/tag gates. These statuses must not be conflated.
- Every FR/NFR above has a design owner, chapter and observable acceptance check. Preserve the full baseline criteria when writing detailed test cases; these summaries do not waive requirements.
- Before updating any runtime status, add implementation paths, test/report links, environment and date. Until then all rows remain planned, including CI, observability and automation.
- Chapter 00.3 review must find all five documents, valid relative links, coherent Mermaid source, explicit backend discovery/JWKS traffic, SSE authentication, WS message policy and recorded open decisions. Documentation checks do not establish runtime correctness or human approval.

## Chapter 00.3 documentation review evidence — 2026-12-17

Historical evidence for the pre-publication 00.3 review snapshot; subsequent 00.4 edits, commit boundaries and checks are recorded in [PROGRESS](PROGRESS.md). Statements about uncommitted or unchanged files below refer to that earlier snapshot, not the published branches.

- All relative Markdown links in the five new files resolve; fenced blocks are balanced and each FR-01–20 / NFR-01–10 traceability row occurs exactly once.
- All six diagrams passed Mermaid 11.17.2 syntax parsing using temporary validation tools outside the repository. This is a syntax check, not a visual rendering review or runtime test.
- Official compatibility sources were inspected; full application dependency resolution and interoperability remain unverified. No application build, Robot suite, load test or security scan has run.
- README, requirements and roadmap remain byte-identical to the existing foundation branch. Initial checkout was `main` at `8a8a6ed`; requirements/roadmap were found on `origin/feature/00-project-foundation` at `aa7a6a9`. Work continues on `feature/00.3-architecture-design`, based on that unmerged foundation. Review depends on the foundation baseline; main has not been merged or changed.
- Existing untracked `.idea/` files are preserved. The five requested documents are uncommitted working-tree additions. Documentation was AI-assisted; human architecture/security approval and the rest of Chapter 00 remain pending.
