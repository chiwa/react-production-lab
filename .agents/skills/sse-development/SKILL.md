---
name: sse-development
description: Design or review authenticated notification SSE streaming, replay, reconciliation and client/server lifecycle behavior.
---

# Sse Development

## Responsibilities

Keep one-way notifications authenticated, recipient-safe and reconcilable. REST remains authoritative for history and read state.

## Applicable standards

Read [AGENTS](../../../AGENTS.md), [engineering standards](../../../docs/ENGINEERING_STANDARDS.md), and [system architecture](../../../docs/architecture/SYSTEM_ARCHITECTURE.md), [security architecture](../../../docs/architecture/SECURITY_ARCHITECTURE.md), [UI design](../../../docs/architecture/UI_DESIGN.md), [testing strategy](../../../docs/TESTING_STRATEGY.md). Trace FR-08–10,20; NFR-01,04–05,08 as applicable. Referenced root files such as CONTRIBUTING.md and SECURITY.md resolve from the repository root.

## Implementation guidance

- Use reviewed fetch bearer streaming with Authorization, incremental UTF-8/SSE parsing and AbortController; no ambient auth-cookie fallback. A BFF alternative needs a transport ADR.
- Authenticate before opening, derive recipient from principal, and recheck replay/delivery visibility. Schedule closure at token expiry even while idle and invalidate affected connections on policy changes.
- Persist before delivery; separate event IDs, resource versions and recipient-bound cursor. Heartbeat comments have no cursor; bound replay and reconcile REST on cursor gaps/expiry.
- Deduplicate deliveries, reconcile unread/history on reconnect/foreground and preserve a mark-all boundary. Cross-tab messages contain nonsensitive hints only.
- Bound queues/connections, disable proxy buffering/cache, detect heartbeat loss, cap backoff/jitter and stop resources on logout/unmount. Periodic durable scans recover lost Redis wake-ups.

## Prohibited practices

No URL tokens, unauthenticated EventSource shortcut, open-time-only expiry checks, streamed-means-read behavior, unbounded replay/retry or Redis-as-durable-store assumption.

## Review checklist

- Are split UTF-8/chunks, multiline data, duplicates/stale versions and forged/gapped cursors safe?
- Do idle expiry, revoked visibility, slow clients, reconnect and logout cleanup have observable cases?

## Acceptance criteria

Protocol/parser and two-user Browser evidence prove intended delivery, no cross-recipient leakage, persistent read state and recovery without duplicate logical entries. Record actual versions/results; designs alone leave runtime gates pending. Execute only work authorized by the user's task. Foundation documentation does not imply application implementation or deployment permission.
