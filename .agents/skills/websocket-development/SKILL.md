---
name: websocket-development
description: Implement or diagnose STOMP chat, destinations, reconnect and Redis-backed presence. Use for bidirectional collaboration; security audits use security-review as primary.
metadata:
  version: "2.0"
---

# WebSocket Development

## When to use

Use for chat/presence protocol behavior or implementation. Do not use as primary for SSE notifications, product writes or a dedicated authorization audit.

## Composition

Primary for collaboration implementation. Add `security-review` for trust changes (it becomes primary for an audit), `database-design` for retained chat, `react-development` for drawer UI or `robot-framework` for multi-user acceptance.

## Minimal context

Inspect handshake/interceptors, destination registry, subscriptions/fan-out, history and TTL state. Read [message policy](../../../docs/architecture/SECURITY_ARCHITECTURE.md#websocket-message-level-authorization). IDs: FR-07,11–12,19–20; NFR-01,04–05,08.

## Workflow

1. Enumerate allowed CONNECT/SEND/SUBSCRIBE destinations and data owners; separate app commands, broker topics and per-user queues. Keep product mutations on REST.
2. Origin-check WSS upgrade, JWT-authenticate bearer in STOMP CONNECT before inbound authorization and reject app frames before auth within a short deadline. Decide messaging/HTTP CSRF for selected auth mode; do not assume custom browser upgrade headers.
3. Default-deny unknown/wildcard destinations, broker-prefix SEND and physical/other-user queues. Authorize each SEND/SUBSCRIBE with current role/room/branch/product scope; validate frame size/schema/rate and stamp sender/time.
4. Enforce current outbound recipients and cross-instance revocation eviction for existing subscriptions; Spring inbound authorization alone cannot do this. Close idle sockets at token deadline and remove presence/subscriptions.
5. Persist accepted chat before application acknowledgment/broadcast with client-ID dedupe and reviewed history contract. Reconnect with fresh credentials, bounded jittered retries, only authorized resubscriptions and history reconciliation.
6. Key ephemeral presence by principal/session/resource with TTL and throttled typing/editing. Aggregate tabs safely; Redis loss means unknown presence. Dedupe origin echo in local broker fan-out and recover missed durable chat from history.

## Decisions and failure handling

If history retention, CONNECT CSRF or outbound filtering is unsettled, return a scoped proposal/tests instead of assuming defaults. Distinguish frame receipt from durable application acceptance. Do not put bearer in URLs/subprotocols, trust sender fields, treat Redis as a STOMP relay or presence as a write lock.

## Verification

Send before CONNECT; test wrong origin, expiry while idle, unauthorized SEND/SUBSCRIBE, forged sender, revoked existing subscriptions and slow/oversized clients. Verify multi-tab TTL, instance loss, fresh-token reconnect/history dedupe and cleanup.

## Output contract

Return destination/auth matrix, inbound/outbound enforcement points, acknowledgment/history contract, reconnect/TTL state machine and executed negative/recovery evidence.

## Acceptance and review

- Every command/subscription and already-subscribed recipient remains policy-scoped, including revocation and expiry.
- Allowed chat and ephemeral presence recover across tabs/instances without duplicate durable messages or indefinite stale online state.
