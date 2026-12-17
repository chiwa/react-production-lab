---
name: spring-boot-development
description: Implement or diagnose Java 21 Spring Boot REST endpoints, application services, validation, error mapping and resource-server integration. Skip frontend-only changes and schema-only design.
metadata:
  version: "2.0"
---

# Spring Boot Development

## When to use

Use for backend request/service behavior. Do not use as primary for schema-only work, broker pipelines or a standalone security review.

## Composition

Primary for endpoints/services. Add `database-design` for schema/transaction changes, `event-driven-architecture` for outbox consumers, `security-review` for changed trust/policy, or `observability-performance` for instrumentation or measured bottlenecks.

## Minimal context

Inspect controller/service/repository callers, tests, Maven wrapper/POM and resolved Boot dependencies. Read only affected [system boundaries](../../../docs/architecture/SYSTEM_ARCHITECTURE.md) and [Java standards](../../../docs/ENGINEERING_STANDARDS.md#java-21-and-spring-boot). IDs: FR-02,04–07,12–14,19–20; NFR-01,04–08.

## Workflow

1. Define operation DTOs, authorization predicates, transaction scope and negative examples. Trace all entry points, including jobs/messages, to the same service policy.
2. Check effective Java/Maven JDK 21, compiler release/toolchain/enforcer and current Boot BOM. Verify chosen Spring Security, JPA, Kafka, validation, migration and OpenAPI tooling against that selected Boot version; an architecture candidate is not a lock.
3. Use constructor injection and typed validated configuration. Keep controllers focused on transport translation, services on invariants/policy and repositories on bounded scoped persistence. Map DTOs rather than exposing JPA entities.
4. Apply role AND current branch/resource policy before pagination/counts and mutation, checking old/target branch and bulk/job ownership. Coordinate transaction/race requirements with database-design.
5. Implement the API error DTO: code, status, message, optional fieldErrors and correlationId. Map invalid input to 400, invalid/missing auth to 401, forbidden known action to 403, hidden/missing ID to policy-safe 404, stale/unique conflict to 409 and limits to 429. Keep 500 responses safe; do not disguise failures as 200.
6. For bearer integration, configure trusted issuer discovery/JWKS, API audience, algorithm/signature and time validation. Add bounded dependency timeouts, structured redacted errors and Micrometer observations through the selected tracing path; keep remote calls outside DB transactions.

## Decisions and failure handling

When Boot/module compatibility is unresolved, return the dependency conflict and options rather than independently mixing Spring versions. Classify transient dependency failures separately from invalid credentials. Do not disable issuer/audience checks for Docker networking, adopt preview/newer-only APIs, bypass services or allocate unbounded workers.

## Verification

Use actual wrapper/test commands only after discovering them. Verify Java 21 build, safe error/status contract, positive/negative scope checks, transactional rollback and affected PostgreSQL integration. For JWT work, test discovery/JWKS, wrong audience/issuer and expiry with the selected release.

## Output contract

Return endpoint/service changes, DTO/status contract, policy and transaction boundaries, selected Java/Boot evidence, observability changes, checks and unresolved interoperability.

## Acceptance and review

- Responses/status/errors match the frozen contract and unauthorized resources/counts remain hidden.
- Selected Java 21/Boot compatibility, rollback and affected negative cases have genuine build/integration evidence or an explicit pending gate.
