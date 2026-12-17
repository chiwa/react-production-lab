# Contributing

Status: foundation accepted and integrated through [PR #1](https://github.com/chiwa/react-production-lab/pull/1); final completion evidence and tagging follow the release gates. Earlier publication snapshots below are historical. The application, application build scripts and CI do not yet exist; documentation validation tooling is available. Use English for documentation, identifiers, commit messages and review; the planned UI supports Thai and English. Read [AGENTS.md](AGENTS.md), [requirements](docs/REQUIREMENTS.md), [engineering standards](docs/ENGINEERING_STANDARDS.md) and [testing strategy](docs/TESTING_STRATEGY.md).

## Prepare a change

Inspect status, branch, diff and existing work. Identify the chapter, FR/NFR IDs, acceptance checks and dependencies; meet the Definition of Ready in the engineering standards. Keep changes small enough to review and include relevant negative cases. Use synthetic data. Do not commit machine-specific IDE settings, secrets, generated output or test reports; retain source tests, migrations, lockfiles and sanitized environment templates. A gitignore is not a secret scanner and does not untrack files already committed.

Java **21** is required for application compilation, tests, runtime and CI. [.java-version](.java-version) is a portable major-version hint, not a JDK installer or enforcement mechanism. Configure your local IDE SDK/language level to 21 without committing its `.idea/` directory. The local IDE files discovered in this checkout refer to JDK 25 and are intentionally preserved; they do not define the project standard. Chapter 01 must add a Maven wrapper, Java 21 toolchain/enforcer and compiler release 21; Chapter 02 must select a Java 21 backend runtime image. No build command is available today. Exact vendor/patch pins are still open.

## Branches and stacked merge order

Normal chapter work branches from reviewed main as `feature/NN-short-name` (or `fix/NN-short-name` for corrections). A dependent foundation subchapter may be stacked only when its parent and PR base are documented. Keep one reviewable diff per subchapter and merge ancestors before descendants. This is an explicit dependency exception to the roadmap's normal branch-from-main workflow, not permission to bypass review.

Historical pre-publication snapshot on 2026-12-17, using local refs without fetching:

| Ref | Observed commit / relationship | Intended role |
|---|---|---|
| `main`, `origin/main` | `8a8a6ed` bootstrap | Integration target intended for protection; remote protection not verified |
| `origin/feature/00-project-foundation` | `aa7a6a9`, two commits ahead of main | Requirements (`f110cf4`) then roadmap (`aa7a6a9`) baseline |
| `feature/00.3-architecture-design` (then current) | `aa7a6a9`; upstream was `origin/feature/00-project-foundation` | Architecture working tree, no architecture commit or matching remote ref observed at that snapshot |
| `feature/00.4-engineering-standards` | Not created | Proposed dependent branch after the architecture boundary is committed |

Intended review and merge sequence:

1. Foundation baseline PR: `feature/00-project-foundation` → `main`.
2. Architecture PR: `feature/00.3-architecture-design` → foundation branch while stacked, then retarget to `main` after the baseline merge and verify its diff contains only architecture work.
3. Standards PR: `feature/00.4-engineering-standards` → architecture branch while stacked, then retarget to `main` after architecture merges and verify its diff contains only standards/review corrections.

The earlier documentation-only task left both subchapters uncommitted on the architecture branch. The user subsequently authorized committing and pushing them as separate feature branches. Publication separates the 00.3 boundary using carefully selected index contents; references to standards files are added only by the 00.4 commit, so each commit's links resolve independently.

Publication boundary on 2026-12-17:

| Branch | Parent / contents | Upstream and review target |
|---|---|---|
| `feature/00.3-architecture-design` | `6107ea1` on foundation `aa7a6a9`; five architecture documents plus `.gitignore` and `.java-version` | Pushed to matching origin branch; intended PR base is `feature/00-project-foundation` |
| `feature/00.4-engineering-standards` | Created directly from `6107ea1`; the commit introducing these standards adds governance, skills and cross-links | Publish with matching origin upstream; intended PR base is `feature/00.3-architecture-design` |

The architecture branch's inherited foundation upstream was corrected when pushing. The standards branch must likewise track its own remote, not its parent. Upstream tracking and PR base are different: each branch tracks its matching origin branch while a stacked PR targets its parent. Verify remote refs and ancestry after pushing; final task results provide the resulting hashes. No PR creation or merge is part of this publication task.

If a parent is squash-merged, retargeting alone can repeat ancestor commits. Plan a later separately authorized reconciliation, such as a new branch from updated main containing only the child's changes, and re-run checks. This publication must not force-push, rewrite existing history, merge into main or create release tags. Review parent/base diffs for every PR.

## Commits, PRs and review

Use focused Conventional Commit-style messages: `docs: define Chapter 00.4 engineering standards`, `feat(products): add scoped search`, `fix(notifications): reconcile unread count`. Put requirement IDs in the body when useful; do not make messages a substitute for traceability. Never commit credentials or use a broad add-all operation without reviewing every staged path. Before committing, inspect staged diff/status and verify the intended base.

Use the [PR template](.github/pull_request_template.md): state concrete behavior/problem, chapter and requirements, parent PR/base and merge order, design trade-offs, validation evidence, security/data risks, AI assistance and rollback. Link relevant contracts/ADRs, [feature matrix](docs/FEATURE_MATRIX.md) and [progress](docs/PROGRESS.md). Mark unavailable checks as pending with reason; a checked box is an assertion of actual evidence. Review against requirements, not just formatting. Prioritize security, correctness, concurrency, failure recovery and test quality; give file/line evidence and actionable fixes. Address blocking findings, re-run affected checks and obtain human approval before merge. Automated branch protection/CI remain planned until verified remotely.

## Definition of completion

Follow the Definition of Done in the engineering standards. A locally finished document is not a merged chapter. Chapter tags are created only after the roadmap's merge/acceptance gates, and foundation subchapters do not independently imply `chapter-00` is complete. Reports belong in redacted CI artifacts; commit concise evidence links and conclusions rather than generated output. No fabricated pass, coverage percentage, approval or production-readiness claim.

## Chapter 00.4.1 dependency extension

`feature/00.4.1-agent-skills-v2` starts at verified standards checkpoint
`806faf2dffef9a30abf59f25f1c6f6e2e3d8b7c0` (parent `6107ea1`). It has no upstream until
publication is approved. Review target: `feature/00.4-engineering-standards`;
eventual order: foundation → 00.3 → 00.4 → 00.4.1 → later 00.5. Initial V2 authoring withheld publication authorization. The subsequent final approval
authorizes the finalized V2 commit/push with a matching origin upstream and creation of
`feature/00.5-foundation-review` from that verified remote checkpoint. It does not authorize
merge, release tags or history rewriting.

No 00.5 work was found in the inspected local tree/refs or origin heads on 2026-12-17.
If it appears independently, preserve its commits and working changes, review overlapping
AGENTS/skills/docs edits and integrate the approved V2 checkpoint through a separately
authorized normal change. Do not reset/rebase/rewrite 00.5 to fit the stack. After parent
merges, review retargeting and ancestor-free diffs without force-pushing existing history.
At initial V2 authoring, Chapter 00.5 scope was undefined. Its subsequent authorized
scope is foundation consistency review, README, acceptance evidence and release preparation;
application implementation remains out of scope. See [V2 guide](docs/AGENT_SKILLS.md).

## Chapter 00 final integration proposal

The [foundation review plan](docs/FOUNDATION_REVIEW.md) proposes one cumulative final PR
from `feature/00.5-foundation-review` to `main`, preserving the complete ancestor chain
with GitHub's **Create a merge commit** method. This is a proposed consolidation of the
stacked reviews above, not an already-approved merge or a change to normal chapter work.
All ancestor content must receive review; close any ancestor PRs as superseded only after
successful integration. Do not merge those ancestors separately after consolidation.
If independent PR approvals are required, retain the ancestor-first alternative described
in the plan. Neither route uses squash/rebase merging or rewrites feature history.
Commit/push/PR publication, final merge and the later `chapter-00` tag require applicable
human approval. Main protection and allowed merge methods must be checked before choosing
the route; do not disable protection to accommodate it.
