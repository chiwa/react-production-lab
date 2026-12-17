# React Production Lab

**One Page. One Domain. Real-world Engineering.**

AI-assisted. Human-designed. Engineering-driven.

A production-oriented React and Java/Spring Boot reference application using Product Management as a deliberately small business domain. The goal is to demonstrate engineering judgment, not merely generated code.

## Planned stack
React, TypeScript, Vite, Tailwind CSS, shadcn/ui, TanStack Query, Zustand, React Hook Form, Zod; Java 21, Spring Boot, H2 demo data, PostgreSQL persistent profile, Keycloak OIDC, Kafka, Redis, Docker Compose.

## Communication
- REST: product CRUD and notification history/read state.
- SSE: notification bell, unread count, toast and background-job progress.
- WebSocket: chat, online presence and editing presence.

## Status
Initial repository bootstrap. Application features are planned, not implemented or verified yet. See the foundation pull request for requirements, roadmap and engineering standards.

## Foundation documentation

Java **21** is the application standard, recorded in [.java-version](.java-version); build/toolchain enforcement is planned for Chapter 01. Local IDE files are ignored and do not set the project baseline.

- [Requirements](docs/REQUIREMENTS.md), [roadmap](docs/ROADMAP.md) and [feature matrix](docs/FEATURE_MATRIX.md).
- [Technology stack](docs/TECH_STACK.md), [system](docs/architecture/SYSTEM_ARCHITECTURE.md), [security](docs/architecture/SECURITY_ARCHITECTURE.md) and [UI design](docs/architecture/UI_DESIGN.md).
- [Engineering standards](docs/ENGINEERING_STANDARDS.md), [testing strategy](docs/TESTING_STRATEGY.md) and [progress/evidence](docs/PROGRESS.md).
- [Contributing and stacked merge order](CONTRIBUTING.md), [security policy](SECURITY.md) and [agent instructions/skills](AGENTS.md).

Chapter 00.3/00.4 documents are authored proposals pending human review and merge. Standards and skill files do not imply implemented application features, tests or CI.

Chapter 00.4.1 adds [fourteen actionable agent workflows](docs/AGENT_SKILLS.md) and
[documentation validation tooling](tools/docs/README.md). Its tooling tests validate
documents/skills only; application features and application CI remain planned.
