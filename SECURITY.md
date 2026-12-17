# Security policy

Status: foundation documentation, no deployed application or supported release is declared. Controls and automated scanners in the [security architecture](docs/architecture/SECURITY_ARCHITECTURE.md) and [testing strategy](docs/TESTING_STRATEGY.md) are planned. Requirements: FR-06–11,14,17–20; NFR-01,04–05,07–10.

## Report a vulnerability

Do not publish exploit details, credentials or private user data in a public issue or PR. If enabled, use the repository's private [Report a vulnerability](https://github.com/chiwa/react-production-lab/security/advisories/new) workflow. Availability has not been verified. If it is unavailable, ask the maintainer through the repository's existing contact mechanism for a private reporting channel, without disclosing vulnerability details. A dedicated security contact, response time commitment and supported-version policy remain to be established before a release; none is invented here.

Include the affected commit/profile, synthetic reproduction steps, expected/observed behavior, impact and a minimal redacted example. Test only resources you own or are authorized to assess. The maintainer should acknowledge privately, assess severity/exposure, coordinate a fix and regression coverage, then agree disclosure with the reporter. No response SLA is currently promised.

## Development policy

- Use synthetic data and least privilege. Never commit real credentials, signing keys, access/refresh tokens, database dumps or private report payloads. `.gitignore` reduces accidental inclusion; it is not a security boundary. Sanitized `.env.example` files may contain variable names and safe placeholders only.
- Suspected exposed credentials require revocation/rotation and exposure assessment; deleting the file alone is insufficient. Coordinate any history rewrite with affected contributors and authorization. Do not reproduce secrets in a report or prompt.
- Apply the architecture's full JWT issuer/audience/signature/expiry checks and server RBAC plus branch/room/recipient attributes across REST, SSE and WS. Protect existing subscriptions when policy changes; UI controls and feature flags never grant access.
- Keep tokens out of URLs, persistent browser storage, logs and cross-tab messages. Review fetch SSE, CONNECT bearer auth, origin restrictions and HTTP/messaging CSRF as one transport design.
- Separate demo faults/seeds/H2 console from production profiles. Use authorized downloads, upload limits, safe CSV export, restricted audit access and redacted observability.
- Pin dependencies/images/actions and review vulnerability, SAST, secret and ZAP findings as the relevant tooling lands. New critical/high findings block release or require an explicit documented human waiver with scope, owner, compensating control and expiry. Do not suppress checks merely to obtain a green result.

Changes touching identity, policy, files, secrets or transports need a security review proportionate to their behavior and negative regression tests. [security-review skill](.agents/skills/security-review/SKILL.md) gives the review procedure; it does not replace human approval or claim certification.
