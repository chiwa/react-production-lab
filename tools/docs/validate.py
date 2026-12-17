#!/usr/bin/env python3
"""Read-only repository documentation checks. Exit: 0 pass, 1 findings, 2 setup error."""
from __future__ import annotations

import argparse
from collections import Counter
import json
import os
import tempfile
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

DEFAULT_ROOT = Path(__file__).resolve().parents[2]
CHECKS = ('links', 'fences', 'traceability', 'skills', 'mermaid', 'gitignore', 'routing')
SECTIONS = ('When to use', 'Composition', 'Minimal context', 'Workflow',
            'Decisions and failure handling', 'Verification', 'Output contract', 'Acceptance and review')
EXPECTED_SKILLS = set(('react-development spring-boot-development system-design security-review '
    'code-review sse-development websocket-development robot-framework database-design '
    'event-driven-architecture docker-infrastructure documentation ci-release observability-performance').split())


class SetupError(Exception):
    """A prerequisite is absent or a tool cannot run."""


def git(root: Path, *args: str) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(['git', '-C', str(root), *args], text=True, capture_output=True, check=False)
    except OSError as exc:
        raise SetupError(f'Git unavailable: {exc}') from exc


def markdown_files(root: Path) -> list[Path]:
    result = git(root, 'ls-files', '-z', '--cached', '--others', '--exclude-standard')
    if result.returncode:
        raise SetupError('Run --root against a Git checkout: ' + result.stderr.strip())
    files = []
    for name in sorted(set(result.stdout.split('\0')) - {''}):
        path = root / name
        if path.suffix.lower() == '.md' and path.is_file():
            if not path.resolve().is_relative_to(root.resolve()):
                raise SetupError(f'Refusing Markdown symlink outside checkout: {name}')
            files.append(path)
    return files


FENCE = re.compile(r'^ {0,3}(?:> ?)*(?:(?:[-+*]|\d+[.)]) +)?(`{3,}|~{3,})(.*)$')


def scan_fences(text: str) -> tuple[list[tuple[int, str]], list[tuple[int, str, str]], list[str]]:
    """Return prose, (opening line, language, body) blocks, and fence errors."""
    active = None
    prose, blocks, errors, body = [], [], [], []
    for number, line in enumerate(text.splitlines(), 1):
        match = FENCE.match(line)
        if active:
            marker, length, start, language = active
            if match and match[1][0] == marker and len(match[1]) >= length and not match[2].strip():
                blocks.append((start, language, '\n'.join(body)))
                active, body = None, []
            else:
                body.append(line)
        elif match:
            if match[1][0] == '`' and '`' in match[2]:
                errors.append(f'{number}: invalid backtick in fence info')
            active = (match[1][0], len(match[1]), number, match[2].strip().split(' ', 1)[0])
        else:
            prose.append((number, line))
    if active:
        errors.append(f'{active[2]}: unclosed {active[0] * active[1]} fence')
    return prose, blocks, errors


def headings(text: str) -> set[str]:
    counts: Counter = Counter()
    anchors = set()
    for _, line in scan_fences(text)[0]:
        anchors.update(re.findall(r'<a\s+(?:id|name)=["\']([^"\']+)', line))
        match = re.match(r'^ {0,3}#{1,6}\s+(.+?)\s*#*$', line)
        if match:
            slug = re.sub(r'<[^>]*>', '', match[1]).lower()
            slug = re.sub(r'[^\w\-\s]', '', slug, flags=re.UNICODE).strip().replace(' ', '-')
            count = counts[slug]; counts[slug] += 1
            anchors.add(slug if not count else f'{slug}-{count}')
    return anchors


def link_errors(root: Path, path: Path, text: str) -> tuple[list[str], int]:
    # Conservative Markdown subset: inline/image links and reference definitions.
    # Ignore code; destination grammar handles escaped chars and nested parentheses.
    prose = [(n, re.sub(r'(`+).*?\1', '', line)) for n, line in scan_fences(text)[0]]
    definition = re.compile(r'^ {0,3}\[([^]]+)\]:\s*(?:<([^>]+)>|(\S+))')
    refs, targets, errors = {}, [], []
    for number, line in prose:
        match = definition.match(line)
        if match:
            refs[' '.join(match[1].lower().split())] = match[2] or match[3]
            targets.append((number, match[2] or match[3]))
    inline = re.compile(r'!?\[[^]\n]*\]\(\s*(<[^>]+>|(?:\\.|[^\s()]|\((?:\\.|[^()]|\([^()]*\))*\))+)(?:\s+["\'][^\n]*?["\'])?\s*\)')
    ref_use = re.compile(r'!?\[([^]\n]+)\]\[([^]\n]*)\]')
    for number, line in prose:
        if definition.match(line):
            continue
        targets += [(number, m[1].strip('<>')) for m in inline.finditer(line)]
        for m in ref_use.finditer(line):
            key = ' '.join((m[2] or m[1]).lower().split())
            if key not in refs:
                errors.append(f'{number}: undefined reference [{key}]')
    for number, target in targets:
        target = re.sub(r'\\([() ])', r'\1', target)
        try:
            parsed = urlsplit(target)
        except ValueError:
            errors.append(f'{number}: invalid link destination: {target}')
            continue
        if parsed.scheme or parsed.netloc:
            continue  # Network links intentionally not fetched.
        destination = (root / unquote(parsed.path).lstrip('/') if parsed.path.startswith('/')
                       else path.parent / unquote(parsed.path)) if parsed.path else path
        destination = destination.resolve()
        if not destination.is_relative_to(root.resolve()):
            errors.append(f'{number}: relative link escapes checkout: {target}')
        elif not destination.exists():
            errors.append(f'{number}: missing relative target: {target}')
        elif parsed.fragment and destination.suffix.lower() == '.md':
            if unquote(parsed.fragment) not in headings(destination.read_text(encoding='utf-8')):
                errors.append(f'{number}: missing Markdown anchor: {target}')
    return errors, len(targets)


def traceability_errors(requirements: str, matrix: str) -> tuple[list[str], int]:
    row = re.compile(r'^\|\s*((?:FR|NFR)-\d+)\s*\|(.+)\|\s*$', re.M)
    req = Counter(m[1] for m in row.finditer(requirements))
    coverage = Counter(m[1] for m in row.finditer(matrix))
    errors = []
    if not req:
        errors.append('requirements contain no FR/NFR rows')
    for identity, count in req.items():
        if count != 1:
            errors.append(f'{identity}: {count} baseline rows; expected one')
        if coverage[identity] != 1:
            errors.append(f'{identity}: {coverage[identity]} matrix rows; expected one')
    for identity in coverage.keys() - req.keys():
        errors.append(f'{identity}: matrix ID absent from requirements')
    for match in row.finditer(matrix):
        cells = [c.strip() for c in match[2].split('|')]
        if len(cells) != 3 or not all(cells):
            errors.append(f'{match[1]}: expected nonempty design, chapter and acceptance columns')
    return errors, len(req)


def load_frontmatter(text: str):
    try:
        import yaml
    except ImportError as exc:
        raise SetupError('PyYAML missing; install tools/docs/requirements.txt in an isolated venv') from exc
    class UniqueLoader(yaml.SafeLoader):
        pass
    def unique_mapping(loader, node):
        result = {}
        for key_node, value_node in node.value:
            key = loader.construct_object(key_node)
            if not isinstance(key, str):
                raise ValueError('frontmatter keys must be strings')
            if key in result:
                raise ValueError(f'duplicate frontmatter key: {key}')
            result[key] = loader.construct_object(value_node)
        return result
    UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)
    match = re.match(r'\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)', text, re.S)
    if not match:
        raise ValueError('SKILL.md needs YAML frontmatter bounded by ---')
    try:
        return yaml.load(match[1], Loader=UniqueLoader), text[match.end():]
    except yaml.YAMLError as exc:
        raise ValueError(f'invalid YAML: {exc}') from exc


def skill_errors(name: str, text: str) -> list[str]:
    try:
        data, body = load_frontmatter(text)
    except ValueError as exc:
        return [str(exc)]
    if not isinstance(data, dict):
        return ['frontmatter must be a mapping']
    errors = []
    allowed = {'name', 'description', 'license', 'compatibility', 'metadata', 'allowed-tools'}
    if set(data) - allowed:
        errors.append('unknown frontmatter fields: ' + ', '.join(sorted(set(data) - allowed)))
    value = data.get('name')
    if not isinstance(value, str) or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', value) or len(value) > 64 or value != name:
        errors.append('name must match directory, 1–64 lowercase alphanumeric/hyphen characters, no consecutive/edge hyphens')
    description = data.get('description')
    if not isinstance(description, str) or not 1 <= len(description.strip()) <= 1024:
        errors.append('description must be a nonempty string of at most 1024 characters')
    for field in ('license', 'allowed-tools'):
        if field in data and (not isinstance(data[field], str) or not data[field].strip()):
            errors.append(field + ' must be a nonempty string')
    if 'compatibility' in data and (not isinstance(data['compatibility'], str) or not 1 <= len(data['compatibility'].strip()) <= 500):
        errors.append('compatibility must be a string of 1–500 characters')
    if 'metadata' in data and (not isinstance(data['metadata'], dict) or
        not all(isinstance(k, str) and isinstance(v, str) for k, v in data['metadata'].items())):
        errors.append('metadata must map string keys to string values')
    prose = '\n'.join(line for _, line in scan_fences(body)[0])
    for section in SECTIONS:
        match = re.search(r'^## '+re.escape(section)+r'\s*\n(.*?)(?=^## |\Z)', prose, re.M | re.S)
        if not match or not match[1].strip():
            errors.append('missing/empty project workflow section: ' + section)
    if len(text.splitlines()) >= 500:
        errors.append('entrypoint exceeds project focus limit (keep below 500 lines)')
    return errors


def ignore_errors(root: Path, cases: list[dict]) -> list[str]:
    """Evaluate the maintained root .gitignore in an isolated Git fixture."""
    errors = []
    env = {k: value for k, value in os.environ.items() if not k.startswith('GIT_')}
    env.update(GIT_CONFIG_NOSYSTEM='1', GIT_CONFIG_GLOBAL=os.devnull)
    with tempfile.TemporaryDirectory(prefix='doc-ignore-') as directory:
        isolated = Path(directory)
        (isolated/'.gitignore').write_bytes((root/'.gitignore').read_bytes())
        init = subprocess.run(['git', 'init', '--template=', '-q', str(isolated)], env=env,
                              text=True, capture_output=True, check=False)
        if init.returncode:
            raise SetupError('Cannot initialize isolated gitignore fixture: '+init.stderr.strip())
        for case in cases:
            path = case.get('path', '')
            if not path or Path(path).is_absolute() or '..' in Path(path).parts or type(case.get('ignored')) is not bool:
                errors.append('invalid gitignore assertion: expected relative path and boolean ignored')
                continue
            result = subprocess.run(['git', '-C', str(isolated), '-c', 'core.excludesFile='+os.devnull,
                                     'check-ignore', '--no-index', '-q', '--', path], env=env,
                                    text=True, capture_output=True, check=False)
            if result.returncode not in (0, 1):
                raise SetupError(f'git check-ignore failed for {path}: {result.stderr.strip()}')
            if (result.returncode == 0) != case['ignored']:
                errors.append(f'{path}: expected ignored={case["ignored"]}; check .gitignore order/negation')
    return errors


def markdown_section(text: str, title: str) -> str | None:
    """Read an ATX section without depending on heading level, case or emphasis."""
    found, level, lines = False, 0, []
    for _, line in scan_fences(text)[0]:
        match = re.match(r'^\s{0,3}(#{1,6})\s+(.+?)\s*#*\s*$', line)
        if match:
            heading = re.sub(r'[*_`]', '', match[2]).strip().casefold()
            if found and len(match[1]) <= level:
                break
            if not found and heading == title.casefold():
                found, level = True, len(match[1])
                continue
        if found:
            lines.append(line)
    return '\n'.join(lines) if found else None


EXTERNAL_SKILLS = {'skill-creator'}
SKILL_LINK = re.compile(r'\[([^]\n]+)\]\(\s*<?([^\s)>]+)>?\s*\)')


def skill_references(text: str) -> set[str]:
    """Known names may be plain, emphasized, code or links; explicit unknown IDs fail.

    Arbitrary hyphenated prose is not automatically a skill. Unknown identifiers are
    recognized in inline code or SKILL.md links, the documented declaration forms.
    """
    references = set()
    for name in EXPECTED_SKILLS | EXTERNAL_SKILLS:
        if re.search(r'(?<![\w-])'+re.escape(name)+r'(?![\w-])', text):
            references.add(name)
    for token in re.findall(r'`+([^`\n]+)`+', text):
        if re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', token):
            references.add(token)
    for _, target in SKILL_LINK.findall(text):
        path = Path(unquote(urlsplit(target).path))
        if path.name == 'SKILL.md':
            references.add(path.parent.name)
    return references


def routing_catalog_errors(root: Path, compositions: dict[str, set[str]]) -> list[str]:
    agents = root/'AGENTS.md'
    if not agents.is_file():
        return ['AGENTS.md: routing catalog missing']
    section = markdown_section(agents.read_text(), 'Skill routing and composition')
    if section is None:
        return ['AGENTS.md: Skill routing and composition section missing']
    errors, counts = [], Counter()
    for line in section.splitlines():
        for match in SKILL_LINK.finditer(line):
            label, target = match.groups()
            parsed = urlsplit(target)
            path = Path(unquote(parsed.path))
            if path.name != 'SKILL.md':
                continue
            name = path.parent.name
            counts[name] += 1
            if name not in EXPECTED_SKILLS:
                errors.append(f'AGENTS.md: unknown catalog skill {name}')
                continue
            expected_path = root/'.agents/skills'/name/'SKILL.md'
            if parsed.scheme or parsed.netloc or (root/path).resolve() != expected_path.resolve():
                errors.append(f'AGENTS.md: {name} catalog target must resolve to .agents/skills/{name}/SKILL.md')
            plain_label = re.sub(r'[*_`]', '', label).strip()
            if re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', plain_label) and plain_label != name:
                errors.append(f'AGENTS.md: catalog label {plain_label} disagrees with target {name}')
            # Check explicitly named supports on the entry line, whether list or table.
            supports = skill_references(line[:match.start()]+line[match.end():]) - {name} - EXTERNAL_SKILLS
            for support in sorted(supports):
                if support not in EXPECTED_SKILLS:
                    errors.append(f'AGENTS.md: unknown support {support} for {name}')
                elif support not in compositions.get(name, set()):
                    errors.append(f'AGENTS.md: support {support} not declared in {name} Composition')
    for name in sorted(EXPECTED_SKILLS):
        if counts[name] != 1:
            errors.append(f'AGENTS.md: {name} has {counts[name]} catalog links; expected exactly one')
    return errors


def routing_errors(root: Path, cases: list[dict]) -> list[str]:
    """Validate full static primary coverage/catalog/composition, not live agents."""
    errors, compositions = [], {}
    for name in sorted(EXPECTED_SKILLS):
        path = root/'.agents/skills'/name/'SKILL.md'
        if not path.is_file():
            errors.append(f'{name}: skill manifest missing')
            continue
        section = markdown_section(path.read_text(), 'Composition')
        if section is None or not section.strip():
            errors.append(f'{name}: Composition section missing/empty')
            continue
        references = skill_references(section)
        for reference in sorted(references - EXPECTED_SKILLS - EXTERNAL_SKILLS):
            errors.append(f'{name}: unknown Composition skill {reference}')
        compositions[name] = references & EXPECTED_SKILLS
    errors += routing_catalog_errors(root, compositions)
    if not isinstance(cases, list):
        return errors + ['routing cases must be a list']
    ids, covered = set(), set()
    for index, case in enumerate(cases, 1):
        if not isinstance(case, dict):
            errors.append(f'case {index}: expected an object')
            continue
        identity = case.get('id')
        primary = case.get('primary')
        supports, excludes = case.get('supporting', []), case.get('exclude', [])
        if not isinstance(identity, str) or not identity.strip():
            errors.append(f'case {index}: nonempty string id required')
        elif identity in ids:
            errors.append(f'{identity}: duplicate scenario id')
        else:
            ids.add(identity)
        if not isinstance(case.get('prompt'), str) or not case['prompt'].strip():
            errors.append(f'case {index}: nonempty prompt required')
        if not isinstance(primary, str) or primary not in EXPECTED_SKILLS:
            errors.append(f'case {index}: unknown primary skill {primary!r}')
            continue
        covered.add(primary)
        if not all(isinstance(value, list) and all(isinstance(name, str) for name in value)
                   for value in (supports, excludes)):
            errors.append(f'{identity}: supporting/exclude must be lists of skill names')
            continue
        for name in [*supports, *excludes]:
            if name not in EXPECTED_SKILLS:
                errors.append(f'{identity}: unknown skill {name}')
        selected = [primary, *supports]
        if len(set(selected)) != len(selected) or len(set(excludes)) != len(excludes):
            errors.append(f'{identity}: duplicate skill reference')
        if set(selected) & set(excludes):
            errors.append(f'{identity}: conflicting selected/excluded skill reference')
        for support in supports:
            if support in EXPECTED_SKILLS and support not in compositions.get(primary, set()):
                errors.append(f'{identity}: {support} not declared in {primary} Composition')
    for primary in sorted(EXPECTED_SKILLS - covered):
        errors.append(f'{primary}: missing primary routing coverage')
    return errors

def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=DEFAULT_ROOT)
    parser.add_argument('--checks', nargs='+', choices=CHECKS, default=list(CHECKS))
    parser.add_argument('--node-modules', type=Path, help='Optional existing pinned doc-tool node_modules; no installation performed')
    args = parser.parse_args(argv)
    root = args.root.resolve(); findings = []
    try:
        files = markdown_files(root)
        if not files:
            raise SetupError('No Markdown files found in checkout')
        texts = {path: path.read_text(encoding='utf-8') for path in files}
        if 'fences' in args.checks:
            for path, text in texts.items():
                findings += [f'{path.relative_to(root)}:{error}' for error in scan_fences(text)[2]]
            print(f'fences: checked {len(files)} Markdown files')
        if 'links' in args.checks:
            count = 0
            for path, text in texts.items():
                errors, n = link_errors(root, path, text); count += n
                findings += [f'{path.relative_to(root)}:{error}' for error in errors]
            print(f'links: parsed {count} destinations; resolved local targets/anchors only')
        if 'traceability' in args.checks:
            errors, count = traceability_errors((root/'docs/REQUIREMENTS.md').read_text(), (root/'docs/FEATURE_MATRIX.md').read_text())
            findings += ['docs/FEATURE_MATRIX.md: '+error for error in errors]
            print(f'traceability: checked {count} requirement IDs')
        if 'skills' in args.checks:
            skills = sorted((root/'.agents/skills').glob('*/SKILL.md'))
            actual = {p.parent.name for p in skills}
            if actual != EXPECTED_SKILLS:
                findings.append(f'.agents/skills: expected 14 skills; missing={sorted(EXPECTED_SKILLS-actual)}, unexpected={sorted(actual-EXPECTED_SKILLS)}')
            for path in skills:
                findings += [f'{path.relative_to(root)}:1: {error}' for error in skill_errors(path.parent.name, path.read_text())]
            print(f'skills: checked {len(skills)} manifests and workflow structures')
        if 'gitignore' in args.checks:
            cases = json.loads((Path(__file__).parent/'gitignore_cases.json').read_text())
            findings += ['.gitignore: '+error for error in ignore_errors(root, cases)]
            print(f'gitignore: checked {len(cases)} positive/negative assertions')
        if 'routing' in args.checks:
            cases = json.loads((Path(__file__).parent/'routing_cases.json').read_text())
            findings += ['routing_cases.json: '+error for error in routing_errors(root, cases)]
            print(f'routing: checked {len(cases) if isinstance(cases, list) else 0} static cases, 14-skill primary coverage, AGENTS catalog and Composition consistency (not live execution)')
        if 'mermaid' in args.checks:
            command = ['node', str(Path(__file__).with_name('validate_mermaid.mjs')), '--root', str(root)]
            if args.node_modules:
                command += ['--node-modules', str(args.node_modules.resolve())]
            result = subprocess.run(command, check=False)
            if result.returncode == 2:
                raise SetupError('Mermaid prerequisites unavailable; see tools/docs/README.md')
            if result.returncode:
                findings.append('Mermaid syntax failed; see file/line diagnostics above')
    except (SetupError, OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f'SETUP ERROR: {exc}', file=sys.stderr)
        return 2
    for error in findings:
        print('ERROR: ' + error, file=sys.stderr)
    print(f'{"FAIL" if findings else "PASS"}: {len(findings)} documentation finding(s)')
    return 1 if findings else 0


if __name__ == '__main__':
    sys.exit(main())
