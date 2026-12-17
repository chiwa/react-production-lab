"""Behavioral fixtures for documentation tooling; no application behavior is tested."""
from pathlib import Path
import importlib.util
import json
import os
from unittest.mock import patch
import shutil
import subprocess
import tempfile
import sys
import unittest

MODULE = Path(__file__).resolve().parents[1] / 'validate.py'
spec = importlib.util.spec_from_file_location('doc_validate', MODULE)
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)


SETUP_INSTRUCTIONS = (
    "From the repository root: python3 -m venv /private/tmp/react-lab-doc-tools; "
    "/private/tmp/react-lab-doc-tools/bin/python -m pip install -r tools/docs/requirements.txt; "
    "npm ci --ignore-scripts --prefix tools/docs. Then rerun unittest with that venv's Python. "
    "Git and supported Node 24 or 26 are required."
)


def require_test_dependencies():
    """Mandatory prerequisites: fail once before tests, never skip coverage."""
    problems = []
    try:
        import yaml
        if yaml.__version__ != '6.0.5':
            problems.append(f'PyYAML 6.0.5 required; found {yaml.__version__}')
    except ImportError:
        problems.append('PyYAML is missing')
    for executable in ('git', 'node'):
        if not shutil.which(executable):
            problems.append(f'{executable} is missing from PATH')
    if not problems:
        result = subprocess.run(['node', str(MODULE.with_name('validate_mermaid.mjs')),
                                 '--check-dependencies'], capture_output=True, text=True)
        if result.returncode:
            problems.append('Pinned Mermaid/jsdom dependencies unavailable or incompatible: '+result.stderr.strip())
    if problems:
        raise RuntimeError('VALIDATION SETUP ERROR: '+ '; '.join(problems)+'\n'+SETUP_INSTRUCTIONS)


def setUpModule():
    require_test_dependencies()


def skill(body=None, **fields):
    import yaml
    data = {'name': 'sample-skill', 'description': 'Check a sample workflow.'}
    data.update(fields)
    return '---\n' + yaml.safe_dump(data) + '---\n' + (body if body is not None else '\n'.join('## '+s+'\nContent\n' for s in v.SECTIONS))


class MarkdownTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.doc = self.root/'doc.md'
        self.doc.write_text('# Topic\n\n## Repeat\n## Repeat\n')

    def errors(self, text):
        return v.link_errors(self.root, self.doc, text)[0]

    def test_inline_reference_and_encoded_space_targets(self):
        (self.root/'other file.md').write_text('# Other\n')
        self.assertEqual(self.errors('[x](<other file.md#other>) [r][target]\n[target]: other%20file.md'), [])

    def test_missing_target_and_anchor_have_diagnostics(self):
        self.assertIn('missing relative target', self.errors('[x](missing.md)')[0])
        self.assertIn('missing Markdown anchor', self.errors('[x](doc.md#absent)')[0])

    def test_malformed_url_reports_diagnostic(self):
        self.assertIn('invalid link destination', self.errors('[bad](http://[)')[0])

    def test_duplicate_heading_suffix(self):
        self.assertEqual(self.errors('[x](doc.md#repeat-1)'), [])

    def test_nested_destination_parentheses(self):
        (self.root/'thing(one).md').write_text('# A')
        self.assertEqual(self.errors('[x](thing(one).md)'), [])

    def test_undefined_reference(self):
        self.assertIn('undefined reference', self.errors('[x][missing]')[0])

    def test_ignored_code_and_external_urls(self):
        self.assertEqual(self.errors('`[x](missing.md)`\n```md\n[x](missing.md)\n```\n[x](https://example.test)'), [])

    def test_escape_from_root(self):
        self.assertIn('escapes checkout', self.errors('[x](../outside.md)')[0])

    def test_tilde_and_long_outer_fences(self):
        prose, blocks, errors = v.scan_fences('````md\n```inner\n````\n~~~mermaid\nflowchart LR\nA-->B\n~~~')
        self.assertEqual(errors, []); self.assertEqual(len(blocks), 2)
        self.assertEqual(blocks[1][1], 'mermaid')

    def test_wrong_or_short_closer_is_not_accepted(self):
        self.assertIn('unclosed', v.scan_fences('````\nx\n```')[2][0])
        self.assertIn('unclosed', v.scan_fences('```\nx\n~~~')[2][0])

    def test_nested_list_and_quote_fences(self):
        self.assertEqual(v.scan_fences('- ```text\ncontent\n  ```')[2], [])
        self.assertEqual(v.scan_fences('> ~~~\n> text\n> ~~~')[2], [])


class TraceabilityTests(unittest.TestCase):
    req = '| FR-01 | Requirement | Criteria |\n| NFR-01 | Requirement | Criteria |'
    matrix = '| FR-01 | Design | 01 | Evidence |\n| NFR-01 | Design | 02 | Evidence |'

    def test_complete_matrix(self):
        self.assertEqual(v.traceability_errors(self.req, self.matrix), ([], 2))

    def test_missing_duplicate_and_unknown(self):
        errors, _ = v.traceability_errors(self.req, self.matrix.splitlines()[0]+'\n'+self.matrix.splitlines()[0]+'\n| FR-99 | D | 99 | E |')
        self.assertTrue(any('FR-01' in e and '2 matrix' in e for e in errors))
        self.assertTrue(any('NFR-01' in e and '0 matrix' in e for e in errors))
        self.assertTrue(any('FR-99' in e for e in errors))

    def test_empty_acceptance_and_empty_baseline(self):
        self.assertTrue(v.traceability_errors(self.req, self.matrix.replace('Evidence', ''))[0])
        self.assertTrue(v.traceability_errors('', '')[0])


class SkillTests(unittest.TestCase):
    def test_valid_and_optional_spec_fields(self):
        self.assertEqual(v.skill_errors('sample-skill', skill(compatibility='Python 3.12+', metadata={'version': '2.0'}, **{'allowed-tools': 'Read'})), [])

    def test_name_description_and_metadata_types(self):
        for fields in [{'name':'Bad--Name'}, {'description':''}, {'description':'x'*1025}, {'metadata':{'version':2}}, {'allowed-tools':['Read']}]:
            with self.subTest(fields=fields): self.assertTrue(v.skill_errors('sample-skill', skill(**fields)))

    def test_frontmatter_missing_and_duplicate_keys(self):
        self.assertTrue(v.skill_errors('sample-skill', '# No frontmatter'))
        self.assertIn('duplicate', v.skill_errors('sample-skill', '---\nname: sample-skill\nname: other\n---\n')[0])

    def test_empty_and_missing_sections(self):
        self.assertTrue(v.skill_errors('sample-skill', skill(body='## Workflow\n')))

    def test_fenced_heading_does_not_count(self):
        self.assertTrue(v.skill_errors('sample-skill', skill(body='```\n'+''.join('## '+s+'\nContent\n' for s in v.SECTIONS)+'```')))


class RoutingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        source = MODULE.parents[2]
        shutil.copyfile(source/'AGENTS.md', self.root/'AGENTS.md')
        for name in v.EXPECTED_SKILLS:
            target = self.root/'.agents/skills'/name/'SKILL.md'
            target.parent.mkdir(parents=True)
            shutil.copyfile(source/'.agents/skills'/name/'SKILL.md', target)
        self.cases = json.loads(MODULE.with_name('routing_cases.json').read_text())

    def errors(self):
        return v.routing_errors(self.root, self.cases)

    def edit(self, path, old, new):
        path = self.root/path
        text = path.read_text(); self.assertIn(old, text)
        path.write_text(text.replace(old, new))

    def test_all_fourteen_primaries_and_catalog_are_consistent(self):
        self.assertEqual({case['primary'] for case in self.cases}, v.EXPECTED_SKILLS)
        self.assertEqual(self.errors(), [])

    def test_missing_primary_coverage(self):
        self.cases = self.cases[1:]
        self.assertTrue(any('missing primary routing coverage' in e for e in self.errors()))

    def test_missing_catalog_link(self):
        self.edit('AGENTS.md', '[react-development](.agents/skills/react-development/SKILL.md)', 'react-development')
        self.assertTrue(any('react-development has 0 catalog links' in e for e in self.errors()))

    def test_duplicate_catalog_link(self):
        link = '[react-development](.agents/skills/react-development/SKILL.md)'
        self.edit('AGENTS.md', link, link+' '+link)
        self.assertTrue(any('react-development has 2 catalog links' in e for e in self.errors()))

    def test_unknown_catalog_skill(self):
        self.edit('AGENTS.md', '.agents/skills/react-development/SKILL.md', '.agents/skills/invented-skill/SKILL.md')
        self.assertTrue(any('unknown catalog skill invented-skill' in e for e in self.errors()))

    def test_inconsistent_catalog_label_and_target(self):
        self.edit('AGENTS.md', '[react-development](.agents/skills/react-development/SKILL.md)', '[react-development](.agents/skills/ci-release/SKILL.md)')
        self.assertTrue(any('disagrees with target' in e for e in self.errors()))

    def test_wrong_catalog_path(self):
        self.edit('AGENTS.md', '.agents/skills/react-development/SKILL.md', '../.agents/skills/react-development/SKILL.md')
        self.assertTrue(any('catalog target must resolve' in e for e in self.errors()))

    def test_catalog_support_must_be_declared(self):
        self.edit('AGENTS.md', 'API changes: spring-boot-development;', 'API changes: ci-release;')
        self.assertTrue(any('support ci-release not declared in react-development' in e for e in self.errors()))

    def test_inconsistent_case_support(self):
        self.cases[0]['supporting'] = ['database-design']
        self.assertTrue(any('not declared in react-development Composition' in e for e in self.errors()))

    def test_duplicate_support_and_case_id(self):
        self.cases[0]['supporting'] *= 2
        self.cases.append(dict(self.cases[1]))
        errors = self.errors()
        self.assertTrue(any('duplicate skill reference' in e for e in errors))
        self.assertTrue(any('duplicate scenario id' in e for e in errors))

    def test_unknown_primary_and_support(self):
        self.cases[0]['primary'] = 'invented-skill'
        self.cases[1]['supporting'] = ['unknown-support']
        errors = self.errors()
        self.assertTrue(any('unknown primary' in e for e in errors))
        self.assertTrue(any('unknown skill unknown-support' in e for e in errors))

    def test_selected_excluded_conflict(self):
        self.cases[0]['exclude'] += ['react-development']
        self.assertTrue(any('conflicting selected/excluded' in e for e in self.errors()))

    def test_missing_and_unknown_composition(self):
        self.edit('.agents/skills/react-development/SKILL.md', '`robot-framework`', '`invented-skill`')
        self.assertTrue(any('unknown Composition skill invented-skill' in e for e in self.errors()))
        self.edit('.agents/skills/react-development/SKILL.md', '## Composition', '## Other')
        self.assertTrue(any('Composition section missing/empty' in e for e in self.errors()))

    def test_missing_manifest(self):
        (self.root/'.agents/skills/react-development/SKILL.md').unlink()
        self.assertTrue(any('react-development: skill manifest missing' in e for e in self.errors()))

    def test_markdown_style_is_not_the_routing_contract(self):
        self.edit('AGENTS.md', '## Skill routing and composition', '### **SKILL ROUTING AND COMPOSITION**')
        path = self.root/'AGENTS.md'
        path.write_text('\n'.join(line.strip(' |') if '.agents/skills/' in line and '](' in line else line
                                  for line in path.read_text().splitlines())+'\n')
        for skill_path in (self.root/'.agents/skills').glob('*/SKILL.md'):
            text = skill_path.read_text().replace('## Composition', '### *COMPOSITION*')
            for name in v.EXPECTED_SKILLS:
                text = text.replace('`'+name+'`', name)
            skill_path.write_text(text)
        self.assertEqual(self.errors(), [])

    def test_fenced_catalog_links_are_not_real_entries(self):
        self.edit('AGENTS.md', '## Skill routing and composition',
                  '## Skill routing and composition\n\n```md\n[bad](.agents/skills/invented-skill/SKILL.md)\n```')
        self.assertEqual(self.errors(), [])

    def test_malformed_route_shapes_have_diagnostics_not_tracebacks(self):
        for bad in [None, {}, [None], [{'id': [], 'primary': []}],
                    [{'id': 'bad', 'primary': 'react-development', 'supporting': 'robot-framework'}]]:
            with self.subTest(bad=bad):
                self.assertTrue(v.routing_errors(self.root, bad))


class DependencyTests(unittest.TestCase):
    def test_missing_yaml_fails_before_any_tests_with_setup_guidance(self):
        result = subprocess.run([sys.executable, '-S', str(Path(__file__))], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('PyYAML is missing', result.stderr)
        self.assertIn('pip install -r tools/docs/requirements.txt', result.stderr)
        self.assertIn('Ran 0 tests', result.stderr)
        self.assertNotIn('OK', result.stderr)

    def test_missing_node_fails_early_instead_of_skipping(self):
        with tempfile.TemporaryDirectory() as directory:
            os.symlink(shutil.which('git'), Path(directory)/'git')
            env = dict(os.environ, PATH=directory)
            result = subprocess.run([sys.executable, str(Path(__file__))], env=env, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('node is missing from PATH', result.stderr)
        self.assertIn('npm ci --ignore-scripts --prefix tools/docs', result.stderr)
        self.assertIn('Ran 0 tests', result.stderr)
        self.assertNotIn('skipped', result.stderr.lower())

    def test_missing_git_has_actionable_preflight_message(self):
        original = shutil.which
        with patch.object(shutil, 'which', side_effect=lambda name: None if name == 'git' else original(name)):
            with self.assertRaisesRegex(RuntimeError, 'git is missing from PATH'):
                require_test_dependencies()

    def test_missing_node_packages_are_setup_errors(self):
        with patch.object(subprocess, 'run', return_value=subprocess.CompletedProcess([], 2, '', 'Missing pinned Mermaid')):
            with self.assertRaisesRegex(RuntimeError, 'npm ci --ignore-scripts --prefix tools/docs'):
                require_test_dependencies()


class IntegrationTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup); self.root=Path(self.temp.name)
        subprocess.run(['git','init','-q',str(self.root)], check=True)
        (self.root/'doc.md').write_text('# Good\n')
        (self.root/'.gitignore').write_text('node_modules/\n.env\n*.jar\n!**/.mvn/wrapper/maven-wrapper.jar\n')

    def test_gitignore_negation_and_failure(self):
        cases=[{'path':'.env','ignored':True},{'path':'backend/.mvn/wrapper/maven-wrapper.jar','ignored':False}]
        self.assertEqual(v.ignore_errors(self.root,cases), [])
        self.assertTrue(v.ignore_errors(self.root,[{'path':'.env','ignored':False}]))

    def test_ignore_assertions_are_independent_of_local_excludes(self):
        (self.root/'.git/info').mkdir(exist_ok=True)
        (self.root/'.git/info/exclude').write_text('source.md\n')
        global_config=self.root/'global-config'
        excludes=self.root/'global-excludes'; excludes.write_text('source.md\n')
        global_config.write_text('[core]\n excludesFile = '+str(excludes)+'\n')
        with patch.dict(os.environ, {'GIT_CONFIG_GLOBAL': str(global_config)}):
            self.assertEqual(v.ignore_errors(self.root,[{'path':'source.md','ignored':False}]), [])

    def test_cli_exit_zero_one_two(self):
        base=[sys.executable,str(MODULE),'--root',str(self.root),'--checks','links','fences']
        result=subprocess.run(base,capture_output=True,text=True); self.assertEqual(result.returncode,0,result.stderr)
        (self.root/'doc.md').write_text('[broken](missing.md)\n```\n')
        result=subprocess.run(base,capture_output=True,text=True); self.assertEqual(result.returncode,1,result.stderr)
        self.assertIn('doc.md:1',result.stderr)
        result=subprocess.run(base[:3]+[str(self.root/'not-a-checkout')]+base[4:],capture_output=True,text=True)
        self.assertEqual(result.returncode,2,result.stderr)

    def test_mermaid_rejects_bad_syntax_and_missing_dependency(self):
        script=MODULE.with_name('validate_mermaid.mjs')
        modules=MODULE.parent/'node_modules'
        result=subprocess.run(['node',str(script),'--root',str(self.root),'--node-modules',str(self.root/'absent')],capture_output=True,text=True)
        self.assertEqual(result.returncode,2,result.stderr)
        (self.root/'doc.md').write_text('```mermaid\nflowchart LR\nA-->B\n```\n')
        command=['node',str(script),'--root',str(self.root)]
        result=subprocess.run(command,capture_output=True,text=True); self.assertEqual(result.returncode,0,result.stderr)
        (self.root/'doc.md').write_text('> ~~~mermaid\n> flowchart LR\n> A-->B\n> ~~~\n')
        result=subprocess.run(command,capture_output=True,text=True); self.assertEqual(result.returncode,0,result.stderr)
        (self.root/'doc.md').write_text('```mermaid\nthis is not a diagram\n```\n')
        result=subprocess.run(command,capture_output=True,text=True); self.assertEqual(result.returncode,1,result.stderr)
        self.assertIn('doc.md:1',result.stderr)


if __name__ == '__main__': unittest.main()
