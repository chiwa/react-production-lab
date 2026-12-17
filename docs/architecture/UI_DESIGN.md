# UI Design — Chapter 00.3

Status: proposed UI architecture; no components, screens or accessibility results exist. This English design specifies a future Thai/English interface. Baseline: [requirements](../REQUIREMENTS.md), [feature matrix](../FEATURE_MATRIX.md), [system](SYSTEM_ARCHITECTURE.md), [security](SECURITY_ARCHITECTURE.md) and [stack](../TECH_STACK.md). Primary traceability: FR-01–18,20; NFR-02–04,06,08.

## One authenticated workspace

Product management stays in one workspace; dialogs, drawers and panels expose tasks without introducing unrelated business pages. Login/callback/logout may use dedicated routes. The URL contains shareable product filters/sort/page, never tokens or private message content. Branch choices contain only authorized branches and do not grant access. An Admin may choose an explicit all-branches view; Manager/Viewer selection remains within assigned scope.

```mermaid
flowchart TB
    A[Authenticated workspace] --> H[Header: branch, search, theme, locale, profile]
    H --> B[Notification bell and connection status]
    A --> K[Authorized KPI cards]
    A --> T[Product toolbar and server-paginated table]
    T --> F[Create or edit dialog]
    T --> D[Details and attachments drawer]
    T --> I[Import progress and row results panel]
    B --> N[Notification dropdown: all and unread]
    N --> L[History panel with load more]
    A --> C[Chat drawer: rooms, messages and presence]
    A --> P[Preferences and demo simulation panels]
```

Desktop layout: header, KPI row, toolbar, table and pagination; bell dropdown anchored to its button and chat drawer at the side. On narrow screens, wrap toolbar actions, collapse secondary columns into row details and show drawers as full-width sheets. Prefer accessible table scrolling/detail views over shrinking unreadable text. Proposed responsive ranges: narrow below 768 CSS px, medium 768–1199, wide 1200+; validate content behavior at 320 CSS px and 200%/400% zoom. Breakpoints are design candidates, not a browser support guarantee.

Use Tailwind semantic design tokens and maintained shadcn/ui source for consistent surfaces, spacing, typography, radii, focus rings and light/dark themes. Define success/warning/error/info with text/icons in addition to color. Measure contrast in both themes. Final token values, component states and screenshots are Chapter 04 deliverables; this document does not claim a completed visual specification.

## Product workflows and feedback

| Area | Intended behavior | Permission/failure behavior |
|---|---|---|
| Product toolbar/table | Debounced global search, filter chips, allowlisted sort, server pagination, column/page-size preferences and visible selection count | Scope changes reset page/selection; bulk actions explicitly apply to selected IDs. No implicit select-all across unseen pages. |
| Create/edit form | React Hook Form + Zod, clear labels, inline errors/error summary, decimal/currency controls, save/cancel and unsaved-change confirmation | Server validation authoritative; map field errors. Hidden role actions do not replace backend policy. Preserve safe edits on validation failure. |
| Delete/bulk | Explicit confirmation identifying affected products; report per-item outcome according to documented atomicity policy | Never imply partial success is all-success. Bulk transaction/partial-error semantics require Chapter 10 contract decision. |
| Optimistic update | Cancel conflicting fetch, snapshot cache, show pending, rollback failure and invalidate/refetch | 409 keeps local draft where safe; show stale-version explanation and refresh/review/retry. No silent overwrite or blind retry. |
| Details/files | Authorized product detail, metadata and attachments with upload limits/progress | Clear forbidden/missing resource state; no public storage URLs or client-only checks. |
| CSV import/export | File limits and template guidance, preview/row errors, asynchronous progress and cancel confirmation | Show committed vs rejected/cancelled rows; cancellation cannot undo committed batches. Export neutralizes spreadsheet formulas. |
| KPI cards | Branch-scoped metrics, independent skeleton/error/retry | Invalidate after relevant mutations/events; never compute totals from one table page. |
| Editing presence | Named authorized collaborators with freshness indicator | Advisory message; user may continue editing. Version conflict still protects writes. |

Separate initial loading, background refresh, empty dataset, no filter matches, offline, 403/404, validation, conflict and server failure. Provide one clear recovery action appropriate to each state. Do not replace existing usable data with a full-page spinner on refresh; label stale data. Unknown mutation outcome after a timeout requires reconciliation before retrying a non-idempotent command.

## Notification Center and SSE

Bell includes an accessible name and unread count; dropdown has All/Unread filters, safe title/body, timestamp, read state, individual mark-read/delete, mark-all-read and history access. Preferences control permitted event categories and toasts. Use a dialog/popover with ordinary buttons/list semantics suitable for rich content rather than assuming every notification is an ARIA menu item. Opening the dropdown does not mark everything read. Mark-all uses the server boundary so new arrivals remain unread.

One stream controller per mounted authenticated app instance connects using fetch bearer streaming. It parses SSE incrementally, records recipient cursor, deduplicates event IDs and invalidates Query state for history/count/KPIs/products as appropriate. Count correctness comes from server reconciliation, not blindly incrementing on every delivery. Deletion/move events must be handled without leaking newly forbidden content; purge affected cached data and refetch scoped lists. Toast dedupe is distinct from durable read state. Cross-tab BroadcastChannel hints trigger reconciliation; they carry no tokens or private notification bodies. Stream ownership across tabs is an optimization requiring a later ADR; baseline allows bounded per-tab streams.

```mermaid
stateDiagram-v2
    [*] --> SignedOut
    SignedOut --> Connecting: Login succeeds
    Connecting --> Live: Authenticated stream opens
    Live --> Reconciling: Cursor gap or foreground recovery
    Reconciling --> Live: History and count synchronized
    Live --> Backoff: Network or heartbeat failure
    Connecting --> Backoff: Transient connection failure
    Backoff --> Connecting: Online and jittered retry due
    Live --> Refreshing: Access token deadline
    Refreshing --> Connecting: Refresh succeeds
    Refreshing --> SignedOut: Reauthentication required
    Live --> SignedOut: Logout or terminal denial
    Backoff --> SignedOut: Logout
    Connecting --> SignedOut: Terminal authentication failure
    Reconciling --> SignedOut: Authorization revoked
```

Show notification and chat connectivity separately from general network status. Reconnecting means delayed real-time updates, not necessarily loss of REST availability. Bounded exponential backoff/jitter, heartbeat watchdog, REST reconciliation and token expiry follow [system/security contracts](SYSTEM_ARCHITECTURE.md). Cleanup aborts fetch, clears timers/listeners and prevents callbacks for a previous identity. A foreground event or reconnect also refreshes count/history; server record IDs/cursors remain authoritative.

Toasts use a polite live region for ordinary events, do not steal focus, and are not the only way to discover important outcomes. Job failure remains in durable history/results. Batch noisy progress announcements and honor reduced motion. Deep links to an event's resource reauthorize through REST before showing details; display a safe unavailable message if permission changed.

## Chat and presence

Chat drawer shows authorized room list, message history, composer, send/retry status, online/typing indicators and independent reconnect state. Server-assigned sender/time is authoritative; render message text safely. A client message ID supports dedupe after uncertain delivery. Do not automatically resend a pending message into a different room or account. On reconnect, obtain a fresh token, resubscribe to still-authorized destinations and reconcile retained history. Exact history endpoint/retention and acknowledgment contract are open for Chapter 19.

Presence expires via server-managed TTL; display unknown/reconnecting during loss of Redis/transport instead of stale online users. Typing/editing signals are throttled and ephemeral. Viewers may chat in authorized rooms but cannot publish product-editing presence. Room revocation clears its messages from UI cache, disables composer, removes subscriptions and gives a concise access-change message. Repeated unauthorized operations stop retries. Backend SEND/SUBSCRIBE/delivery controls remain authoritative regardless of UI state.

## React and state boundaries

| State category | Owner | Rules / trade-off |
|---|---|---|
| Products, KPIs, notifications/count, preferences, retained chat | TanStack Query and typed REST client | Keys include identity/scope and query parameters; clear on logout/account change. Invalidate from mutations/events; avoid duplicate permanent server copies in Zustand. |
| Open panels, temporary selection, ephemeral connection/presence state | Local hooks or narrowly subscribed Zustand store | Local first, shared store only when multiple features coordinate. Reset on identity/branch changes. Do not persist tokens or sensitive drafts. |
| Product form values/errors | React Hook Form + Zod | Draft lifecycle belongs to the dialog; server version travels with edit. Persistence of drafts is not assumed. |
| Theme/locale | Small Context providers; persisted preference through Query | Split stable contexts to limit rerenders. Avoid a global context containing the whole product table. |
| Search/filter/sort/page | Validated URL query state | Parse/normalize allowlisted values, debounce network work, support back/forward; URL remains shareable. |
| Credentials and refresh | Dedicated auth adapter/controller | Memory-only, serialized refresh, no general store/devtools exposure. Transport hooks consume credentials without copying them. |

Proposed structure: `app/` providers/shell; `features/products`, `notifications`, `collaboration`, `preferences`; `shared/ui`, `api` and `realtime`. These directories are planned. Use typed DTOs/event envelopes and discriminated event handling; runtime validation is still required for external data. Domain authorization policy stays in backend services; frontend capabilities improve usability only.

Custom hooks encapsulate subscription/cleanup and retries; effects must tolerate React development remounts without duplicate listeners. Composition and portals support dialogs; avoid premature memoization. Measure render cost before memo/useMemo/useCallback, and consider virtualization only with large-table evidence. Infinite history scrolling offers a load-more fallback and preserves scroll/focus. Lazy-load optional panels with Suspense fallback and error boundaries; render boundaries do not catch API/event-handler failures, which need explicit error handling. Chunk-load recovery offers refresh while warning about unsaved changes.

## Accessibility, localization and recovery acceptance

Target WCAG 2.2 AA; the standard is an acceptance target, not an existing audit result ([W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/)). Use semantic headings/landmarks/table headers, labelled inputs, useful validation summaries, visible focus and keyboard-reachable actions. Trap focus only in modal dialogs, restore it to the trigger and confirm unsaved changes before Escape/close/navigation. Include skip navigation, sufficient contrast, minimum target size checks and reduced motion. Do not announce entire tables after every refresh. Virtualization must preserve accessible row identity and navigation or offer an accessible paginated alternative.

Localize labels, validation and dates/numbers/currency using locale-aware formatting; keep stored timestamps UTC and define display timezone clearly. Thai content must wrap without fixed-width truncation hiding meaning. Shortcuts need discoverable help and must avoid firing in text inputs. Preferences apply optimistically only with rollback/error feedback where persisted.

Offline state disables sensitive writes with an explanation; retain readable cached data and explicit stale status. Retry safe reads with bounds, reconcile before uncertain writes, and never silently queue mutations. Demo-only simulation drawer offers authorized/resettable delay, 500/403, expiry, SSE/WS disconnect, duplicate event, conflict, low stock and job failure; the server must remove/deny these capabilities in production profiles.

Acceptance gates, all pending:

- Chapters 04/08–13: keyboard CRUD and responsive table/dialog flows, server errors, rollback/conflict and scoped KPIs; verify unsaved changes and safe CSV/files.
- Chapters 16–20: two independent users see only intended bell/chat content; read state persists in PostgreSQL; disconnect/duplicate/gap/expiry recovery and stale membership revocation work without duplicate logical entries.
- Chapters 21–24: theme/Thai-English/preferences, cross-tab logout, offline/chunk failure and simulation reset; no token or prior-account cache survives logout.
- Chapters 27–29: Robot Browser uses isolated contexts and assertion waits; API/integration tests cover security. Publish manual keyboard/screen-reader/zoom/contrast findings and measured large-data performance with hardware/load details. No fixed sleeps as synchronization.

Trade-offs: one workspace simplifies navigation but needs careful overlay/focus management; three transports clarify interaction purpose but add lifecycle complexity; virtualized tables improve scale but need accessibility verification. Open UI decisions: final tokens/breakpoints and browser support matrix (04), idle/logout behavior (05/21), bulk atomicity (10), notification retention/read visibility (16), chat history/retry contract (19), and measured virtualization threshold (23). Resolve each before its implementation chapter.
