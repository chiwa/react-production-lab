---
name: security-review
description: Threat-model and review authentication, authorization, secrets, files and transport exposure. Use for trust-boundary or vulnerability reviews; skip general style and regression-only review.
metadata:
  version: "2.0"
---

# Security Review

## When to use

Use as primary for an authorization audit, threat model, secrets/file exposure or identity change review. Do not use as primary for general maintainability or ordinary UI validation without a trust change.

## Composition

Primary for security audits. Add `websocket-development` / `sse-development` for protocol mechanics, `spring-boot-development` for resource-server checks or `ci-release` for workflow trust. `code-review` owns nonsecurity correctness findings; cross-reference shared issues once.

## Minimal context

Read the affected trust flow, authorization policy and relevant [security architecture section](../../../docs/architecture/SECURITY_ARCHITECTURE.md), plus [SECURITY policy](../../../SECURITY.md) for reporting. Use shared [severity rubric](../code-review/references/severity.md) and [security report](assets/security-report.md). IDs: FR-06–11,14,17–20; NFR-01,04–05,07–10.

## Workflow

1. Identify assets, attacker capabilities, inputs, trust boundaries and actual scope. Distinguish design-only review from code, scan or runtime exploit evidence.
2. Trace PKCE/public-client/token handling and trusted issuer discovery/JWKS with signature/algorithm/audience/time checks; inspect key-cache/outage behavior and do not equate local JWT validation with immediate revocation.
3. Test policy at IDs/counts/queries, old/target branch, bulk/jobs/files, notification recipient/history and room membership. For streams inspect idle expiry, cursor isolation, CONNECT plus every SEND/SUBSCRIBE and outbound recipients after revocation.
4. Inspect Origin/CORS and HTTP/messaging CSRF according to selected auth mode, payload/file/CSV safety, queues/rates, secrets and log/report leakage. For CI, trace untrusted PR input to token/runner/artifact privileges.
5. Use authorized synthetic negative checks only. Report S-prefixed findings with exploit preconditions, file:line, impact, recommendation and verification. Redact credentials; exposed secrets need rotation/exposure assessment, not reproduction in reports.
6. Triage severity and remaining assurance gaps. A scanner result is supporting evidence, not proof of absence. Route correctness-only defects to code-review and retain a cross-reference when causes overlap.

## Decisions and failure handling

If a token/revocation/CSRF decision is unresolved, record the threat and test gate without inventing the selected control. Do not weaken policy to satisfy a test, run unsolicited live exploits or claim certification. Use SECURITY.md for private disclosure; remediation/waiver ownership stays explicit.

## Verification

Exercise positive and negative scope cases, including wrong issuer/audience/expiry and existing-subscriber revocation where affected. Verify no sensitive payload was delivered, not only that an error appeared. Record static/scan/integration evidence separately and redact failure artifacts.

## Output contract

Use the security template: threat scope/assets, evidence level, severity-ranked S findings, attacker preconditions, file/line/impact/recommendation/verification, residual exposure, controls not tested and remediation/waiver decisions.

## Acceptance and review

- Each security finding has a credible exposure path and a negative verification case; uncertain hypotheses remain labelled.
- Credential/report handling is safe and review limits/pending policy are explicit; no security assurance is inferred from a design-only pass.
