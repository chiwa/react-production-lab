---
name: sse-development
description: Implement or troubleshoot authenticated notification SSE parsing, replay, heartbeat and reconnect recovery. Use for one-way streams; skip bidirectional chat and notification REST-only CRUD.
metadata:
  version: "2.0"
---

# SSE Development

## When to use

Use for SSE lifecycle/protocol or bell recovery defects. Do not use as primary for WebSocket chat, generic polling or notification history-only REST changes.

## Composition

Primary for stream/parser/recovery work. Add `react-development` for bell state/UI, `event-driven-architecture` for persist/fan-out loss, `security-review` for identity/visibility threats, or `robot-framework` for multi-user acceptance.

## Minimal context

Inspect stream endpoint, client controller/parser, cursor/history contract and proxy settings. Read [SSE security](../../../docs/architecture/SECURITY_ARCHITECTURE.md#authenticated-sse). IDs: FR-08–10,20; NFR-01,04–05,08.

## Workflow

1. Trace persist-to-delivery and reconnect history/count flow; identify authoritative recipient, cursor scope and access-token deadline. Keep REST read state distinct from delivery.
2. Implement reviewed fetch bearer transport and incremental UTF-8 decoder/frame parser: accept arbitrary chunk/line boundaries, CRLF/LF/CR, comments and multiline data; dispatch on blank line, separate id/event/retry fields and bound line/frame memory.
3. Authenticate before opening, derive recipient server-side and reauthorize replay/current delivery. Enforce scheduled expiry even while idle and close/evict after policy change; refresh credentials before reconnect.
4. Persist before streaming; use recipient-bound opaque cursor separate from UUID event/resource version. Define bounded replay and fallback for expired/gapped cursors. Deduplicate events, ignore stale versions and reconcile REST history/count after reconnect/foreground.
5. Emit heartbeat comments without cursor advancement, set watchdog/proxy idle thresholds consistently, disable proxy buffering/cache and cap per-user queues/connections. Disconnect slow clients with a recoverable gap path.
6. Use capped exponential backoff/jitter for transient loss; terminal denial stops retries. Abort fetch, timers, listeners and callbacks on logout/unmount/identity change. Cross-tab hints carry no private data; periodically scan durable gaps after lost Redis wake-ups.

## Decisions and failure handling

Native EventSource cannot set a custom Authorization header; use the reviewed bearer parser or a separately decided same-origin BFF/session mode with CSRF design. Do not put tokens in URLs. If cursor retention/all-read semantics are unfrozen, return the proposed contract and gap tests. Receiving an event never marks it read.

## Verification

Split multibyte UTF-8/fields across chunks, test all supported line endings/multiline/comments, malformed/oversized frames and cleanup. Exercise duplicate, gap, other-recipient cursor, idle expiry, missing heartbeat, slow client and dropped wake-up; verify authoritative count/read recovery across users/tabs.

## Output contract

Return framing/auth/cursor contract, lifecycle state transitions, queue/time budgets, replay/reconciliation behavior, parser and integration evidence plus pending ADRs.

## Acceptance and review

- No forbidden recipient or post-expiry payload is delivered; idle expiration and cleanup do not depend on another event.
- Disconnects/gaps/duplicates converge to server history/count without duplicate logical unread state; parser and recovery cases have actual evidence or remain explicitly pending.
