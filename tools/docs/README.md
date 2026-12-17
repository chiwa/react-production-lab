# Documentation validation tooling

Maintained, local read-only checks for English repository documentation and skill resources.
These tools validate documentation/tooling, not the planned application. Python 3.12+
and Git are required; use supported Node 24 or 26 for Mermaid. Top-level dependencies are
pinned in requirements.txt/package.json, with transitive Node dependencies in package-lock.json.

## Setup and execution

From the repository root, create an isolated Python environment outside tracked source:

```sh
python3 -m venv /private/tmp/react-lab-doc-tools
/private/tmp/react-lab-doc-tools/bin/python -m pip install -r tools/docs/requirements.txt
npm ci --ignore-scripts --prefix tools/docs
/private/tmp/react-lab-doc-tools/bin/python tools/docs/validate.py --root .
/private/tmp/react-lab-doc-tools/bin/python -m unittest discover -s tools/docs/tests -v
```

Use an appropriate temporary path on other platforms. No command installs application
packages or starts services. Installation needs package-registry access; the validators
make no network requests. Dependencies are not bundled or installed automatically.

Focused checks:

```sh
python3 tools/docs/validate.py --root . --checks links fences traceability gitignore
/private/tmp/react-lab-doc-tools/bin/python tools/docs/validate.py --root . --checks skills
node tools/docs/validate_mermaid.mjs --root .
```

An already-installed **matching** Mermaid 11.17.2/jsdom 27.4.0 directory can be reused
with `--node-modules /absolute/path/to/node_modules` on either runner. This is an optional
explicit input, never an implicit hard-coded developer cache. The default uses tools/docs/node_modules.

Exit codes: **0** all selected checks pass; **1** validation findings with file/line or
rule diagnostics; **2** missing dependency, invalid invocation or unusable checkout.
Tests use disposable local fixtures and make no commits. The unit/adversarial suite
requires PyYAML 6.0.5, Git, supported Node 24 or 26 and the pinned Mermaid/jsdom packages.
Its module preflight stops before any tests when a prerequisite is absent/incompatible,
with explicit pip/npm setup instructions and a failing result; mandatory checks are
never silently skipped. Use the venv Python for unittest and its child processes.
`node tools/docs/validate_mermaid.mjs --check-dependencies` checks Node/package readiness
without scanning diagrams. The unittest suite uses this same probe before running.

## Checks and scope

- `links`: eligible tracked/untracked Markdown from Git, local inline/image destinations,
  full/collapsed reference definitions, percent-encoded paths and basic heading anchors.
  External links are not fetched; links inside fenced/inline code are ignored. Missing
  files/anchors and undefined full/collapsed references fail. Shortcut reference syntax,
  multiline link syntax, MDX, Setext headings and unusual renderer-specific slug rules
  are outside this deliberately documented subset; use simple ATX headings/explicit links.
- `fences`: matching backtick/tilde markers, lengths, list/quote prefixes and closing
  markers; reports the opening line of an unclosed fence. This is not a full Markdown linter.
- `traceability`: exactly one matrix row per baseline FR/NFR, no invented IDs, and
  nonempty design/chapter/acceptance columns. Semantic completeness needs human review.
- `skills`: official frontmatter field/type/name constraints, duplicate-key rejection,
  directory matching, fourteen expected skills, nonempty local workflow sections and
  focused entrypoint size. Section names are a **project convention**, not an Agent
  Skills specification requirement. This check does not prove workflow quality/discovery.
- `mermaid`: all eligible Mermaid fences parsed with the locked parser, including source
  path/opening line on failure. Uses jsdom to support parser dependencies; it does not
  render or visually review diagrams. No diagram execution or remote resources are loaded.
- `gitignore`: forty positive/negative paths in gitignore_cases.json. Copies the maintained
  root .gitignore into a disposable Git fixture, disabling global/system excludes and
  templates. Tests file eligibility without touching IDE files, source index or refs.
- `routing`: fourteen reusable prompts cover all fourteen skills as primaries. Validates
  unique scenario IDs, known/nonconflicting support/exclusion sets, complete primary
  coverage, manifest existence and Composition declarations. The AGENTS routing catalog
  must link each expected skill exactly once, with matching targets/identifier labels
  and consistent explicitly named supports. Missing, duplicate, unknown and inconsistent
  references fail. Links are counted inside the routing section, not by table column or
  exact heading style. Composition accepts known names in plain text, emphasis, inline
  code or links; declare identifiers in code or SKILL.md links to detect unknown names
  without misclassifying ordinary hyphenated prose. Installed `skill-creator` is an
  explicit external support, not a fifteenth repository skill. This is static validation,
  not a live agent invocation or implicit-routing accuracy score.

The full check discovers eligible files through `git ls-files --cached --others
--exclude-standard` and is a **working-tree** check. It is not an index validator; for
commit review export the staged tree to an isolated Git fixture first. Deleted Markdown
is skipped as a file, but references to it fail. It never reads ignored environment files.
Python and Node reject Markdown symlinks escaping the checkout. UTF-8 documents are required.

## Maintenance

Add behavioral fixtures for changed rules. Tests cover valid and invalid links/anchors,
fence variants, missing/duplicate requirement rows, malformed/duplicate skill metadata,
adversarial routing/catalog/composition changes, fail-fast dependency messages, ignore
negation, real Mermaid rejection and CLI exit codes. Keep new generated output
ignored and update pins/lock deliberately, including parser regression checks. The tools
recover useful temporary 00.3/00.4 logic while removing absolute checkout paths, naive
fence counts and working-tree-only reference assumptions from reported commit evidence.
The installed skill-creator quick validator may be run as an additional independent
format check; it is not required for these maintained validators and does not replace
routing exercises.
