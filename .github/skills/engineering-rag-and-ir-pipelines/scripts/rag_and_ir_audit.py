"""Deterministic audit utilities for RAG citations/timestamps, CJK PDF CMap health, and IR/DAG integrity."""
from __future__ import annotations

import argparse
import json
import re
import sys
from typing import Iterable

FENCED_CODE_RE = re.compile(r'(?ms)^[ \t]*(`{3,}|~{3,}).*?^[ \t]*\1[ \t]*$')
INLINE_CODE_RE = re.compile(r'`[^`\r\n]+`')
CITATION_GROUP_RE = re.compile(r'\[(\s*K\d+(?:\s*[,，、;；]\s*K\d+)*\s*)\]')
SINGLE_CITATION_KEY_RE = re.compile(r'K\d+')
TIMESTAMP_RE = re.compile(r'\[(\d{1,2}:\d{2}(?::\d{2})?)\]')
CJK_UNIFIED_RE = re.compile(r'[\u4e00-\u9fff]')


def mask_code_slots(markdown_text: str) -> tuple[str, list[str]]:
    slots: list[str] = []

    def _stash(match: re.Match[str]) -> str:
        idx = len(slots)
        slots.append(match.group(0))
        return f'\x00CODE_SLOT_{idx}\x00'

    masked = FENCED_CODE_RE.sub(_stash, markdown_text)
    masked = INLINE_CODE_RE.sub(_stash, masked)
    return masked, slots


def restore_code_slots(masked_text: str, slots: list[str]) -> str:
    result = masked_text
    for idx in range(len(slots) - 1, -1, -1):
        result = result.replace(f'\x00CODE_SLOT_{idx}\x00', slots[idx])
    return result


def audit_and_normalize_citations(markdown_text: str, valid_labels: Iterable[str]) -> dict[str, object]:
    whitelist = {label.strip() for label in valid_labels if label.strip()}
    masked, slots = mask_code_slots(markdown_text)
    kept: list[str] = []
    dropped: list[str] = []

    def _replace_group(match: re.Match[str]) -> str:
        keys = SINGLE_CITATION_KEY_RE.findall(match.group(1))
        surviving: list[str] = []
        for key in keys:
            if key in whitelist:
                kept.append(key)
                if key not in surviving:
                    surviving.append(key)
            else:
                dropped.append(key)
        return ''.join(f'[{k}]' for k in surviving)

    cleaned = CITATION_GROUP_RE.sub(_replace_group, masked)
    return {
        'normalized_text': restore_code_slots(cleaned, slots),
        'kept_labels': kept,
        'dropped_labels': dropped,
    }


def audit_timestamps_against_whitelist(markdown_text: str, valid_timestamps: Iterable[str]) -> dict[str, object]:
    whitelist = {ts.strip() for ts in valid_timestamps if ts.strip()}
    masked, slots = mask_code_slots(markdown_text)
    kept: list[str] = []
    dropped: list[str] = []

    def _replace_ts(match: re.Match[str]) -> str:
        ts = match.group(1)
        if ts in whitelist:
            kept.append(ts)
            return match.group(0)
        dropped.append(ts)
        return ''

    cleaned = TIMESTAMP_RE.sub(_replace_ts, masked)
    return {
        'normalized_text': restore_code_slots(cleaned, slots),
        'kept_timestamps': kept,
        'dropped_timestamps': dropped,
    }


def resolve_citation_manifest_entry(
    saved_revision: str,
    saved_snippet_sha256: str,
    current_doc: dict[str, str] | None,
) -> str:
    if current_doc is None:
        return 'missing'
    if current_doc.get('revision') == saved_revision:
        return 'verified'
    if saved_snippet_sha256 and current_doc.get('snippet_sha256') == saved_snippet_sha256:
        return 'verified'
    return 'stale_version'


def is_gb2312_level1_char(ch: str) -> bool:
    try:
        raw = ch.encode('gb2312')
    except UnicodeEncodeError:
        return False
    if len(raw) != 2:
        return False
    lead, trail = raw[0], raw[1]
    return 0xB0 <= lead <= 0xD7 and 0xA1 <= trail <= 0xF9


def assess_cjk_glyph_coverage(text: str, threshold: float = 0.65) -> dict[str, object]:
    cjk_chars = CJK_UNIFIED_RE.findall(text)
    total = len(cjk_chars)
    if total == 0:
        return {'cjk_count': 0, 'level1_ratio': 1.0, 'cmap_glyph_corruption': False}
    level1_hits = sum(1 for ch in cjk_chars if is_gb2312_level1_char(ch))
    ratio = round(level1_hits / total, 4)
    return {
        'cjk_count': total,
        'level1_ratio': ratio,
        'cmap_glyph_corruption': total >= 20 and ratio < threshold,
    }


def verify_dag_and_referential_integrity(
    node_ids: Iterable[str],
    edges: Iterable[tuple[str, str]],
) -> dict[str, object]:
    known = set(node_ids)
    adj: dict[str, list[str]] = {n: [] for n in known}
    dangling: list[tuple[str, str]] = []

    for src, dst in edges:
        if src not in known or dst not in known:
            dangling.append((src, dst))
        else:
            adj[src].append(dst)

    state: dict[str, int] = {n: 0 for n in known}  # 0=unvisited, 1=visiting, 2=done
    cyclic_edges: list[tuple[str, str]] = []

    def _dfs(u: str) -> None:
        state[u] = 1
        for v in adj[u]:
            if state[v] == 1:
                cyclic_edges.append((u, v))
            elif state[v] == 0:
                _dfs(v)
        state[u] = 2

    for node in sorted(known):
        if state[node] == 0:
            _dfs(node)

    return {
        'valid': not dangling and not cyclic_edges,
        'dangling_edges': dangling,
        'cyclic_edges': cyclic_edges,
    }


def _run_selftest() -> int:
    cit = audit_and_normalize_citations(
        '结论见 [K1, K99]，代码示例 `items[K99]` 保持不变。',
        valid_labels=['K1', 'K2'],
    )
    assert cit['normalized_text'] == '结论见 [K1]，代码示例 `items[K99]` 保持不变。'
    assert cit['dropped_labels'] == ['K99']

    healthy = assess_cjk_glyph_coverage('本文提出一种面向长文档检索的结构化分块与引用校验方法，显著降低幻觉率。')
    scrambled = assess_cjk_glyph_coverage('鄄噲嚄嚆嚈嚟嚔嚘嚚嚜嚞嚟嚠嚡嚢嚤嚥嚦嚧嚨嚩嚪嚫嚬嚭嚮嚯嚰')
    assert not healthy['cmap_glyph_corruption']
    assert scrambled['cmap_glyph_corruption']

    dag = verify_dag_and_referential_integrity(['N1', 'N2'], [('N1', 'N2'), ('N2', 'N1'), ('N2', 'N9')])
    assert not dag['valid'] and dag['dangling_edges'] == [('N2', 'N9')] and dag['cyclic_edges'] == [('N2', 'N1')]
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('selftest', help='Run built-in deterministic invariant self-checks.')

    p_cit = sub.add_parser('audit-citations', help='Audit [K1..Kn] markers in UTF-8 text from stdin or --text.')
    p_cit.add_argument('--text', required=True)
    p_cit.add_argument('--valid', nargs='*', default=[])

    p_cmap = sub.add_parser('check-cmap', help='Check CJK GB2312 Level-1 coverage ratio on --text.')
    p_cmap.add_argument('--text', required=True)

    args = parser.parse_args(argv)
    if args.command == 'selftest':
        rc = _run_selftest()
        print('[OK] rag_and_ir_audit selftest passed.')
        return rc
    if args.command == 'audit-citations':
        print(json.dumps(audit_and_normalize_citations(args.text, args.valid), ensure_ascii=False, indent=2))
        return 0
    print(json.dumps(assess_cjk_glyph_coverage(args.text), ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
