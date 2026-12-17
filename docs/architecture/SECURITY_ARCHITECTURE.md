# Security Architecture — Chapter 00.3

Status: proposed security design; no controls are implemented or tested. Traceability: FR-06–11,14,17–20; NFR-01,04–10 in [requirements](../REQUIREMENTS.md) and [feature matrix](../FEATURE_MATRIX.md). Read with [system architecture](SYSTEM_ARCHITECTURE.md) and [stack compatibility](../TECH_STACK.md). All identifiers, paths and policy values below are proposed contracts requiring ADRs in their owning chapters.

## Trust boundaries and authentication

Browser inputs, decoded token claims before verification, destination names and event payloads are untrusted. Keycloak owns credentials and identity; Spring Boot is the resource server and owns resource policy. DB, Kafka, Redis, attachment storage and management endpoints are private service surfaces with separate least-privilege credentials. Use HTTPS/WSS outside isolated loopback development and protect service connections with authentication/TLS appropriate to deployment.

Choose a public SPA client `react-production-lab-web` with authorization code + PKCE S256, state/nonce checks, exact redirect/logout URIs and restricted web origins. An API audience such as `react-production-lab-api` is separate and must be issued through a reviewed Keycloak audience mapper. No SPA client secret, password grant, implicit flow, or legacy Keycloak Spring adapter. Proposed client is `keycloak-js`; access/refresh tokens stay in memory, never local/session storage, logs, URLs or cross-tab messages. Keycloak documents the public-client and memory-token model in its [JavaScript adapter guide](https://www.keycloak.org/securing-apps/javascript-adapter).

```mermaid
sequenceDiagram
    participant UI as React SPA
    participant KC as Keycloak realm
    participant API as Spring Boot resource server
    UI->>KC: Authorization code request with PKCE challenge
    KC-->>UI: Redirect with code and state
    UI->>KC: Token request with code and verifier
    KC-->>UI: Access token and refresh token
    UI->>API: REST or fetch SSE with bearer access token
    API->>KC: GET /realms/lab/.well-known/openid-configuration
    KC-->>API: issuer and jwks_uri metadata
    API->>KC: GET discovered jwks_uri
    KC-->>API: Public signing keys including kid
    API->>API: Verify signature, issuer, audience, exp and nbf
    API->>API: Map approved roles and check current resource policy
    API-->>UI: Authorized response or 401/403
    Note over API,KC: Cached keys support local validation and refetch for rotation
```

Spring Boot explicitly communicates with Keycloak over the backend network. With an issuer such as `https://identity.example.test/realms/lab`, discovery is `/realms/lab/.well-known/openid-configuration`; Keycloak normally advertises `/realms/lab/protocol/openid-connect/certs` as `jwks_uri` ([OIDC endpoints](https://www.keycloak.org/securing-apps/oidc-layers)). Follow only trusted configured issuer metadata; never a token-supplied `jku` or arbitrary issuer URL. Public keys validate signatures; the backend never needs Keycloak's private signing key or an admin credential for JWT validation.

Configure the issuer and expected API audience, resource-server/JOSE support, allowed signing algorithms and bounded clock skew. Validate signature and `kid`, exact `iss`, `aud`, `exp`, `nbf` and required subject; reject unsigned/malformed tokens, untrusted algorithms and ID tokens used as API credentials. Map only approved client/realm role claims into application authorities; missing/unknown roles confer no access. Enforce least privilege after authentication. [Spring's JWT resource-server guide](https://docs.spring.io/spring-security/reference/servlet/oauth2/resource-server/jwt.html) describes discovery, validators and audience configuration.

Pin discovery/JWKS timeouts and key-cache policy. Unknown keys trigger bounded refresh; if no trusted verification key is available, fail closed. Cached valid keys can serve unexpired tokens during an identity outage subject to the defined cache policy. Boot 4.2 documentation describes discovery deferred to the first JWT request; do not assume eager startup discovery. Chapter 02/05 must exercise the pinned release's behavior and readiness probe. A canonical realm issuer must resolve and pass TLS verification from both browser and backend; substituting a Docker hostname in `issuer-uri` breaks issuer matching. Never bypass issuer checks to fix local networking.

JWT validation is local, not per-request introspection. Logout in Keycloak does not instantly revoke every issued access token. Propose short access-token lifetime with stream closure at expiry, local tab logout, and server policy invalidation for branch/room changes. Exact lifetime, idle/max-session policy, role-change freshness and any immediate server revocation channel require the Chapter 05–06 ADR; immediate global logout is not claimed by this design. Refresh failure or idle timeout clears application state, closes streams and requires sign-in; serialize refresh per tab and avoid retry loops. Browser restrictions on silent SSO must fall back to an explicit redirect.

## RBAC and ABAC policy

Authorization is a conjunction: authenticated principal AND allowed action role AND current resource attributes AND ownership/membership where relevant. Branch assignments and room memberships are authoritative backend data; JWT branch hints or UI selection cannot expand scope. Admin's all-branch product scope is an explicit policy grant, not a bypass of input checks, notification ownership or chat membership.

| Action | Admin | Manager | Viewer | Additional attributes |
|---|---|---|---|---|
| Product read/search/KPIs/export | All branches | Assigned branches | Assigned branches | Query predicate applied before pagination/count/aggregation |
| Product create/update/delete/bulk/import | All branches | Assigned branches | Deny | Validate existing AND target branch on moves; check each bulk item |
| Attachments/jobs | Product permission | Product permission | Read authorized attachments only | Job ownership/admin policy; attachment's parent resource scope |
| Notification history/count/read/delete/SSE | Own only | Own only | Own only | Recipient from validated principal; current related-resource visibility |
| Chat SEND/SUBSCRIBE/history | Authorized room | Authorized room | Authorized room | Current membership plus room branch/product scope |
| Editing presence | Writable products | Writable assigned products | Deny publishing | Viewers may observe presence for readable products |
| Audit/administration/simulation | Explicit restricted grant | Deny by default | Deny | Simulation also requires demo profile and enabled server flag |

Service-level checks protect REST, job workers and message handlers alike. Do not fetch all rows then filter them in React. Unauthorized IDs return a consistent 404 when existence must be hidden; known forbidden actions return 403. Never return cross-branch counts, file paths, rejected bulk details or notification payloads. Recheck job authorization before each committed batch, and enforce policy on audit and CSV downloads. Branch reassignment races with updates require transaction-safe checks; policy caching must invalidate on changes and fail closed if authoritative policy cannot be established.

## Authenticated SSE

Use fetch-based streaming with `Authorization: Bearer` and `Accept: text/event-stream`, allowing the shared token lifecycle to refresh before reconnect. The [native EventSource interface](https://html.spec.whatwg.org/multipage/server-sent-events.html#the-eventsource-interface) cannot supply a custom Authorization header; do not place access tokens in URLs. A same-origin BFF/session is an alternative ADR with server-side tokens and additional cookie/CSRF handling; do not mix cookie and bearer modes implicitly. Application bearer requests omit ambient cookies; any later cookie/session mode must revisit HTTP and messaging CSRF together.

Authenticate and authorize before opening `/api/notifications/stream`. Bind each connection to validated subject and expiry, derive the recipient server-side, and recheck related-resource visibility for replay and delivery. Close at access-token expiry even if no events arrive; use a scheduled deadline, not just an event-triggered check. Policy changes must invalidate or close affected connections across instances; current delivery checks fail closed while invalidation is unavailable. Retention/cursor authorization must not reveal another user's event existence. Revoked items must also be excluded from REST history and unread counts under the same documented visibility rule.

Use recipient-scoped opaque cursors, bounded replay, no-store responses, disabled proxy buffering, heartbeat deadlines and per-principal connection/queue limits. Never mark a record read merely because it was streamed. A stale cursor causes REST reconciliation; an expired bearer yields 401 before opening, or connection close after opening because HTTP status cannot be changed midstream. Reconnect uses refreshed credentials with backoff/jitter; terminal authorization failures stop automatic retries. Dedupe and cross-tab reconciliation exchange state-change hints only. Do not log event bodies, Authorization or replay URLs containing sensitive data.

## WebSocket message-level authorization

Browser WebSocket upgrades cannot attach arbitrary bearer headers. Proposed native WSS/STOMP transport authenticates a bearer header in the **STOMP CONNECT frame** using a JWT-validating ChannelInterceptor ordered before message authorization ([Spring token authentication](https://docs.spring.io/spring-framework/reference/web/websocket/stomp/authentication-token-based.html)). Allow only the upgrade endpoint to start without an HTTP principal; validate Origin against an exact allowlist, enforce a short pre-auth deadline and reject every application frame before authenticated CONNECT. Disable SockJS unless separately designed. Never transmit bearer in query strings or subprotocol values.

Default-deny message policy:

| Frame/destination | Required server behavior |
|---|---|
| CONNECT | Validate token with the same decoder/issuer/audience policy; bind principal and expiry, ignore client identity fields. Reject duplicate/invalid CONNECT. |
| SEND `/app/rooms/{roomId}/chat` or `/typing` | Recheck current room membership/branch, validate size/schema/rate; stamp sender/time. Persist accepted chat before application acknowledgment/broadcast. |
| SEND `/app/products/{id}/editing` | Recheck product write permission and presence TTL/rate; advisory state only. |
| SUBSCRIBE `/topic/rooms/{roomId}` | Recheck room membership and resource scope; prohibit wildcards and forged room IDs. |
| SUBSCRIBE `/topic/products/{id}/presence` | Require current product read permission. |
| SUBSCRIBE `/user/queue/errors` | Resolve only the connected principal's session; deny physical `/queue/**` and another user's destinations. |
| SEND to broker `/topic/**`, `/queue/**`; other SEND/SUBSCRIBE | Deny to prevent sender impersonation and broker bypass. |
| UNSUBSCRIBE/DISCONNECT/heartbeat | Permit bounded protocol cleanup for the session; never allow cleanup to become a business-command path. |

Authorize each SEND and SUBSCRIBE, not just CONNECT. Expiry closes sockets and removes their subscriptions/presence; fresh token requires a new connection. Membership/branch changes evict stale subscriptions on every instance. Deliver only through server-filtered recipients or an explicit outbound policy layer, with current-policy checks for already-subscribed recipients. A plain shared-topic broadcast after inbound checks alone does not meet this requirement. Spring secures the inbound channel by default; outbound filtering/eviction is application responsibility, and must be tested ([Spring WebSocket security](https://docs.spring.io/spring-security/reference/servlet/integrations/websocket.html)).

Spring's WebSocket security configuration may require a CSRF token on CONNECT by default. The proposed bearer-only design requires an explicit, narrowly scoped messaging configuration decision in Chapter 05/19: authenticate CONNECT and enforce Origin, without accepting cookie credentials as fallback. HTTP CSRF settings alone do not configure messaging CSRF. If session/BFF authentication is chosen, retain CONNECT CSRF protection and secure HttpOnly/SameSite cookies. Demonstrate the chosen configuration with cross-origin and missing-token tests before accepting the transport.

## Threats and operational safeguards

| Threat / failure | Planned control and trade-off | Acceptance gate |
|---|---|---|
| XSS steals memory tokens or injects chat | Render plain text, no untrusted HTML, CSP, dependency review; memory storage reduces persistence but cannot eliminate XSS | Payloads render inert, CSP enforced; 25 |
| CSRF/cross-origin socket | Restricted CORS/origins, bearer-only API, reviewed CONNECT CSRF policy; cookie mode needs CSRF protection | Attacker origin/missing bearer denied; 05,19,25 |
| Object-level authorization bypass | Query/service attributes, recipient/membership policy, per-message and delivery checks | Forged IDs, branch moves, batch and stale subscription tests; 06,17–20 |
| Replay/duplicate/stale events | Idempotent consumer/commands where needed, schema validation, version checks, recipient cursors | Crash/duplicate/conflict/replay tests; 11,15,18 |
| Upload/CSV abuse | Type/size/content checks, random keys, no public execution, safe download headers, CSV formula neutralization; malware scanning decision before files | Forged MIME, denied download and malicious cell tests; 13 |
| Resource exhaustion | REST/CONNECT/SEND rate limits, bounded payloads, stream/socket quotas, TTLs, worker/backlog limits | Slow client, connection flood and oversized frame tests; 17–20,29 |
| Broker/cache compromise | Private networking, service ACLs, minimal/redacted payloads; Redis is never an authorization authority | Least-privilege integration and outage drills; 15,20,25 |
| Secrets or sensitive traces leak | External secrets, redaction, protected Actuator, restricted audit/report access and artifact retention | Secret scan/log assertions and anonymous management access denial; 03,25–26 |
| Supply-chain/release compromise | Lockfiles/BOM, pinned images/action SHAs, minimum workflow permissions, reviewed promotions | Dependency/SAST/ZAP reports; immutable release and rollback evidence; 03,25,30 |

Use parameterized JPA/SQL, server validation and sort allowlists. Security headers include CSP, nosniff, frame restrictions and HSTS where HTTPS is deployed. No H2 console, demo seeds, simulation endpoint or embedded demo credentials in production. Kafka/Redis events carry only necessary resource/recipient references; consumers revalidate schema and trust provenance. Backups, encryption-at-rest choices, retention and secrets rotation require hosting-specific decisions before release.

## Acceptance and unresolved policy

Design acceptance requires visible Boot-to-Keycloak discovery/JWKS in diagrams, complete JWT checks, role-plus-attribute rules, explicit stream-expiry enforcement, and SEND/SUBSCRIBE plus existing-subscriber protection. These are documented here and accepted as foundation deliverables through [PR #1](https://github.com/chiwa/react-production-lab/pull/1); runtime security acceptance and unresolved ADR approvals remain pending.

Runtime acceptance requires positive/negative Robot API and Browser tests with Admin/Manager/Viewer across two branches and at least two recipients. Include tampered/wrong-issuer/wrong-audience/expired/unknown-key tokens, key rotation, identity outage, cursor forgery, replay, missing/expired CONNECT, unauthorized SEND/SUBSCRIBE, membership revocation during open connections and logout cleanup. Test lower-level SSE/WS behavior with integration helpers where UI tests cannot observe it. Publish genuine redacted reports and remediation findings.

Open ADRs: exact token/idle lifetimes and revocation freshness (05–06); bearer-only CSRF integration and canonical local issuer (02,05,19); transaction-safe policy changes and multi-instance eviction (06,20); notification visibility after resource deletion/branch movement and retention (16); file scanning (13); chat retention (19); secrets, TLS termination and backup policies (30). No security assurance or certification is implied by a design proposal.
