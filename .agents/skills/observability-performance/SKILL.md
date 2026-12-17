---
name: observability-performance
description: Instrument and investigate redacted metrics/traces, measured latency or resource regressions, load tests and recovery drills. Skip speculative optimization and CI-only approvals.
metadata:
  version: "2.0"
---

# Observability & Performance

## When to use

Use for instrumentation design, measured bottlenecks, latency/load evidence or reliability drills. Do not use as primary for unmeasured micro-optimization or release permission decisions.

## Composition

Primary for measurement/reliability. Add `spring-boot-development` for observations/errors, `database-design` for SQL plans/N+1, `react-development` for rendering, `event-driven-architecture` for lag or `ci-release` for gated operational evidence.

## Minimal context

Inspect affected request/event/browser path, telemetry config, dashboards/runbooks and measurement environment. Read [observability standards](../../../docs/ENGINEERING_STANDARDS.md#errors-and-observability) and [test targets](../../../docs/TESTING_STRATEGY.md#nonfunctional-acceptance). IDs: NFR-03–05,08; affected FR-09–13,16,19.

## Workflow

1. Define the question, user-visible signal, hypothesis and measurement boundary. Record hardware/container limits, versions, dataset, branch distribution, concurrent users, warmup/duration and failed work before measuring.
2. Design structured redacted logs and trusted/generated correlation/trace context across HTTP, jobs, outbox, Kafka and streams. Choose one selected Micrometer/OTel instrumentation path; avoid duplicate spans and user/resource IDs as high-cardinality metric labels.
3. Measure request latency/errors, SQL/query count, outbox age/consumer lag, stream queues/reconnects, notification commit-to-delivery and CPU/memory/GC or browser render cost as relevant. Protect management endpoints and keep readiness distinct from liveness.
4. Compare to the documented lab targets (20 synthetic users, p95 reads 500 ms, writes 1 s, notifications 2 s) only with matching methodology. These are proposed targets, not SLAs or existing results. Use k6/other selected tooling only after discovering actual scripts.
5. Run authorized isolated fault drills with a stop condition: dependency loss, slow clients, duplicate/reordered events or process restart. Observe bounded retry/backpressure and durable recovery, avoiding destructive data resets outside the approved scenario.
6. Change one justified bottleneck/control, remeasure the same workload including errors and resource cost, then document alert threshold/runbook, rollback and limitations. Separate observation from inferred cause.

## Decisions and failure handling

If instrumentation, load scripts or environment are absent, provide a measurement plan and telemetry contract, not synthetic results. Stop a drill on its defined resource/data safety threshold and preserve evidence. Do not optimize only a p95 while hiding errors or claim production capacity from a local run.

## Verification

Validate trace continuity/redaction, metric label/cardinality bounds and management endpoint policy. Execute the relevant baseline/comparison or reliability drill only when tooling exists; record actual percentiles, errors, resource ceilings and recovery duration with environment.

## Output contract

Return question/hypothesis, methodology, actual versus proposed metrics, trace/log evidence, bottleneck/control changes, reproducible commands, recovery/rollback observations and uncertainty.

## Acceptance and review

- Evidence can be reproduced with stated environment/workload and includes failures/resource cost; telemetry exposes the relevant recovery path without sensitive data.
- Any claimed improvement or drill outcome is measured; absent tooling yields an actionable plan and no runtime performance assurance.
