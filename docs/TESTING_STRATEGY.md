# Testing Strategy — Chapter 00.4

Status: planned test strategy; no application test suites, test scripts, CI runs, coverage results, security scans or load measurements exist. Documentation validation is distinct from application verification. Baseline: [requirements](REQUIREMENTS.md), [feature matrix](FEATURE_MATRIX.md), [engineering standards](ENGINEERING_STANDARDS.md), [system](architecture/SYSTEM_ARCHITECTURE.md), [security](architecture/SECURITY_ARCHITECTURE.md), [UI](architecture/UI_DESIGN.md) and [roadmap](ROADMAP.md).

## Layers and evidence

| Layer | Intended tools and boundary | Required observations |
|---|---|---|
| Unit/domain | JUnit/Mockito; Vitest for pure UI/client logic | Business invariants, validation, policy decisions, event/version handling; no mocks that merely assert implementation calls |
| Component | React Testing Library/Vitest | Observable forms/table/dialog states, keyboard/focus, server-error feedback, hook cleanup and cache identity isolation |
| Integration | Spring Boot + Testcontainers | PostgreSQL constraints/migrations/transactions/concurrency; Keycloak discovery/JWKS/JWT policy; Kafka outbox/idempotency; Redis fan-out/TTL; real transport serialization |
| Contract/protocol | OpenAPI/schema checks and reviewed SSE/STOMP helpers | DTO/errors, supported event versions, split stream parsing, replay/cursor, CONNECT/SEND/SUBSCRIBE/expiry and quota behavior |
| API acceptance | Robot Framework RequestsLibrary | Authenticated CRUD, field errors, role/branch restrictions, files/jobs/notification REST and persistence |
| UI acceptance | Robot Framework Browser Library (Playwright-backed) | User workflows in real browser contexts, bell/chat across users/tabs, conflict/rollback, localization and reconnect |
| Nonfunctional | k6, ZAP, automated accessibility plus manual review | Lab load/latency, security findings, WCAG target checks, restart/recovery and runbooks |

Choose the lowest layer that demonstrates behavior, then add cross-boundary acceptance for critical journeys. Mock uncontrollable time/network at unit level; use real pinned services to prove integration. H2 demo smoke results cannot prove PostgreSQL migration/locking behavior. Java tests/builds run on Java 21. Lock Python/Robot/libraries, Node/browser binaries, Java/Maven, containers and datasets before claiming reproducibility.

## Scenario traceability

| Requirement IDs | Acceptance examples | Primary evidence |
|---|---|---|
| FR-01,03,05,15; NFR-02–03 | Responsive keyboard shell; filter/sort/page URL reload/back; scoped KPI updates; theme/Thai-English/preferences; empty/error/loading states | Component + Robot Browser, manual accessibility, measured profiling |
| FR-02,04; FR-20 | CRUD, required fields, duplicate SKU, nonnegative amounts/stock, files limits/denied download, safe CSV, error contract | Unit + PostgreSQL/API + Browser form checks |
| FR-06–07; NFR-01 | PKCE login/logout/refresh/idle/tab cleanup; wrong issuer/audience/signature/expiry, missing role, cross-branch IDs/search/count/bulk | Real realm/resource-server integration + Robot API/UI |
| FR-08–10 | Two intended recipients, notification preference filtering, read/delete/count/history, persist before delivery, duplicate/gap/expiry/reconnect | PostgreSQL + parser/transport integration + two-user Robot Browser |
| FR-11,19–20 | CONNECT rejection; forbidden SEND/SUBSCRIBE, stale membership removal, fresh-token reconnect; chat recovery and Redis TTL presence across instances | STOMP integration + two-user Browser and Redis tests |
| FR-12,14 | Two clients use same version; one receives 409 and refresh/retry; audit atomicity, access restriction and redaction | Concurrent PostgreSQL integration + Browser rollback/conflict |
| FR-13 | Import valid/invalid rows, checkpointed progress, cancel after partial commit, terminal success/failure | Job integration + API/Browser acceptance |
| FR-16–18 | Offline vs server error, uncertain write reconciliation, safe reads retry, demo fault controls/flags reset and production denial | Component + API/Browser failure injection |
| FR-19; NFR-04 | Crash after publish/before mark, duplicate consumer, ordering/version handling, DB/broker/Redis outages, persistent restart | PostgreSQL/Kafka/Redis integration and recovery drill |
| NFR-05–10 | Redacted logs/traces, protected health, pinned clean setup, actual CI reports/scans, review/rollback and honest AI disclosure | Operations/check reports + human review and progress links |

Use the [feature matrix](FEATURE_MATRIX.md) for full one-row-per-requirement coverage; these scenarios group checks rather than waive any criteria. Tests should reference requirement IDs through suite tags/test metadata and PR evidence. Each implemented requirement needs linked implementation and passing reports before its status becomes verified.

## Authorization and real-time matrix

Fixtures include Admin, Manager and Viewer; two distinct branches; two notification recipients; member/nonmember rooms; active/revoked assignments. Verify both allowed and denied behavior, including a Viewer write, Manager branch move outside scope, Admin's access to another user's notifications, forged job/file IDs, unauthorized counts, stale open subscription and cross-origin socket. Confirm no private payload is delivered, not just an error displayed afterward.

JWT tests cover tampering, algorithms, issuer/audience, expiry/not-before, unknown `kid`, key rotation, JWKS timeout/cache and identity outage. Verify Boot-to-Keycloak discovery/JWKS reachability with the canonical issuer. Inspect logs/artifacts for redaction without storing raw credentials. Token expiry must close idle SSE/WS on a scheduled deadline; a quiet stream is still a security test. Distinguish token expiry from immediate global logout, whose revocation mechanism remains an ADR.

SSE parser tests split UTF-8 and field lines arbitrarily, cover multiline data/comments/heartbeats, cursor recovery, stale/invalid/other-recipient cursors, unsupported schemas and duplicates. Reconcile history/count after dropped Redis wake-up and process restart. Slow consumers hit bounded limits and reconnect safely; mark-all boundary leaves later notifications unread. Cross-tab hints carry no sensitive data. Verify unmount/logout aborts resources and stops retries.

WS tests send frames before CONNECT, expire tokens while idle, forge sender/destination, send to broker prefixes and subscribe to other rooms/user queues. Verify membership changes evict existing subscriptions and prevent outbound delivery on every instance. Exercise CONNECT CSRF configuration and allowed Origin rather than assuming HTTP settings apply. Typing/editing state expires across tabs/sessions; it never prevents a product write or replaces version checks.

## Robot Framework conventions

Proposed source layout: `tests/robot/api/`, `tests/robot/browser/`, `tests/robot/resources/` and reviewed protocol helpers under `tests/`. These are planned directories, not created suites. Share business keywords for setup/login and domain operations; keep assertions visible at scenario level. Tag by chapter, FR/NFR, layer and smoke/regression intent. Do not require all tests to run serially through one shared mutable account.

RequestsLibrary exercises HTTP contracts with explicit expected status and body assertions, including negative authorization. Obtain tokens through a reviewed test-only identity provisioning/authorization flow; do not weaken the public SPA client or enable password grants globally to simplify tests. The exact noninteractive API fixture auth mechanism must be decided in Chapter 05. Secrets come from environment/CI secrets and must not appear in Robot keyword arguments/logs at visible log levels. Prove redaction with synthetic sentinels before publishing reports.

Browser Library is the principal UI runner; avoid duplicating full acceptance suites in standalone Playwright. Use accessible role/name or stable test selectors, explicit independent contexts for each user and separate pages for tab behavior. Wait for observable readiness, event IDs/counts or terminal job state with bounded assertion/polling waits. No fixed sleeps as synchronization and no rerun-until-green policy. Multi-user tests assert both recipient delivery and nonrecipient isolation, and clean up contexts/connections in teardown even on failure.

RequestsLibrary alone does not demonstrate raw streaming/message behavior. Use lower-level integration tests or narrowly scoped Robot helper libraries for protocol assertions; document why each helper is needed and preserve transport security. Use per-test data names/IDs and authorization-safe cleanup; only local synthetic environments may reset disposable volumes under explicit reset instructions. Never use production identities/data.

## CI execution and reporting

Once introduced, PR gates run deterministic locked installs, lint/format/types, Java 21 unit/build, relevant container integration/contract checks, targeted Robot smoke and dependency/SAST/secret checks. Broader acceptance runs on integration/release stages; k6, ZAP and destructive recovery tests run only against isolated authorized environments. Chapters 03 and 25–30 add/enforce these progressively; no workflow exists today. Test features when they land, not when consolidation chapters arrive.

Record command, commit/working-tree scope, date, environment, tool/image versions, dataset and result. Publish redacted Robot `output.xml`, `log.html`, `report.html`, relevant screenshots/traces, JUnit/coverage and scan/load reports as access-controlled CI artifacts with a defined retention policy. Keep generated output ignored locally. Documentation may commit concise evidence links and conclusions; a report filename is not evidence that a suite ran. Distinguish not-run, failed and passed. A skipped or quarantined flaky test needs an owner, tracked issue, reason and time bound; it never counts as passing coverage. Required-gate waivers need explicit human approval per requirements.

No arbitrary coverage percentage is claimed. Before selecting a threshold, measure baseline and ensure critical branches/policies have meaningful assertions. Tests should fail for the intended regression, be independent and deterministic, and avoid asserting incidental mock call order or implementation-private details.

## Nonfunctional acceptance

The proposed local 20-user targets remain p95 CRUD reads ≤500 ms, mutations ≤1 s and notification latency ≤2 s. Define event latency from committed mutation/event cause to observable intended-recipient UI receipt; report queue/consumer/stream segments too. Document hardware, image versions, warmup/duration, dataset/branch distribution, concurrency and failed requests. Include SSE/WS sessions, quotas and fault behavior; do not discard errors to improve latency results. These are lab targets, not production SLAs.

Accessibility requires automated checks plus manual keyboard/screen-reader, focus, contrast, reduced-motion, mobile and zoom review against the UI target. Security acceptance includes real negative authorization and ZAP findings triage; scans do not replace threat review. Reliability drills restart PostgreSQL/backend/brokers independently, verify durable products/audits/notifications, outbox recovery and missing-event reconciliation; H2 restart intentionally resets demo data. Capture observability evidence and a tested rollback/restore procedure before release.

## Foundation-only validation

For Chapter 00.4, check English status/traceability consistency, relative links, skill YAML metadata and required skill sections, Markdown fences/Mermaid syntax, whitespace, ignore behavior and preservation of existing IDE/docs files. Verify `.java-version` is 21 and all future application build/runtime guidance agrees. Review Git parent/base/merge ordering without mutating refs. Record these results in [progress](PROGRESS.md). Do not run nonexistent build/test commands or mark planned automated gates as implemented.

Chapter 00.4.1 maintains these checks under [tools/docs](../tools/docs/README.md), including
negative fixtures for malformed links/fences/metadata, traceability loss, ignore negation,
Mermaid rejection and exit codes. Tooling unit tests are implemented documentation
automation; the application test layers above remain planned. [Routing exercises](AGENT_SKILLS.md)
are manual instruction dry runs plus structural composition checks, not application tests,
independent model evaluation or proof of automatic skill discovery. Do not equate them.
