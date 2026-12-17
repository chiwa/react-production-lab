# Agent Skills Engineering V2 — Chapter 00.4.1

Status: authored/refactored instructions and documentation-only validation tooling;
application capabilities and application CI remain planned. Requirements: NFR-06,08–10,
with domain FR/NFR mapping in each entrypoint and the [feature matrix](FEATURE_MATRIX.md).
Use [AGENTS](../AGENTS.md) for phase guards/governance and primary/supporting routing,
[standards](ENGINEERING_STANDARDS.md) for conventions and
[validator usage](../tools/docs/README.md) for maintained commands/dependencies.

## Format, progressive disclosure and source boundaries

Reviewed official sources on 2026-12-17: [Agent Skills specification](https://agentskills.io/specification)
and [OpenAI Build skills](https://learn.chatgpt.com/docs/build-skills), plus the installed
skill-creator guidance. Skills use name/description frontmatter and optional string
metadata; focused SKILL.md instructions point to resources only where needed. The eight
workflow sections are local conventions, not an upstream required schema. This applies
the specification; it does not claim an upstream skills-ref certification run.

Historical V2 authoring observation (2026-12-17): the then-active integration supported
explicit skill selection and repository skill discovery. That session's
provided catalog listed the original twelve repo skills at `.agents/skills/`.
The two added skills, ci-release and observability-performance, were not observed
in a refreshed catalog. Manual loading by explicit name plus path was the verified
fallback: read that SKILL.md before using its workflow. Automatic hot discovery of
the additions remained unverified. No global installation, invocation restriction or config
change is needed. Source behavior is described in [OpenAI Build skills](https://learn.chatgpt.com/docs/build-skills).

Each skill states trigger/nontrigger boundaries, primary/supporting composition, minimal
context, ordered execution, failure decisions, verification, output and review acceptance.
Technical knowledge stays in domain workflows; repeated phase/publication restrictions
moved to AGENTS. New skills and templates do not silently accept candidate Boot versions,
auth transports, retention, outbox ordering or deployment commands still pending ADRs.

## Resource inventory and ownership

| Resource | Load only when |
|---|---|
| [ADR template](../.agents/skills/system-design/assets/adr-template.md) | Recording a material architectural decision |
| [Code review report](../.agents/skills/code-review/assets/review-report.md) | Reporting correctness/regressions |
| [Security report](../.agents/skills/security-review/assets/security-report.md) | Reporting threats/control exposure |
| [Shared severity/finding contract](../.agents/skills/code-review/references/severity.md) | Classifying review findings; security references the same rubric |
| [Maintained tooling](../tools/docs/README.md) | Validating docs, metadata, diagrams or ignore rules |

Code review owns correctness, data integrity, lifecycle and test sufficiency. Security
review owns attacker paths, trust, credentials and authorization/exposure. They can
compose with a domain specialist and share one root-cause finding ID via cross-reference.
Every finding records file/1-based line, severity/evidence, trigger, impact, recommendation
and verification; an unverified risk stays a question. Neither substitutes for human approval.

## Representative routing exercises

Method: author manually selects one primary from each request, then reads that workflow
and adds supports only for a stated boundary. These are **instruction dry runs**, not
application execution or an independent multi-agent/model routing benchmark. Each row
records the selection and the concrete workflow handoff. A static validator cannot prove
that an integration will make the same implicit choice in future prompts.
The reusable inputs and expected routes are in
[routing_cases.json](../tools/docs/routing_cases.json); the maintained `routing` check
now covers every skill as primary and verifies each requested support against the
primary's Composition, plus exactly one valid catalog link per skill in AGENTS. It
rejects missing/duplicate/unknown/inconsistent references. This validates declared
contracts statically; the original seven manual dry runs below remain distinct evidence.

| Request exercised | Primary / supports | Workflow result and observable handoff |
|---|---|---|
| Product form with keyboard validation and a Browser acceptance case | react-development / robot-framework | Identify form/query/URL state owners, check installed React peers, model server-field errors and 409; request deterministic keyboard/form assertions with isolated Browser context. No backend skill unless contract changes. |
| Java 21 REST endpoint with scoped uniqueness and transaction handling | spring-boot-development / database-design | Define DTO/status/error contract, inspect selected Boot BOM, scope queries before counts, delegate constraint/version/rollback tests to PostgreSQL. No invented Maven run when backend is absent. |
| Product transaction committing audit and outbox with crash/duplicate recovery | database-design / event-driven-architecture | DB owns atomic commit and rollback; event skill defines relay/consumer ordering, ack-after-durable-effects, retry/DLQ and crash-after-publish dedupe. Pending relay strategy remains proposed. |
| SSE gap after Redis loss plus unread bell recovery | sse-development / event-driven-architecture, react-development | Parse split frames, schedule idle expiry, recover durable cursor gaps/history/count; lossy wake-up is a hint, UI dedupes and reconciles. No claim that streamed means read. |
| Audit revoked WebSocket room subscribers for unauthorized delivery | security-review / websocket-development | Security traces attacker/member policy and outbound exposure; WS supplies destination/interceptor/expiry/eviction mechanics. Report S finding only with evidence and negative case; no duplicate C finding. |
| Robot API test with two branch identities and hidden credentials | robot-framework / security-review | Choose API directory/tags, fixture isolation, explicit status/body and bounded waits; security reviews auth fixture/redaction and nonrecipient assertions. Raw SSE assertions need a protocol helper. |
| CI release review for untrusted PR permissions and schema-safe rollback | ci-release / security-review, database-design, observability-performance | Trace PR input to privileges, verify real gate/provenance evidence, review data rollback and smoke signals. With no workflows/hosting, output a readiness plan and blockers, not a release or command pass. |

The final correction extends the static scenario inventory with these seven primaries:

| Scenario | Primary / supports | Declared handoff checked |
|---|---|---|
| Chat reconnect and multi-tab presence acceptance | websocket-development / robot-framework | Fresh-token resubscription and TTL behavior to isolated Browser assertions |
| Kafka duplicate consumer effects | event-driven-architecture / database-design | Durable effect/dedupe transaction before acknowledgment |
| Java 21 image packaging and promotion | docker-infrastructure / spring-boot-development, ci-release | Packaging/runtime boundary and immutable promotion evidence |
| Branch-policy cache/invalidation ADR | system-design / security-review, event-driven-architecture | Proposed decision, threat exposure and event recovery trade-offs |
| Lost-update/rollback diff review with trust changes | code-review / security-review | Correctness findings separated from exposure findings |
| Traceability and validator documentation correction | documentation / code-review | Evidence update and targeted tooling regression review |
| Measured product-list latency and N+1 queries | observability-performance / database-design, spring-boot-development | Reproducible measurements, fetch/query plan and service observations |

These added cases are static composition fixtures, not additional live agent runs.

Near misses: a notification history REST-only edit routes to spring-boot-development,
not sse-development; an ordinary chat reconnect implementation routes to
websocket-development, not security-review primary; a wording-only doc correction uses
documentation, not system-design. These choices follow the entrypoint exclusions and
AGENTS table. Adding supporting expertise is not a request to load every skill.

## Review findings addressed

The earlier skills repeated foundation guards and broad read-all context, lacked a stable
output contract and mixed implementation versus dedicated review triggers. V2 centralizes
those guards, adds scoped routing and progressive resources, and makes evidence limits
explicit. Domain workflows now include API-error/render-error separation and React peers;
Java 21/BOM/error status/observability; migration/schema validation, precision and N+1;
container context/multi-stage/runtime/isolation/budgets; event envelopes/order/acks/DLQ;
frame parsing/idle expiry/recovery; inbound/outbound STOMP policy; and Robot tags/waits/
identity/redaction. The new CI and observability skills supply actionable review/measurement
steps while keeping future commands conditional on selected tooling.

## Dependency and Chapter 00.5 readiness

Verified base: `806faf2dffef9a30abf59f25f1c6f6e2e3d8b7c0`, parent `6107ea1`.
No 00.5 branch or local work was observed in local refs, working-tree inspection or
origin heads at initial inspection on 2026-12-17. Initial authoring withheld publication;
subsequent final approval authorizes the V2 commit/push and creation of a dependent
foundation-review branch. Publication evidence is recorded in PROGRESS.
Intended review order remains foundation → 00.3 → 00.4 → 00.4.1 → subsequent 00.5.
If 00.5 appears independently from 00.4, preserve it, review overlap in AGENTS/docs/skills
and integrate the approved V2 checkpoint in a separate authorized change; never reset,
rebase or rewrite it merely to match this stack. Before ancestors merge, target parent
branches for review; after merge, retarget and inspect ancestor-free diffs.

At initial V2 authoring the roadmap did not define a 00.5 subchapter scope. The subsequent
[foundation final review](FOUNDATION_REVIEW.md) defines documentation acceptance and release
preparation within Chapter 00; it does not authorize an application skeleton.
Runtime/build/security/load acceptance and pending ADRs remain future work. Actual tooling checks and limitations are recorded in [PROGRESS](PROGRESS.md).
