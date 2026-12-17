# React Production Lab

**One Page. One Domain. Real-world Engineering.**

**AI-assisted. Human-designed. Engineering-driven.**

A portfolio reference project exploring production-oriented React and Java engineering
through one authenticated product-management workspace. The objective is to demonstrate
clear architecture, secure boundaries, recoverable workflows and evidence-based delivery
in a deliberately small domain.

**Current status:** Chapter 00 foundation accepted and merged; Chapter 01 is planned.
Architecture, engineering standards,
14 agent workflows and documentation validators exist. All application capabilities below
are **planned**; there is no runnable application, application CI or deployment yet.
[Progress and acceptance evidence](docs/PROGRESS.md) distinguish local validation from
review, merge and chapter completion.

## Scope and planned capabilities

- Product CRUD, validated forms, advanced tables, scoped KPIs, files and asynchronous CSV import.
- Keycloak sign-in with role and branch authorization, optimistic concurrency and audit trails.
- Notification Center with history, unread state, toasts and recoverable SSE updates.
- Authorized chat, typing and online/editing presence over WebSocket/STOMP.
- Thai/English preferences, accessible responsive UI, offline recovery and isolated demo faults.
- Durable event processing, reproducible environments, observability and incremental quality gates.

One modular monolith and one workspace keep attention on engineering trade-offs. ERP,
payments, real customer data and production certification are outside scope. See the
[20 functional and 10 nonfunctional requirements](docs/REQUIREMENTS.md) and
[feature matrix](docs/FEATURE_MATRIX.md) for acceptance criteria.

## Technology direction

| Area | Planned technology |
|---|---|
| Frontend | React, strict TypeScript, Vite, Tailwind CSS, shadcn/ui |
| State and forms | TanStack Query, Zustand, Context, React Hook Form, Zod |
| Backend | Java **21**, Maven, Spring Boot MVC, Spring Security, JPA |
| Data and identity | H2 demo profile, PostgreSQL persistent profile, Keycloak OIDC |
| Real-time and events | REST, authenticated SSE, WebSocket/STOMP, Kafka outbox, Redis |
| Environment and operations | Docker Compose, Micrometer/OpenTelemetry, Prometheus, Grafana |
| Quality and delivery | Vitest/RTL, JUnit/Mockito, Testcontainers, Robot Framework, k6, ZAP; CI/CD planned |

Java 21 is the fixed application baseline. React/Boot release families and other versions
in the [technology stack](docs/TECH_STACK.md) remain candidates until their owning chapters
select, lock and build them. Documentation-tool dependencies are separately pinned today.

## Planned architecture

Every application component in this diagram is planned.

```mermaid
flowchart LR
    UI[React and TypeScript workspace] -->|Code and PKCE| KC[Keycloak]
    UI -->|REST and authenticated SSE| API[Spring Boot modular monolith]
    UI <-->|WebSocket and STOMP| API
    API -->|OIDC Discovery and JWKS| KC
    API --> DB[(H2 demo or PostgreSQL persistent)]
    API -->|Transactional outbox relay| K[Kafka]
    K -->|Idempotent consumers| API
    API <-->|Cache, presence TTL, wake-up hints| R[Redis]
    API -.-> O[Redacted logs, traces and metrics]
```

| Transport | Responsibility |
|---|---|
| REST | Commands and queries: products, jobs, files, notification history/read state and preferences |
| SSE | One-way recipient notifications and job progress; heartbeat, cursor recovery and REST reconciliation |
| WebSocket/STOMP | Bidirectional authorized chat and ephemeral presence; reconnect and TTL cleanup |

PostgreSQL is authoritative for persistent acceptance; H2 resets on backend restart.
Kafka processing is at least once: outbox and consumer idempotency protect logical effects.
Redis wake-ups are lossy hints, with durable history and reconciliation for recovery.
[System architecture and trade-offs](docs/architecture/SYSTEM_ARCHITECTURE.md) describe the boundaries.

## Security design

Keycloak code + PKCE authenticates the browser. Spring Boot independently obtains trusted
OIDC Discovery/JWKS metadata and validates JWT signature, issuer, audience and time claims.
Server policy combines **RBAC and ABAC**: roles plus current branch, recipient and room scope.

Planned SSE authenticates before streaming, checks recipient visibility and closes at token
expiry. STOMP authenticates CONNECT, authorizes every SEND/SUBSCRIBE and protects existing
subscribers on outbound delivery and revocation. Tokens never belong in URLs or persistent
browser storage. Bearer/BFF transport, CSRF integration and policy freshness remain explicit
ADR gates. See [security architecture](docs/architecture/SECURITY_ARCHITECTURE.md) and
[security reporting policy](SECURITY.md); these are design controls, not tested assurances.

## Engineering and testing

Clean Code, SOLID and feature/module ownership guide focused changes. Typed contracts,
service transactions, optimistic locking, bounded retries and deterministic resource cleanup
make failure behavior explicit. ADRs capture material trade-offs; commits, PRs and human
review connect changes to requirements.

Testing grows with implementation: unit/component tests, PostgreSQL and protocol integration,
Robot RequestsLibrary API and Browser Library UI acceptance, followed by security,
accessibility, load and recovery evidence. Documentation checks and their adversarial tests
run locally today. Application tests, runtime measurements and automated CI gates are planned.
[Engineering standards](docs/ENGINEERING_STANDARDS.md) and [testing strategy](docs/TESTING_STRATEGY.md)
define the detailed acceptance expectations.

## AI-assisted development

Humans own scope, design/security acceptance and merges. Agents inspect context, choose one
primary skill plus necessary supports, execute bounded workflows, verify actual results and
report limitations. [AGENTS.md](AGENTS.md) governs authorization and manual skill loading;
[the skill guide](docs/AGENT_SKILLS.md) explains composition and progressive disclosure.

| Area | Reusable skills |
|---|---|
| Application | [react-development](.agents/skills/react-development/SKILL.md), [spring-boot-development](.agents/skills/spring-boot-development/SKILL.md), [database-design](.agents/skills/database-design/SKILL.md) |
| Design and review | [system-design](.agents/skills/system-design/SKILL.md), [code-review](.agents/skills/code-review/SKILL.md), [security-review](.agents/skills/security-review/SKILL.md) |
| Real-time and events | [sse-development](.agents/skills/sse-development/SKILL.md), [websocket-development](.agents/skills/websocket-development/SKILL.md), [event-driven-architecture](.agents/skills/event-driven-architecture/SKILL.md) |
| Quality and delivery | [robot-framework](.agents/skills/robot-framework/SKILL.md), [docker-infrastructure](.agents/skills/docker-infrastructure/SKILL.md), [ci-release](.agents/skills/ci-release/SKILL.md), [observability-performance](.agents/skills/observability-performance/SKILL.md), [documentation](.agents/skills/documentation/SKILL.md) |

## Repository and roadmap

Existing: `docs/` designs and evidence; `.agents/skills/` workflows and templates;
`tools/docs/` validators; `.github/pull_request_template.md`; root governance documents.
Planned in owning chapters: `frontend/`, `backend/`, `infrastructure/`, `tests/` and
`.github/workflows/`. Their absence is intentional at the foundation stage.

The [31-chapter roadmap](docs/ROADMAP.md) progresses through runnable platform (01–03),
secure CRUD (04–12), asynchronous processing (13–16), real-time collaboration (17–20),
resilient UX (21–24) and operational/release quality (25–30). Chapter 00 final review is
accepted and integrated through [PR #1](https://github.com/chiwa/react-production-lab/pull/1);
completion evidence and the final `chapter-00` checkpoint follow the release gates. The
[foundation review and PR plan](docs/FOUNDATION_REVIEW.md) and
[Chapter 01 preparation](docs/CHAPTER_01_PLAN.md) define the immediate handoff.

## Documentation index

| Topic | Documents |
|---|---|
| Scope and delivery | [Requirements](docs/REQUIREMENTS.md), [roadmap](docs/ROADMAP.md), [feature matrix](docs/FEATURE_MATRIX.md), [progress](docs/PROGRESS.md) |
| Architecture | [Stack](docs/TECH_STACK.md), [system](docs/architecture/SYSTEM_ARCHITECTURE.md), [security](docs/architecture/SECURITY_ARCHITECTURE.md), [UI design](docs/architecture/UI_DESIGN.md) |
| Working agreements | [Standards](docs/ENGINEERING_STANDARDS.md), [testing](docs/TESTING_STRATEGY.md), [contributing](CONTRIBUTING.md), [security policy](SECURITY.md), [agent skills](docs/AGENT_SKILLS.md) |

## Getting started

There is no application startup command yet. Begin with the requirements and architecture,
then follow [documentation tooling setup](tools/docs/README.md) to run the existing checks.
[Chapter 01](docs/CHAPTER_01_PLAN.md) will introduce locked React/TypeScript and Java 21
builds with smoke tests; infrastructure follows in Chapter 02. No service installation or
runtime verification is implied by cloning this foundation.
