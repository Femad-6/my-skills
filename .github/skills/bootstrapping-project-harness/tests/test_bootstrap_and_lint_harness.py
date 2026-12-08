"""Unit tests for bootstrap_and_lint_harness.py."""
from __future__ import annotations

import importlib.util
from pathlib import Path
import tempfile
import unittest

SCRIPT_PATH = Path(__file__).resolve().parents[1] / 'scripts' / 'bootstrap_and_lint_harness.py'
SPEC = importlib.util.spec_from_file_location('bootstrap_and_lint_harness', SCRIPT_PATH)
MOD = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MOD)


class BootstrapAndLintHarnessTests(unittest.TestCase):
    def test_scaffold_and_lint_roundtrip_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            created = MOD.scaffold_harness(
                repo_root=root,
                project_name='DemoRepo',
                verify_cmd='python -m unittest',
                skill_name='guarding-core-contracts',
            )
            self.assertGreaterEqual(len(created), 6)
            report = MOD.lint_harness(repo_root=root, run_tests=True)
            self.assertEqual(report['skill_count'], 1)
            self.assertLessEqual(report['agents_md_lines'], MOD.MAX_AGENTS_MD_LINES)
            self.assertEqual(report['skills'][0]['unit_tests_run'], 1)

    def test_refuses_overwrite_without_force(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'AGENTS.md').write_text('# Existing\n', encoding='utf-8')
            with self.assertRaises(FileExistsError):
                MOD.scaffold_harness(root, 'DemoRepo', 'pytest')

    def test_rejects_oversized_agents_md_and_force_load_syntax(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            MOD.scaffold_harness(root, 'DemoRepo', 'pytest', skill_name='core-gate')
            (root / 'AGENTS.md').write_text('line\n' * 125, encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'line count'):
                MOD.lint_harness(repo_root=root)

            (root / 'AGENTS.md').write_text('See @.github/skills/core-gate/SKILL.md now.\n', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'forbidden @path'):
                MOD.lint_harness(repo_root=root)

    def test_rejects_broken_relative_links_and_non_sdo_description(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            MOD.scaffold_harness(root, 'DemoRepo', 'pytest', skill_name='core-gate')
            skill_md = root / '.github' / 'skills' / 'core-gate' / 'SKILL.md'
            original = skill_md.read_text(encoding='utf-8')

            skill_md.write_text(original.replace('Use when ', 'Helpful guide for '), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, "must start with 'Use when '"):
                MOD.lint_harness(repo_root=root)

            skill_md.write_text(original + '\nBroken [missing](./references/nope.md)\n', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'broken relative link'):
                MOD.lint_harness(repo_root=root)

    def test_runs_multiple_skills_with_identical_test_filenames_without_collision(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            MOD.scaffold_harness(root, 'DemoRepo', 'pytest', skill_name='skill-alpha')
            MOD.scaffold_harness(root, 'DemoRepo', 'pytest', skill_name='skill-beta', force=True)
            report = MOD.lint_harness(repo_root=root, run_tests=True)
            self.assertEqual(report['skill_count'], 2)
            self.assertEqual([s['unit_tests_run'] for s in report['skills']], [1, 1])


if __name__ == '__main__':
    unittest.main()
