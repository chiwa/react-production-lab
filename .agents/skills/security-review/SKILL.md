---
name: security-review
description: Review identity, authorization, secrets, files and real-time changes for concrete threats and negative acceptance cases.
---

# Security Review

## Responsibilities

Find evidence-backed security exposure within changed scope. Do not scan or exploit live targets without authorization.

## Applicable standards

Read [AGENTS](../../../AGENTS.md), [engineering standards](../../../docs/ENGINEERING_STANDARDS.md), and [security architecture](../../../docs/architecture/SECURITY_ARCHITECTURE.md), [testing strategy](../../../docs/TESTING_STRATEGY.md). Trace FR-06–11,14,17–20; NFR-01,04–05,07–10 as applicable. Referenced root files such as CONTRIBUTING.md and SECURITY.md resolve from the repository root.

## Implementation guidance

- Read the root SECURITY.md policy. Identify attacker-controlled inputs, sensitive assets, roles/branches/rooms/recipients and trust boundaries; distinguish design from implemented behavior.
- Inspect PKCE/public clients, memory tokens, trusted discovery/JWKS and signature/algorithm/issuer/audience/time checks. Evaluate key refresh/outage behavior and distinguish expiry from immediate revocation.
- Trace service/query authorization through IDs/counts/bulk/jobs/files and existing real-time subscriptions. CONNECT alone is insufficient; inspect SEND, SUBSCRIBE and current outbound recipients.
- Review scheduled SSE/WS expiry, cursor isolation, origins and HTTP/messaging CSRF, input/output/file/CSV limits, queues/rates and secret/log/report exposure.
- Report severity, file/line, exploit preconditions, impact, mitigation and negative regression case. Redact suspected credentials and recommend rotation rather than copying secrets.

## Prohibited practices

No fabricated findings/scan passes, certification claims, secrets in prompts/reports, weakened policy to pass tests, or assumption that gitignore/CORS/hidden UI controls authorize access.

## Review checklist

- Are cross-branch IDs/counts/streams and revoked subscriptions tested, including idle expiry?
- Are artifacts redacted and pending CSRF, token/revocation and dependency findings explicit?

## Acceptance criteria

Deliver prioritized actionable findings or no-findings-with-limitations, requirement mapping and negative evidence/plans. Open blockers stay visible; human waivers name scope, owner, rationale and expiry. Execute only work authorized by the user's task. Foundation documentation does not imply application implementation or deployment permission.
