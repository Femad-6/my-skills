"""Offline checks. Fixtures are retained in the OS temp directory; no deletion."""
import shutil
import hashlib
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import yaml

ROOT = Path(__file__).resolve().parents[1]


class MetadataTests(unittest.TestCase):
    def test_imported_snapshots_match_recorded_hashes(self):
        manifest = json.loads((ROOT / 'skill-sources.json').read_text(encoding='utf-8'))
        snapshots = (manifest['imports'] + manifest.get('upstream_updates', [])
                     + manifest.get('manual_merges', []))
        for item in snapshots:
            directory = ROOT / item['destination']
            for relative, expected in item['files'].items():
                with self.subTest(skill=item['name'], file=relative):
                    actual = hashlib.sha256((directory / relative).read_bytes()).hexdigest()
                    self.assertEqual(actual, expected)

    def test_all_skills_have_valid_unique_metadata(self):
        names = set()
        paths = list((ROOT / '.github/skills').glob('*/SKILL.md'))
        paths += list((ROOT / 'optional-skills').glob('*/SKILL.md'))
        for path in paths:
            with self.subTest(skill=str(path.relative_to(ROOT))):
                text = path.read_text(encoding='utf-8-sig')
                self.assertTrue(text.startswith('---\n'))
                data = yaml.safe_load(text.split('---', 2)[1])
                self.assertEqual(data['name'], path.parent.name)
                self.assertIsInstance(data['description'], str)
                self.assertTrue(data['description'].strip())
                self.assertNotIn(data['name'], names)
                names.add(data['name'])

    def test_sync_has_no_delete_operation(self):
        text = (ROOT / 'scripts/sync-skills.ps1').read_text().lower()
        self.assertNotIn('remove-item', text)
        self.assertNotIn('rmdir', text)

    def test_x_api_success_is_never_replayed_when_quota_exhausted(self):
        text = (ROOT / '.github/skills/x-api/SKILL.md').read_text(encoding='utf-8')
        block = next(b.split('```', 1)[0] for b in text.split('```python\n')[1:]
                     if 'def rate_limit_aware' in b.split('```', 1)[0])
        scope = {}
        exec(compile(block, '<x-api example>', 'exec'), scope)
        calls = []

        def send():
            calls.append('sent')
            return SimpleNamespace(status_code=201, headers={
                'x-rate-limit-remaining': '0' if len(calls) == 1 else '1',
                'x-rate-limit-reset': '0'})

        with patch.object(scope['time'], 'sleep'):
            response = scope['rate_limit_aware'](send)()
        self.assertEqual(response.status_code, 201)
        self.assertEqual(calls, ['sent'])


@unittest.skipUnless(shutil.which('pwsh'), 'PowerShell 7 required')
class SyncTests(unittest.TestCase):
    def setUp(self):
        self.fixture = Path(tempfile.mkdtemp(prefix='my-skills-check-'))
        self.source = self.fixture / 'source'
        self.target = self.fixture / 'target'
        (self.source / 'demo').mkdir(parents=True)
        (self.source / 'demo/SKILL.md').write_text('source', encoding='utf-8')
        (self.source / 'demo/reference.txt').write_text('reference', encoding='utf-8')
        self.target.mkdir()

    def run_sync(self, *flags, skill='demo', source=None):
        return subprocess.run([
            shutil.which('pwsh'), '-NoProfile', '-File',
            str(ROOT / 'scripts/sync-skills.ps1'), '-SourceDir', str(source or self.source),
            '-TargetDir', str(self.target), '-SkillName', skill, *flags,
        ], capture_output=True, text=True, encoding='utf-8', errors='replace')

    def test_preview_does_not_write(self):
        result = self.run_sync()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(list(self.target.iterdir()), [])

    def test_apply_copies_support_files_and_preserves_target_only_files(self):
        (self.target / 'custom.txt').write_text('custom', encoding='utf-8')
        result = self.run_sync('-Apply')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((self.target / 'custom.txt').read_text(), 'custom')
        self.assertEqual((self.target / 'demo/reference.txt').read_text(), 'reference')

    def test_conflicts_block_every_write_until_explicit_overwrite(self):
        (self.target / 'demo').mkdir()
        (self.target / 'demo/SKILL.md').write_text('customized', encoding='utf-8')
        result = self.run_sync('-Apply')
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.target / 'demo/reference.txt').exists())
        self.assertEqual((self.target / 'demo/SKILL.md').read_text(), 'customized')
        result = self.run_sync('-Apply', '-Overwrite')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((self.target / 'demo/SKILL.md').read_text(), 'source')
        self.assertEqual(self.run_sync('-Apply').returncode, 0)

    def test_path_traversal_and_overlapping_roots_are_rejected(self):
        self.assertNotEqual(self.run_sync('-Apply', skill='../demo').returncode, 0)
        self.assertNotEqual(self.run_sync('-Apply', source=self.target).returncode, 0)
        self.assertEqual(list(self.target.iterdir()), [])

    def test_whatif_does_not_write(self):
        result = self.run_sync('-Apply', '-WhatIf')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(list(self.target.iterdir()), [])

    def test_parent_file_conflict_blocks_all_writes(self):
        (self.source / 'demo/docs').mkdir()
        (self.source / 'demo/docs/info.txt').write_text('support', encoding='utf-8')
        (self.target / 'demo').mkdir()
        (self.target / 'demo/docs').write_text('custom file', encoding='utf-8')
        result = self.run_sync('-Apply', '-Overwrite')
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.target / 'demo/SKILL.md').exists())
        self.assertEqual((self.target / 'demo/docs').read_text(), 'custom file')

    def test_nested_roots_are_rejected(self):
        self.assertNotEqual(self.run_sync('-Apply', source=self.fixture).returncode, 0)
        self.assertEqual(list(self.target.iterdir()), [])

    def test_linked_destination_is_rejected(self):
        import os
        if os.name != 'nt':
            (self.target / 'demo').symlink_to(self.source / 'demo', target_is_directory=True)
        else:
            def ps_quote(path):
                return "'" + str(path).replace("'", "''") + "'"
            result = subprocess.run([
                shutil.which('pwsh'), '-NoProfile', '-Command',
                'New-Item -ItemType Junction -Path ' + ps_quote(self.target / 'demo')
                + ' -Target ' + ps_quote(self.source / 'demo'),
            ], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
        result = self.run_sync('-Apply', '-Overwrite')
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual((self.source / 'demo/SKILL.md').read_text(), 'source')


if __name__ == '__main__':
    unittest.main()
