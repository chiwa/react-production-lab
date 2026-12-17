# Chapter 00.5 — Foundation Review and Release Preparation

Status: foundation deliverables human-approved, conditional on successful verification and
repository merge requirements; commit/push/PR, merge-commit integration and the final
annotated tag are authorized at their gates. Date: 2026-12-17. No application release, deployed environment or
runtime verification is implied. Requirements: NFR-06,09–10; all FR-01–20 and NFR-01–10
retain their future acceptance through the [feature matrix](FEATURE_MATRIX.md).

## Review outcome and scope

The user reports Agent Skills V2 final acceptance with zero outstanding findings.
This pass preserves all 14 approved workflows and their validator/test sources unchanged.
Requirements, roadmap, stack, system/security/UI architecture, matrix, standards, testing,
skills, contribution workflow, security policy and progress were reviewed for consistency.
Author self-review supports the foundation handoff; it is not independent human security
acceptance, branch-protection verification or Chapter 00 completion.

| ID / severity | Static evidence and impact | Resolution / verification |
|---|---|---|
| C-001 / Low, resolved | README described initial bootstrap; stack/system/contribution headers and V2 readiness text predated documentation tooling or the now-defined 00.5 scope. Readers could confuse documentation test availability with absent application tests, or treat historical scope as current. Locations: README.md:9, docs/TECH_STACK.md:3, docs/architecture/SYSTEM_ARCHITECTURE.md:7, CONTRIBUTING.md:3, docs/AGENT_SKILLS.md discovery/readiness sections. | Refresh landing page/status text and explicitly label historical V2 observations; record publication and current scope in PROGRESS. Inspect diff, preserve approved skills/requirements and rerun maintained validators. |

No Critical, High or Medium consistency finding was identified. No finding reopens an
approved architecture choice. Pending implementation ADRs are not defects in a
foundation whose purpose includes making those dependencies visible.

## Verified dependency chain

Direct origin branch/tag listing and local parent/ancestry checks on 2026-12-17 confirm:

```mermaid
flowchart LR
    M[main: 8a8a6ed] --> Q[Requirements: f110cf4]
    Q --> F[Foundation roadmap: aa7a6a9]
    F --> A[00.3 architecture: 6107ea1]
    A --> E[00.4 standards: 806faf2]
    E --> V[00.4.1 V2: 37cd5c9]
    V --> R[00.5 branch at same checkpoint; edits uncommitted]
```

Foundation origin branch: `feature/00-project-foundation` at `aa7a6a9`.
Subsequent remote branches match their chapter labels above. The full verified V2 SHA is
`37cd5c95d2e1778a4fe2ff742dfca7ab6ebc21e0`, parent
`806faf2dffef9a30abf59f25f1c6f6e2e3d8b7c0`. V2 tracks its matching origin branch.
At the pre-publication inspection, `feature/00.5-foundation-review` had that exact HEAD,
no new commits and no upstream.
Origin has no 00.5 branch or release tag at inspection. No commits/refs were modified.

## Acceptance and handoff

- [x] Canonical requirements/roadmap and all 30 matrix rows retain future acceptance.
- [x] Design separates REST commands/queries, SSE notifications and STOMP chat/presence.
- [x] Discovery/JWKS, JWT checks, RBAC/ABAC, stream expiry and inbound/outbound message
  policy are explicit; bearer/BFF and other pending ADRs remain pending.
- [x] Java 21 is the documented application standard; ignored local IDE state is preserved.
- [x] Existing 14 skills and static routing/composition contracts remain unchanged.
- [x] README distinguishes authored/locally checked resources from planned application work.
- [x] Chapter 01 scope and remaining decision owners are documented in the
  [implementation preparation plan](CHAPTER_01_PLAN.md).
- [x] User acceptance of the foundation deliverables recorded, conditional on successful
  final verification and repository merge requirements; no runtime assurance implied.
- [x] Approved publication, merge through PR #1 and post-merge validation completed.
- [x] Post-merge completion evidence prepared for its own documentation PR.
- [ ] Final evidence PR merged, final main revalidated and annotated `chapter-00` tag verified.

Actual local validation commands, counts and evidence limits are recorded in
[PROGRESS](PROGRESS.md#chapter-005--foundation-final-review).
The unchecked items prevent claiming Chapter 00 complete. Runtime builds, Robot,
container integration, scans and performance tests are not applicable to this docs-only
change and remain planned application acceptance, not passing checks or waivers.

## Historical final PR preparation

Prepare the following as a GitHub PR after explicit publication approval; **no PR has
been created or posted by this task**. Review the full diff against main, including the
ancestor commits, rather than only the final 00.5 diff.

**Title:** `Chapter 00 — Project Foundation`

**Head/base:** `feature/00.5-foundation-review` → `main`.

**Problem and result:** Main contains only bootstrap. This cumulative foundation PR adds
requirements/roadmap, architecture/security/UI design, engineering/testing/governance,
14 agent workflows and deterministic documentation tooling, then finalizes the portfolio
README and implementation handoff. All application capabilities remain planned.

**Scope and traceability:** Chapter 00, NFR-06,09–10; the matrix maps all 30 requirements to
owning chapters/design and future observable acceptance. See stack/architecture, standards,
progress and this review for open dependencies. No application or infrastructure code.

**Dependencies and review:** Includes baseline `f110cf4`/`aa7a6a9`, architecture `6107ea1`,
standards `806faf2`, V2 `37cd5c9` and the future approved 00.5 commit. Merge using a merge
commit, preserving those exact ancestor identities. List any existing PRs and human
approvals before publishing; PR inventory and repository protection have not been inspected.

**Validation:** Use the latest 00.5 table in PROGRESS for actual working-tree validator and
44-test suite results. Before publication validate the staged export again and record the
resulting head SHA. Application builds/integration/Robot/security/load gates: not run,
application absent. CI enforcement: planned, not verified. Do not check staged-file or
human-approval boxes until those steps actually occur.

**Risks and AI assistance:** Pending ADRs, absent app/runtime evidence and unverified GitHub
settings are explicit. Documentation and review were AI-assisted using documentation and
code-review workflows; humans own design/security acceptance and merge decisions.

**Rollback and release:** No runtime deployment/data migration. Revert a problematic
approved documentation change through a new reviewed commit. If the entire merge must be
undone, review a merge-revert and its effect on future reintroduction; never reset shared
main or move an existing tag. `chapter-00` denotes a foundation documentation checkpoint,
not a deployable application release.

## Approved integration strategy

Recommended **only after human approval**: consolidate into the single final PR above and
use **Create a merge commit**. All foundation tips are ancestors of V2, so one reviewed
merge preserves the dependency order and commits without repeating them in separate PRs.
Retain feature refs until integration is verified. Close ancestor PRs as superseded after
the merge, with a link to the final PR; do not merge them again. This consolidation is an
explicit proposed exception to the normal ancestor-first PR sequence in CONTRIBUTING.

Before proceeding, verify the latest origin refs, required checks/review and allowed merge
methods. If main advances, review its changed files and mergeability again. Resolve any
conflict through an authorized normal merge into the feature branch and rerun checks;
no rebase, squash, cherry-pick recreation or force-push of this approved chain. If repository
policy requires linear history or disables merge commits, stop for a maintainer decision;
do not weaken protection to implement this proposal.

Alternative if separate PR approvals are required: baseline → 00.3 → 00.4 → V2 → 00.5,
each using a merge commit. After each parent merge, retarget the next PR to main and
verify its remaining diff contains only its own work. Do not combine this approach with
merging the same cumulative PR afterward. Never squash an ancestor and then blindly
retarget a descendant, which can reintroduce already-reviewed changes.

## Publication runbook and approval gates

These commands are a **future runbook**, not executed by this task. Obtain approval for
commit/push first, then publication/merge/tag as applicable. From the repository root:

```sh
git switch feature/00.5-foundation-review
git status --short --branch
git fetch --no-tags origin
git merge-base --is-ancestor origin/feature/00.4.1-agent-skills-v2 HEAD
git diff origin/feature/00.4.1-agent-skills-v2 --stat
```

After validation, explicitly stage only the eight reviewed documentation paths:

```sh
git add -- README.md CONTRIBUTING.md docs/TECH_STACK.md docs/AGENT_SKILLS.md docs/PROGRESS.md docs/architecture/SYSTEM_ARCHITECTURE.md docs/FOUNDATION_REVIEW.md docs/CHAPTER_01_PLAN.md
git diff --cached --check
git diff --cached --stat
git diff --cached
```

Export and validate the index as described in tools/docs/README.md before committing;
working-tree checks alone do not validate the staged tree. Then, after that gate passes:

```sh
git commit -m "docs: finalize chapter 00 project foundation"
git push --set-upstream origin feature/00.5-foundation-review
git ls-remote --heads origin refs/heads/feature/00.5-foundation-review
git rev-list --left-right --count HEAD...@{upstream}
git log --oneline origin/main..HEAD
git diff origin/main...HEAD --stat
```

Publish the PR through GitHub using the draft above, inspect the final head SHA and all
required reviews/checks, and use **Create a merge commit** after merge approval. GitHub CLI
is not installed in the inspected environment; no CLI PR/merge command is assumed available.
For maintainers whose repository policy explicitly permits local merge/push instead, the
equivalent merge commands below require the same completed PR/review/check gates and a
fresh, clean main; prefer the GitHub PR method so enforcement is visible:

```sh
git switch main
git pull --ff-only origin main
git merge --no-ff --no-edit origin/feature/00.5-foundation-review
git push origin main
```

Use **one** merge route. After integration, verify main contains the approved V2 and 00.5
commits, rerun documentation checks and update/review progress on main through the normal
workflow. Only after human final acceptance and separate tag approval: ensure no existing
`chapter-00` tag, create an annotated `chapter-00` on the reviewed final main SHA and push
that exact tag. Tag creation is authorized only after those acceptance gates; it has not occurred at
pre-publication preparation. Chapter 01 starts from that
accepted main; see its preparation plan for remaining version/build gates.

## Final acceptance authorization and repository inspection

The user approved Chapter 00 deliverables and the exact commit/PR above, preserving all
ancestor identities and historical branches. Final verification, repository policies and
post-merge evidence remain mandatory; no review/check bypass is authorized. This section
supersedes earlier preparation-only permission statements without claiming operations
that have not yet occurred.

GitHub inspection: no existing PRs; merge commits allowed; automatic branch deletion off.
Main reports `protected: false` and required checks disabled/empty. Repository rulesets
(including parent rulesets) are empty. The detailed branch-protection endpoint returned
403 for the integration, so no detailed admin configuration was read; the branch endpoint
and ruleset listing provide the stated effective observations. PR-specific checks,
reviews and mergeability must still be inspected after publication and before merging.
No settings were changed. Missing application CI remains planned, not passing CI.

After the foundation merge, pull main, validate its exact source and preserved ancestry,
and publish completion evidence through a separate documentation PR. Review/check that
PR under the same requirements, merge without rewriting ancestors, then validate final
main and create the annotated `chapter-00` tag. The final task report and evidence-PR
record will identify the final main SHA and remote tag verification; no self-referential
commit/tag hash is invented in this pre-publication document.

## Post-merge completion evidence

[PR #1 — Chapter 00 — Project Foundation](https://github.com/chiwa/react-production-lab/pull/1)
merged using Create a merge commit. Source `2f08fd09356dde3c40624bbc6fcac4737cf43800`
was integrated as `a9629d2590db85c0cc3c577745f0903230fbe592`, preserving the six original
foundation commits and historical feature branches. No squash/rebase/force-push, settings
change or fabricated GitHub review occurred. User acceptance is the human approval source;
GitHub review submissions and requested reviewers were empty, and no required check or
ruleset policy was configured. PR mergeability was true/clean with no unresolved threads,
zero check runs and zero statuses. The zero-status combined state was pending, not an
executing or passing CI job.

On pulled main at `a9629d2`, clean status and the two merge parents were verified, all six
foundation commits passed ancestry checks, the full documentation validator passed
(37 Markdown files, 259 destinations, 30 requirements, 14 skills/routes, eight diagrams,
40 ignore assertions), and all 44 tests passed without skips. Commands and environment
are recorded in PROGRESS. This separate evidence update is reviewed through a normal PR
before the final annotated tag. Its merge, final-main revalidation and tag verification
are reported in the evidence PR/task outcome; the tag is not claimed already created here.
All runtime capabilities and Chapter 01 implementation remain planned.
