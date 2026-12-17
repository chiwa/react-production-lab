---
name: docker-infrastructure
description: Build or review application Docker images, multi-stage builds, dockerignore and Compose profiles/networking. Use for reproducible containers; skip cloud provisioning and CI-only policy changes.
metadata:
  version: "2.0"
---

# Docker Infrastructure

## When to use

Use for container builds, local profiles, proxy networking and startup/restart defects. Do not use as primary for release approvals, remote cloud provisioning or business logic.

## Composition

Primary for image/Compose changes. Add `spring-boot-development` for Java packaging, `ci-release` for promotion gates, `security-review` for exposure/secrets or `observability-performance` for budgets/health drills.

## Minimal context

Inspect Dockerfiles, build context/.dockerignore, Compose/profile/env templates, selected images and platform limits. Read [stack](../../../docs/TECH_STACK.md) only for affected services. IDs: FR-06,19; NFR-01,04–09.

## Workflow

1. Map services, data profiles, volumes, private/public ports and required health dependencies. H2 demo resets with backend restart; PostgreSQL persistent and Keycloak identity storage are separate.
2. Use a multi-stage application build: pin Java 21 builder/toolchain and Java 21 runtime images, copy only required artifacts, run with least privilege/non-root where supported and keep runtime filesystem writable only where needed. Vendor service images keep their own supported runtimes.
3. Review .dockerignore against actual build COPY inputs: exclude Git/IDE/env secrets, dependency/build/report caches as appropriate, but retain wrappers, lockfiles and sources required for the chosen build strategy. Never bake credentials into layers/ARGs; use reviewed secret mounts if needed.
4. Pin image versions/digests, verify amd64/arm64 availability and define measured CPU/memory/disk budgets plus bounded workers. Confirm limits are enforced by the actual Compose/runtime mode rather than assumed from configuration fields.
5. Keep DB/Kafka/Redis on private networks and restrict published loopback/dev ports. Configure canonical Keycloak issuer/JWKS reachability from browser/backend with TLS checks intact; proxy SSE without buffering and WS upgrades with origin policy.
6. Validate config without printing resolved secrets, then perform approved startup/health/restart/stop drills. Separate readiness from liveness; dependency loss should expose degraded state rather than restart loops. Document reset volume/data consequences before any reset.

## Decisions and failure handling

If hosting/resource/image/license decisions are missing, return options and a verification plan. A failed issuer check requires fixing networking/hostname config, not disabling validation. Do not use floating latest images, unbounded services, secret layers or destructive resets as a troubleshooting shortcut.

## Verification

Discover and run selected Docker build/Compose validation commands, inspect runtime Java 21/user/layers/ports/context, test health/startup and persistent restart. Use only authorized synthetic disposable data for reset checks and record actual platform/resource readings.

## Output contract

Return image/build-context delta, runtime/privilege/network budget, profile/volume lifecycle, exact validation/build/drill results and remaining hosting decisions.

## Acceptance and review

- The application image runs Java 21 with no secret/IDE/report leakage from its build context and only required runtime artifacts.
- Profiles/network/health/restart behavior and limits are evidenced on the selected runtime or explicitly unverified; no reset/deployment is implied by a review.
