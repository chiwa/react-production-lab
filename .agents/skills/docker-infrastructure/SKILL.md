---
name: docker-infrastructure
description: Design or review Compose profiles, pinned containers, local networking, secrets and reproducible startup/reset behavior.
---

# Docker Infrastructure

## Responsibilities

Provide local/demo infrastructure within scope; loading this skill does not authorize production provisioning or destructive volume resets.

## Applicable standards

Read [AGENTS](../../../AGENTS.md), [engineering standards](../../../docs/ENGINEERING_STANDARDS.md), and [stack](../../../docs/TECH_STACK.md), [system architecture](../../../docs/architecture/SYSTEM_ARCHITECTURE.md), [security architecture](../../../docs/architecture/SECURITY_ARCHITECTURE.md), [testing strategy](../../../docs/TESTING_STRATEGY.md). Trace NFR-01,04–09; FR-06,19 as applicable. Referenced root files such as CONTRIBUTING.md and SECURITY.md resolve from the repository root.

## Implementation guidance

- Pin tools/images/digests and verify platform/resource budgets. Backend build/runtime use Java 21; vendor Keycloak/Kafka images retain their own supported runtime.
- Separate H2 demo/PostgreSQL persistent, identity/application credentials and storage. Introduce Kafka/Redis/observability only as owning chapters need them.
- Restrict private-service ports, use least privilege/non-root where supported, and source secrets externally with sanitized tracked templates.
- Define health/readiness/startup dependencies, bounded retries and safe stop/reset instructions. A dependency outage must not cause a liveness restart loop.
- Make canonical issuer reachable with valid TLS from browser/backend; explicitly configure SSE buffering/timeouts and WS upgrades/origins. Persistent volumes survive restart; document reset data loss before an authorized reset.

## Prohibited practices

No floating latest tags, committed credentials, unnecessary public service exposure, issuer bypass, Java 25 application image, unauthorized deployment or volume cleanup, or production demo faults.

## Review checklist

- Do config/startup checks prove profile isolation and service reachability without printing resolved secrets?
- Are health dependencies, runtime pins, restart/reset consequences and proxy transport settings explicit?

## Acceptance criteria

When infrastructure exists, validate Compose safely and demonstrate pinned startup/health, persistent restart and documented authorized reset. Record platform/results. Chapter 00 reviews the design only; do not launch services solely because the skill is loaded. Execute only work authorized by the user's task. Foundation documentation does not imply application implementation or deployment permission.
