# Technology Stack — Chapter 00.3

Status: proposed architecture, documentation only. No application, infrastructure, application tests or CI are implemented. Documentation validators and their tests exist under [tools/docs](../tools/docs/README.md). Reviewed against official documentation on **2026-12-17**; source compatibility is not a successful build or integration test.

Baseline: [requirements](REQUIREMENTS.md), [roadmap](ROADMAP.md). See [feature coverage](FEATURE_MATRIX.md), [system](architecture/SYSTEM_ARCHITECTURE.md), [security](architecture/SECURITY_ARCHITECTURE.md) and [UI](architecture/UI_DESIGN.md).

## Selection and compatibility

Versions below are candidate families, not installed dependencies or claims of perpetual support. Chapter 01 must select supported patch versions, capture the resolved dependency tree and commit lockfiles; Chapter 02 must pin image versions/digests and prove integration. Recheck upstream support and advisories at those gates. Never use floating `latest` tags in reproducible environments.

Java **21** is a fixed application baseline, not a candidate to replace with the local IDE JDK. [.java-version](../.java-version) and [engineering standards](ENGINEERING_STANDARDS.md) define the project standard; Maven/toolchain/CI/runtime enforcement remains a Chapter 01–02 gate. Machine-specific IDE settings are ignored and preserved.

| Layer | Proposed selection | Compatibility evidence and remaining gate | Requirements / chapters |
|---|---|---|---|
| Browser UI | React 19 + matching React DOM/types; strict TypeScript; Vite | React documents TS/JSX support [S1]. Use the Vite React/TS template; run explicit type checking as well as bundling. Peer dependencies of all UI libraries require a clean install/build. | FR-01–05,15; 01,04,08–12,21 |
| JS runtime/build | Node.js 24 LTS candidate, npm lockfile, current stable Vite | Node 24 is listed as LTS [S16] and meets Vite's 20.19+ / 22.12+ floor [S2]; Robot Browser explicitly supports Node 24 [S14]. Pin patch and verify chosen plugin engines and CI runner. | NFR-06,07; 01,03 |
| UI and state | Tailwind CSS, shadcn/ui, TanStack Query, Zustand, React Hook Form, Zod | Select mutually supported releases with React 19; compatibility is pending package resolution. Query owns server state; Zustand owns transient client state; Context owns theme/locale. shadcn components become maintained source. | FR-01–05,15; 04,08–12,21–23 |
| Backend | Java **21**, Maven wrapper, Spring Boot **4.2 candidate**; MVC, Security resource server, JPA, validation, WebSocket | Official Boot requirements currently identify 4.2.0 as Java 17–27 compatible, with Maven 3.6.3+ and Framework 7.1 [S3]. Java 21 is compatible. Use Boot dependency management [S4], not independently mixed Spring versions. Jakarta APIs; verify OpenAPI tooling and migration tooling against Boot 4 before locking. | FR-02,06,07,20; 01,05–07 |
| Demo data | Boot-managed H2 2.x, in-memory application database | Fast synthetic demo; keep DB alive for process lifetime, reset on backend restart. H2 compatibility modes do not establish PostgreSQL parity [S5]. | NFR-07; 02,07 |
| Persistent data | Supported PostgreSQL major, JDBC driver from Boot BOM; Flyway candidate | Versioned migrations, constraints and decimal prices. Final server/migration-tool versions require PostgreSQL Testcontainers tests. Never infer SQL/locking compatibility from H2 results. | FR-02,08,12–14,19; 02,07,11,15–16 |
| Identity | Supported Keycloak container + compatible `keycloak-js`; Spring Security OAuth2 resource server/JOSE | Standards-based OIDC, not a legacy Keycloak Spring adapter. PKCE public SPA client; Boot uses discovery/JWKS [S6–S8]. Exact server/adapter pair, audience and claim mappers require realm smoke tests. Keycloak runtime is isolated in its image; application Java 21 does not prescribe its container JDK. | FR-06,07; 02,05–06 |
| REST/SSE/WS | OpenAPI REST; fetch streaming SSE; native WebSocket with STOMP client | MVC async SSE fits blocking JPA. STOMP CONNECT bearer header needs an authentication interceptor before authorization [S9]. No browser handshake Authorization-header assumption. Parser/client versions, proxy buffering, expiry and negative security tests remain gates. | FR-08–12,20; 07,16–20 |
| Events | Apache Kafka, Spring for Apache Kafka managed by Boot; KRaft local broker | Transactional DB outbox + idempotent consumers. Broker/client protocol pair must pass restart/retry tests; BOM client version does not certify every broker. Kafka semantics do not provide an atomic PostgreSQL-to-browser transaction [S10]. | FR-09,13,19; 14–18 |
| Ephemeral coordination | Redis + Boot-managed Spring Data Redis/Lettuce | Presence TTLs, scoped cache, cross-instance wake-ups. Pub/Sub is at-most-once [S11]; durable records/reconciliation are required for recoverable notifications. Pin server version after client tests. | FR-10,11,19; 18,20 |
| Environment | Docker Engine/Desktop + Compose v2, Linux containers | Explicit service profiles [S12]; health checks, volumes, environment secrets. Verify amd64/arm64 image availability and developer/CI resource budgets. Compose is local orchestration, not a production hosting decision. | NFR-07; 02,30 |
| Quality | Vitest/React Testing Library; Boot-managed JUnit/Mockito; Spring integration + Testcontainers | PostgreSQL/Keycloak/Kafka/Redis tests against pinned containers; Maven and npm dependency checks. H2 smoke coverage is supplemental. | NFR-08; continuous from 01 |
| Acceptance | Robot Framework on Python 3.12 candidate; RequestsLibrary API + Browser Library UI | RequestsLibrary wraps HTTP requests [S13]; Browser is Playwright-backed and currently requires Python 3.11+ [S14]. Pin Python, Robot, libraries, Node and browser binaries together; verify their current support matrix. Use isolated contexts and condition waits. Raw SSE/WS protocol tests may need reviewed helpers; do not assume RequestsLibrary alone tests streaming. | NFR-08; 27–28 consolidate earlier tests |
| Operations | Actuator, Micrometer Observation/Tracing, OpenTelemetry exporter/collector, Prometheus, Grafana | Boot integrates observability through Micrometer [S15]. Choose one trace instrumentation path to avoid duplicate spans; pin exporter/dashboard images and test propagation. | NFR-05; baseline early, 26 |
| Delivery | GitHub Actions candidate, dependency/SAST/secret scanning, ZAP, k6, artifact reports | Workflows, branch rules and deployment do not exist yet. Pin action SHAs; choose runner/tool versions and hosting before release. | NFR-01–04,08–10; 03,25,29–30 |

## Architecture trade-offs

| Proposed decision | Benefit | Cost / alternative and reconsideration trigger |
|---|---|---|
| Modular monolith with MVC/JPA | One transactional boundary and approachable deployment | Blocking data access and bounded async stream resources; consider reactive only after measured concurrency pressure, not just because SSE exists. |
| SPA with PKCE and memory-only tokens | Demonstrates explicit REST/SSE/STOMP bearer security | XSS can steal tokens; a same-origin BFF can keep tokens server-side but adds session/CSRF infrastructure. Transport ADR/security review due in 05. |
| H2 demo plus PostgreSQL persistent profile | Small demo footprint plus realistic durability tests | Two dialects/migration paths; PostgreSQL is authoritative for persistent acceptance. |
| Three browser transports | REST for commands, SSE for one-way notifications, WS for chat/presence | More lifecycle code and security tests; avoid sending product writes through WS or chat through SSE. |
| Kafka plus Redis | Durable domain processing separated from cheap ephemeral fan-out | Extra operational burden for a small domain, justified by learning goals; introduce at 15/20, not in the initial CRUD slice. |
| Polling transactional outbox candidate | No DB/Kafka dual-write loss; easier initial operations than CDC | Duplicate publication and polling lag; evaluate CDC only if measured throughput warrants it. |

## Lock and acceptance gates

- Chapter 01: pin frontend packages/toolchains and Boot parent/wrapper; clean Java 21 and Node builds, strict types and unit smoke reports. Verify UI peer dependencies and OpenAPI integration rather than disabling compatibility warnings.
- Chapter 02: pin Compose services; H2 reset and PostgreSQL migration/restart tests; realm issuer reachable from browser and backend, discovery and JWKS successful. Record client/server versions and platform architecture.
- Chapters 05–06/17–20: positive and negative auth tests, key rotation, stream expiry and cross-instance recovery. Protocol interoperability is not security acceptance.
- Chapters 03/25–30: reproducible CI with reports, scans, measured load/accessibility/recovery findings, human review and rollback evidence. No performance, support, deployment or security certification is asserted by this document.

## Official references

Checked 2026-12-17. Moving documentation must be rechecked when versions are locked.

- [S1 React TypeScript](https://react.dev/learn/typescript)
- [S2 Vite prerequisites](https://vite.dev/guide/)
- [S3 Spring Boot system requirements](https://docs.spring.io/spring-boot/system-requirements.html)
- [S4 Boot managed coordinates](https://docs.spring.io/spring-boot/appendix/dependency-versions/coordinates.html)
- [S5 H2 features and compatibility](https://h2database.com/html/features.html)
- [S6 Keycloak JavaScript adapter](https://www.keycloak.org/securing-apps/javascript-adapter)
- [S7 Keycloak OIDC endpoints](https://www.keycloak.org/securing-apps/oidc-layers)
- [S8 Spring Security servlet JWT resource server](https://docs.spring.io/spring-security/reference/servlet/oauth2/resource-server/jwt.html)
- [S9 Spring STOMP token authentication](https://docs.spring.io/spring-framework/reference/web/websocket/stomp/authentication-token-based.html)
- [S10 Kafka delivery design](https://kafka.apache.org/41/design/design/)
- [S11 Redis Pub/Sub semantics](https://redis.io/docs/latest/develop/pubsub/)
- [S12 Docker Compose profiles](https://docs.docker.com/compose/how-tos/profiles/)
- [S13 Robot RequestsLibrary](https://marketsquare.github.io/robotframework-requests/)
- [S14 Robot Browser installation and support](https://github.com/MarketSquare/robotframework-browser)
- [S15 Boot observability](https://docs.spring.io/spring-boot/reference/actuator/observability.html)
- [S16 Node.js release status](https://nodejs.org/en/about/previous-releases)

## Chapter 00.3 documentation acceptance

The design set must cover every FR-01–20 and NFR-01–10, link to the owning design and future acceptance evidence, and explicitly label all runtime capabilities as planned. Official source review verifies documented prerequisites and protocol behavior only; no application dependency installation, build, container interoperability or runtime test has been performed. Preserve the existing requirements and roadmap as the baseline. Chapter completion still requires the review/merge gates in the roadmap; this working-tree deliverable does not satisfy those gates.
