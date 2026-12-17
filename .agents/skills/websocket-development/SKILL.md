---
name: websocket-development
description: Design or review STOMP chat and presence with authenticated CONNECT, per-message policy and safe reconnection.
---

# Websocket Development

## Responsibilities

Deliver authorized bidirectional collaboration and ephemeral presence. Keep product writes on REST with optimistic locking.

## Applicable standards

Read [AGENTS](../../../AGENTS.md), [engineering standards](../../../docs/ENGINEERING_STANDARDS.md), and [system architecture](../../../docs/architecture/SYSTEM_ARCHITECTURE.md), [security architecture](../../../docs/architecture/SECURITY_ARCHITECTURE.md), [testing strategy](../../../docs/TESTING_STRATEGY.md). Trace FR-07,11–12,19–20; NFR-01,04–05,08 as applicable. Referenced root files such as CONTRIBUTING.md and SECURITY.md resolve from the repository root.

## Implementation guidance

- Origin-check WSS upgrade; JWT-authenticate STOMP CONNECT before message authorization. Bound pre-auth time and reject application frames before authentication.
- Explicitly decide HTTP/messaging CSRF for bearer/session mode. Browser upgrades cannot attach arbitrary bearer headers.
- Default-deny destinations: recheck role/room/branch/product on every SEND/SUBSCRIBE, deny client broker-prefix SEND/physical user queues, validate size/schema/rate and stamp sender/time.
- Filter current outbound recipients and evict revoked existing subscriptions on each instance. Spring inbound security alone is insufficient. Schedule idle expiry closure and fresh-token reconnect.
- Persist chat before application acknowledgment/broadcast under the history/dedupe contract. Presence is session/resource TTL advice; throttle typing/editing, dedupe Redis echo and reconcile lost chat fan-out.

## Prohibited practices

No URL/subprotocol tokens, client sender trust, CONNECT-only policy, wildcard/unrestricted topics, infinite retry, Redis-as-STOMP-relay assumption or presence as a write lock.

## Review checklist

- Are missing/expired CONNECT, forbidden SEND/SUBSCRIBE, revoked recipients and cross-origin attempts rejected?
- Do reconnect/history, TTL/multi-tab/instance behavior and cleanup preserve identity/scope?

## Acceptance criteria

Protocol and two-user Browser evidence demonstrate allowed collaboration, zero forbidden delivery and bounded lifecycle recovery. Resolve applicable CSRF/history ADRs before dependent implementation; syntax checks are not runtime verification. Execute only work authorized by the user's task. Foundation documentation does not imply application implementation or deployment permission.
