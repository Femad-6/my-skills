"""Unit tests for rag_and_ir_audit.py."""
from __future__ import annotations

import importlib.util
from pathlib import Path
import unittest

SCRIPT_PATH = Path(__file__).resolve().parents[1] / 'scripts' / 'rag_and_ir_audit.py'
SPEC = importlib.util.spec_from_file_location('rag_and_ir_audit', SCRIPT_PATH)
MOD = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MOD)


class RagAndIrAuditTests(unittest.TestCase):
    def test_citation_audit_preserves_fenced_and_inline_code(self) -> None:
        md = (
            '实验精度提升了 12% [K1, K2, K8]。\n'
            '行内代码 `matrix[K8]` 不应被删改。\n'
            '```python\n'
            'val = lookup[K8, K9]\n'
            '```\n'
        )
        out = MOD.audit_and_normalize_citations(md, ['K1', 'K2'])
        self.assertIn('实验精度提升了 12% [K1][K2]。', out['normalized_text'])
        self.assertIn('`matrix[K8]`', out['normalized_text'])
        self.assertIn('val = lookup[K8, K9]', out['normalized_text'])
        self.assertEqual(out['dropped_labels'], ['K8'])

    def test_timestamp_audit_strips_hallucinated_anchors_only_outside_code(self) -> None:
        md = '关键结论出现在 [03:15] 与伪造的 [99:59]，代码 `[99:59]` 保留。'
        out = MOD.audit_timestamps_against_whitelist(md, ['03:15'])
        self.assertEqual(out['normalized_text'], '关键结论出现在 [03:15] 与伪造的 ，代码 `[99:59]` 保留。')
        self.assertEqual(out['dropped_timestamps'], ['99:59'])

    def test_manifest_resolution_states(self) -> None:
        self.assertEqual(MOD.resolve_citation_manifest_entry('rev1', 'shaA', None), 'missing')
        self.assertEqual(
            MOD.resolve_citation_manifest_entry('rev1', 'shaA', {'revision': 'rev1', 'snippet_sha256': 'shaX'}),
            'verified',
        )
        self.assertEqual(
            MOD.resolve_citation_manifest_entry('rev1', 'shaA', {'revision': 'rev2', 'snippet_sha256': 'shaB'}),
            'stale_version',
        )

    def test_cjk_cmap_radar_distinguishes_prose_from_glyph_scramble(self) -> None:
        prose = MOD.assess_cjk_glyph_coverage('通过混合检索与结构化分块机制，知识库在长文档问答场景下保持稳定召回。')
        scramble = MOD.assess_cjk_glyph_coverage('鄄噲嚄嚆嚈嚟嚔嚘嚚嚜嚞嚟嚠嚡嚢嚤嚥嚦嚧嚨嚩嚪嚫嚬嚭嚮嚯嚰')
        self.assertFalse(prose['cmap_glyph_corruption'])
        self.assertGreater(prose['level1_ratio'], 0.85)
        self.assertTrue(scramble['cmap_glyph_corruption'])

    def test_dag_and_referential_validator_catches_cycles_and_dangling_edges(self) -> None:
        ok = MOD.verify_dag_and_referential_integrity(['A', 'B', 'C'], [('A', 'B'), ('B', 'C')])
        self.assertTrue(ok['valid'])

        bad = MOD.verify_dag_and_referential_integrity(['A', 'B'], [('A', 'B'), ('B', 'A'), ('B', 'GHOST')])
        self.assertFalse(bad['valid'])
        self.assertEqual(bad['dangling_edges'], [('B', 'GHOST')])
        self.assertEqual(bad['cyclic_edges'], [('B', 'A')])


if __name__ == '__main__':
    unittest.main()
