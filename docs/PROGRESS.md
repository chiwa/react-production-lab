# Project Progress

Snapshot: 2026-12-17. This is an evidence ledger, not a completion checklist. Traceability: [requirements](REQUIREMENTS.md), [roadmap](ROADMAP.md), [feature matrix](FEATURE_MATRIX.md), [engineering standards](ENGINEERING_STANDARDS.md) and [testing strategy](TESTING_STRATEGY.md). All FR-01–20 runtime capabilities remain **planned**.

## Status vocabulary

| State | Meaning |
|---|---|
| Planned | Specified in requirements/design; no implementation evidence |
| Authored | Documentation/instructions exist; review/merge may still be pending |
| Implemented | Application/configuration code exists at linked paths/commit; not necessarily verified |
| Verified | Required checks passed with dated environment/report evidence |
| Chapter complete | Required acceptance, human review, merge and progress/tag gates in the roadmap are satisfied |

Documentation validation verifies the documents only. It cannot promote an application capability to implemented/verified. Historical source checks and local self-review are not human approval or CI.

## Foundation ledger

Subchapter labels 00.1/00.2 below identify the observed requirements/roadmap deliverables; the top-level roadmap defines Chapter 00 as their combined foundation milestone.

| Deliverable | Observed evidence | Status / remaining gate |
|---|---|---|
| Bootstrap | `8a8a6ed` on local `main`/`origin/main` | Repository initialized; no app scaffold |
| 00.1 requirements | `f110cf4`, [REQUIREMENTS](REQUIREMENTS.md) | Authored/committed on unmerged foundation baseline; baseline human review pending |
| 00.2 roadmap | `aa7a6a9`, [ROADMAP](ROADMAP.md) | Authored/committed on unmerged foundation baseline; merge/approval pending |
| 00.3 architecture | `6107ea1`: [Stack](TECH_STACK.md), [feature matrix](FEATURE_MATRIX.md), [system](architecture/SYSTEM_ARCHITECTURE.md), [security](architecture/SECURITY_ARCHITECTURE.md), [UI](architecture/UI_DESIGN.md) | Authored, committed and pushed to its feature branch; human design/security review and merge pending |
| 00.3 review corrections | [.gitignore](../.gitignore), [.java-version](../.java-version), [CONTRIBUTING](../CONTRIBUTING.md) | Ignore rules/Java 21 hint in `6107ea1`; branch workflow in the standards commit; local IDE files preserved |
| 00.4 standards and governance | [AGENTS](../AGENTS.md), [CONTRIBUTING](../CONTRIBUTING.md), [SECURITY](../SECURITY.md), [engineering](ENGINEERING_STANDARDS.md), [testing](TESTING_STRATEGY.md), this ledger, [PR template](../.github/pull_request_template.md) | Authored for the commit introducing this ledger on `feature/00.4-engineering-standards`; human review/merge pending; no CI workflow configured |
| 00.4 reusable skills | Twelve linked skills in [AGENTS](../AGENTS.md), under `.agents/skills/` | Included in the standards commit; metadata/content validation recorded below; no application automation implied |
| Chapter 00 overall | Above deliverables | In progress; no foundation completion/tag or human approval claimed |
| Chapters 01–30 | [Roadmap](ROADMAP.md) | Planned; no application/build/test/CI/infrastructure implementation |

## Git dependency and publication snapshot

Before publication, `feature/00.3-architecture-design` was at `aa7a6a9`, incorrectly tracking the foundation upstream, and both subchapters were uncommitted. The user's subsequent instruction explicitly authorized separate commits and feature-branch pushes. `git ls-remote --heads origin` and `git fetch --no-tags origin` confirmed foundation `aa7a6a9` and main `8a8a6ed`, with neither feature branch present before publication. GitHub PR/protection settings were not inspected.

Architecture commit `6107ea19872475f445dd53add0988b1e2a3fcef3` has parent `aa7a6a9` and was pushed successfully to `origin/feature/00.3-architecture-design`, correcting its upstream. The current standards branch was created directly from that architecture commit. The commit introducing this ledger adds only standards/governance, skills and their cross-links; its hash is obtained from Git after creation rather than embedded circularly in its own contents. The final publication report records the standards push result and remote-hash verification.

Intended merges into main, in order: foundation baseline, then 00.3 architecture, then 00.4 standards. Each descendant targets its parent for stacked review and is retargeted/diff-checked after that parent merges. Full parent/base rules are in [CONTRIBUTING](../CONTRIBUTING.md). Commit/push authorization does not imply architecture/security approval or chapter completion. No PR, merge, release tag, force-push or history rewrite is authorized/performed by this publication task.

## Historical Chapter 00.4 authoring validation evidence

Checks executed locally on 2026-12-17 against the uncommitted working tree:

| Check | Actual result / limit |
|---|---|
| Skill metadata/content | All 12 passed the installed skill-creator `quick_validate.py` function and YAML name/directory/description plus six required-section checks. PyYAML 6.0.5 was installed only in `/private/tmp/react-lab-00.4-validation`; no project dependency was added. |
| Markdown links/fences/traceability | Python check passed across 27 Markdown files: 199 relative links resolve, code fences are balanced and all 30 FR/NFR rows occur exactly once. Whitespace and table delimiters checked; no application test is implied. |
| Mermaid | Existing temporary `/private/tmp/react-lab-docs-validation/validate.mjs` with Mermaid 11.17.2 parsed all six architecture diagrams. Syntax verified; no rendered visual inspection claimed. |
| Ignore behavior | `git check-ignore --no-index` assertions passed for 20 ignored paths and 20 eligible paths, covering IDE files, secrets, build/dependency/report output, nested Maven wrapper JAR, source suites/fixtures, lockfiles, skill/template files and sanitized environment templates. |
| Preservation and Java baseline | SHA-256 checks against a pre-edit snapshot confirm existing `.idea/` files, requirements and the three architecture docs are byte-identical. `.java-version` equals 21. Local IDE JDK 25 selection remains untouched and ignored. |
| Git/whitespace review | Tracked diff and new-file whitespace checked; HEAD remains `aa7a6a9`, main remains `8a8a6ed`, branch/upstream unchanged. New files are untracked; nothing staged. |
| Manual content review | Reviewed requirement/status consistency, Java 21 guidance, default-deny security, stream cleanup/revocation, durable event/replay behavior and parent-first branch rules. This is author self-review, not independent human approval. |

The default sandbox could not create `.agents/` directories; a scoped approved write created exactly the requested skill files. The initial temporary PyYAML installation attempt failed due to sandbox DNS restrictions; the scoped retry succeeded. These tooling events do not indicate application verification. No application build, Robot acceptance, security scan, container integration or load test is available/run. Human architecture/security approval, remote branch protection and CI enforcement remain pending.

## Publication validation — 2026-12-17

The approved publication validates the **Git index**, not just files in the checkout: each relative reference must exist in that commit's staged tree. The architecture commit passed with seven changed paths, eight Markdown files and 32 index-only relative links. The standards commit preparation passed with 23 changed paths, 27 Markdown files, 199 index-only relative links and all twelve skill metadata/required-section checks. Both trees preserve the 30 unique requirement rows and all six Mermaid diagrams parsed from index-exported content.

Staged whitespace, explicit file scope and targeted credential-signature checks passed with no matches; this is not a full secret scanner or runtime security test. No IDE files, environment secrets, dependencies, temporary validation tools or generated reports were staged. The architecture push succeeded and configured its matching upstream. The final task report records the standards commit hash, push outcome and direct origin-ref/ancestry verification; those operations occur after this commit's contents are prepared. Both subchapters still require human design/security review and ancestor-first merge; application capabilities remain planned.

## Outstanding decisions and next gates

| Decision / action | Owner chapter / required evidence |
|---|---|
| Review stacked feature branches and eventual ancestor-first merges | Foundation review; retain separate commits, verify parent/base/upstream, and obtain human design/security/merge approval |
| Local IDE SDK refers to JDK 25; select 21 locally when developing | Developer setup; IDE files ignored/preserved, not changed here |
| Java vendor/21 patch, Maven wrapper, Node/Python/dependency/container pins and Boot/tool compatibility | 01–02; Java 21 build and genuine dependency/integration reports |
| Bearer/BFF transport, CONNECT CSRF integration, canonical issuer, idle/token lifetime, revocation freshness and API test token provisioning | 02,05–06,19; transport ADR and positive/negative tests |
| Policy races/caching/invalidation, notification cursor commit ordering, visibility and retention | 06,15–18,20; PostgreSQL concurrency/replay/revocation tests |
| Bulk atomicity, file storage/scanning, import checkpoint/cancel semantics | 10,13–14; contracts and partial-failure acceptance |
| Outbox ordering/retry/dead-letter/replay, chat durability/history/retention and multi-instance budgets | 15,19–20; crash/duplicate/recovery evidence |
| CI tool/rule versions, supported browsers, artifact access/retention, scan policy and branch protection | 03–04,25,27–30; real CI reports and remote configuration verification |
| Dedicated private security contact/reporting availability and supported release policy | Before release; maintainer confirmation, no response SLA assumed |
| Hosting/secrets/TLS, backups/restore, observability budgets and rollback | 26,30; reviewed ADRs and operational drills |

AI assistance: documentation, local skills and review corrections were drafted with Codex using skill-creator guidance. Local validation and self-review are recorded as such; humans retain design/security acceptance and merge authority. No real credentials or customer data were used.
