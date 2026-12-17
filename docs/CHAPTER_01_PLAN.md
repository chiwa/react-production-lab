# Chapter 01 — Implementation Preparation

Status: recommended scope, no scaffold or application command has been executed.
Owner: [roadmap Chapter 01](ROADMAP.md), NFR-06–08; later FR capabilities remain planned.
Use [foundation acceptance](FOUNDATION_REVIEW.md), [stack](TECH_STACK.md),
[standards](ENGINEERING_STANDARDS.md) and [testing strategy](TESTING_STRATEGY.md) as constraints.

## Ready to start when

- Human foundation acceptance and the reviewed merge into main are recorded; `chapter-00`
  is created only after its separately approved tag gate. Branch Chapter 01 from that main.
- The implementation task is explicitly authorized and AGENTS' phase guard is deliberately
  updated for Chapter 01. Foundation review itself does not authorize scaffolding.
- Select and document compatible application dependency/toolchain versions before their
  first build; retain Java **21** and the approved modular-monolith/feature boundaries.
- Confirm a Java 21 installation and Maven's effective JDK independently of ignored IDE
  settings. Vendor/patch choices need evidence; `.java-version` alone does not enforce them.

## Ordered implementation scope

| Step | Proposed deliverable | Observable acceptance |
|---|---|---|
| 1. Monorepo layout | `frontend/`, `backend/`, existing `docs/` and `.agents/skills/`; document future `infrastructure/`, `tests/robot/` and workflows without empty placeholder directories | Root guide identifies each build and source owner; no service split or speculative workspace framework |
| 2. Version selection | Pin supported Node/npm, React/DOM/types, TypeScript/Vite; Java 21 vendor/patch, Maven wrapper and supported Boot parent | Official requirements/advisories rechecked at selection time; compatible peers resolve without suppressed errors; chosen releases and rationale recorded |
| 3. Frontend minimum | React/strict TypeScript/Vite entrypoint, minimal render and feature/shared boundary conventions | Locked clean install, explicit type check, production build and meaningful component smoke pass; no product or auth UI claimed |
| 4. Backend minimum | Java 21/Maven wrapper, Boot application entrypoint, minimal configuration and test foundations | Compiler release/toolchain/enforcer align to 21; effective Maven JDK checked; wrapper verifies and context smoke passes without requiring later external services |
| 5. Reproducibility | Frontend package lock; Boot BOM/parent, pinned direct extras/plugins and wrapper distribution/checksum; setup instructions | Second clean build resolves the declared graph; npm lock is unchanged; Maven dependency tree/effective configuration retained as redacted evidence |
| 6. Initial tests and handoff | Vitest/RTL basic rendering, JUnit backend startup/domain-independent smoke; build/setup troubleshooting | Both checks fail meaningfully for broken startup/rendering; commands, versions, environment and outcomes entered in progress; no invented coverage percentage |

Frontend state libraries, form components and OpenAPI/migration integrations should be
introduced when needed by the roadmap, with compatibility checked against the selected
React/Boot release. Candidate families in the stack are inputs to selection, not approval
of an exact release. No independent mixing of Spring dependencies outside the BOM.
Maven has no npm-style lockfile: use explicit versions/BOM/wrapper, checksum policy and
resolved-tree evidence rather than claiming a nonexistent Maven lock.

## Build and test verification plan

Derive exact scripts from the new manifests once they exist. Expected command forms are
**future**, not commands available in this foundation:

| Working directory | Proposed command family after initialization | Required result |
|---|---|---|
| `frontend/` | `npm ci`; explicit type-check script; build and unit/component scripts declared in package.json | Clean lockfile install, no type/peer errors, built assets and smoke results |
| `backend/` | `java -version`; `./mvnw -version`; `./mvnw verify`; dependency tree/effective POM inspection | Application and test execution use Java 21; successful compile/package and actual smoke reports |
| Repository root | Existing documentation validator and unit suite | New links/status/phase guidance remain valid alongside all 14 skills |

Choose meaningful minimal smoke assertions; do not introduce contract, business or runtime
claims without implementation. Generated artifacts/reports stay ignored. The first slice
must be buildable without Kafka, Redis, Keycloak or PostgreSQL; their configuration and
container interoperability belong to Chapter 02 and later owning chapters.

## Scope boundaries and decisions

Chapter 02 owns Compose, runtime images, H2 seed/reset, PostgreSQL migrations and local
identity/broker configuration; Chapter 03 owns application CI enforcement. Chapters 04–07
own the usable shell, login, policy and product API. Robot runners/browser binaries and
noninteractive identity provisioning are selected before their first acceptance slice;
27–28 consolidate coverage rather than defer all testing. Do not add them merely to make
Chapter 01 appear complete.

Before Chapter 01 acceptance resolve the versions, minimal build layout/package-manager
usage and smoke runner configuration above. Auth transport/CSRF, revocation, retention,
outbox strategy and hosting ADRs remain with their existing roadmap owners. Material
choices use `docs/architecture/adr/NNNN-short-name.md` and the
[ADR template](../.agents/skills/system-design/assets/adr-template.md), with genuine evidence
and explicit approval status. Do not freeze them during foundation release preparation.

Definition of Done: both clean builds and meaningful smoke tests pass on selected Java 21
and Node toolchains, dependency choices and setup are reproducible, docs/progress are
updated, required human review and merge/tag gates are satisfied. Until then Chapter 01
is planned. This plan supports NFR-06 maintainability, NFR-07 reproducibility and NFR-08 quality.
