---
name: spring-boot-development
description: Implement or review Java 21 Spring Boot services, REST adapters, validation and resource-server integration.
---

# Spring Boot Development

## Responsibilities

Keep policy, modular service boundaries and transactions explicit within the requested chapter.

## Applicable standards

Read [AGENTS](../../../AGENTS.md), [engineering standards](../../../docs/ENGINEERING_STANDARDS.md), and [stack](../../../docs/TECH_STACK.md), [system architecture](../../../docs/architecture/SYSTEM_ARCHITECTURE.md), [security architecture](../../../docs/architecture/SECURITY_ARCHITECTURE.md), [testing strategy](../../../docs/TESTING_STRATEGY.md). Trace FR-02,04–07,12–14,19–20; NFR-01,04–08 as applicable. Referenced root files such as CONTRIBUTING.md and SECURITY.md resolve from the repository root.

## Implementation guidance

- Verify Java and Maven effective JDK 21; align compiler release, toolchain/enforcer, CI/tests and runtime. Lock wrapper/Boot patch when manifests are in scope and use Boot dependency management.
- Use constructor injection, typed validated configuration and DTO mapping. Controllers translate HTTP; services enforce policy/transactions; repositories perform bounded scoped persistence.
- Apply role AND authoritative branch/resource policy to reads/counts, bulk/jobs and writes, including old/target branch and concurrent policy changes.
- Use resource-server/JOSE with trusted issuer discovery/JWKS, API audience and signature/time validation. Distinguish identity outage from invalid credentials.
- Keep remote calls outside coherent DB transactions. Translate validation, denial, conflict and unexpected errors to the safe documented contract with redacted correlation.

## Prohibited practices

No Java preview/newer-only APIs, unreviewed mixed Spring versions, field injection, public JPA entities, controller-to-repository shortcuts, unbounded threads or issuer/audience bypass.

## Review checklist

- Is Java 21 consistent across application tools/runtime and are dependencies BOM-aligned?
- Do policy/transactions survive non-HTTP entry points, and do tests exercise real PostgreSQL and denied cases?

## Acceptance criteria

Record Java 21 build/unit and affected container integration/contract results when available. Demonstrate scoped allowed/denied behavior, rollback and failure mapping; missing backend tooling remains pending. Execute only work authorized by the user's task. Foundation documentation does not imply application implementation or deployment permission.
