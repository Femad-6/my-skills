# RAG Retrieval, Deep Section Drilldown & Deterministic Citation Gates

## 1. Latency-Tiered Harness Architecture

Match harness overhead to path latency sensitivity:

- **Real-time / Low-TTFT Paths**: Zero extra LLM hops; attach only deterministic preflight status checks, stream `<think>...</think>` tag state-machine filtering (preserving partial prefixes across chunk boundaries), and sub-millisecond post-generation citation projection.
- **Configuration & Index Layer**: Provide explicit 3-way preflight probes (endpoint connectivity, live vector dimension parity, stale/missing chunk count) and surface Fail-Open hybrid-to-BM25 degradation in response telemetry.
- **Deep Ask & Multi-Doc Synthesis**: Use bounded 2-hop retrieval (`max_hops = 2`) with a sufficiency short-circuit when Hop 1 already covers all query facets, plus structure-preserving section sampling (`sample_document_by_sections`) for long documents.

## 2. Hybrid Retrieval, Post-Dedup `[K1]` Labeling & Scope Visibility

1. **Content-Addressed Incremental Sync & Split-Brain Self-Healing**:
   - Key vector rows by `(chunk_id, revision)` where `revision = sha256(title + '\0' + body_digest)`.
   - Compute set difference `missing_or_changed` so unchanged corpora trigger `0` embedding calls.
   - If a user switches models behind the same alias causing `stored_dims != query_vector.size`, include mismatched rows in the re-embed batch and purge異-dimension rows inside the same transaction.
2. **RRF + Diversity + Late Labeling**:
   - Fuse BM25 lexical hits and cosine dense hits (`sim >= 0.30`) via Reciprocal Rank Fusion (`k = 60`).
   - Deduplicate by whitespace-normalized content fingerprint and apply per-document diversity decay (`1 + 0.35 * doc_rank_within_results`) so one verbose file does not monopolize top-K.
   - Assign `[K1]..[Kn]` **only after** final filtering and ordering.
3. **Explicit Scope Telemetry**:
   - Distinguish "selected scope (`N` docs in workspace/notebook)" from "retrieved & cited scope (`M <= limit` top chunks)" in UI badges so users never confuse retrieval top-K with lost workspace selection.

## 3. Cracking the "Shallow Title-Hit Trap" on Long / Cross-Lingual Docs

When a Chinese query hits an English paper's translated or matched title, naive BM25/dense top-K often returns 6 chunks from the Abstract/Introduction while missing experimental tables in Section 4–5:

1. **H1 Breadcrumb Denoising (`leaf_section_heading`)**: Strip repeated top-level document title prefixes from chunk breadcrumbs during section-intent scoring so every chunk does not score equally on the paper title.
2. **Quantitative Signal Density Reranking**: When deep/experimental intent is detected (metrics, ablation, hyperparameters, tables, architecture details), boost deeper sections by formula (`$...$`), Markdown table (`|---|`), and numeric/unit density — zero extra LLM calls.
3. **Three-Slot Context Protection**: Assemble final context slots as `[Lead Anchor (Abstract/Overview)] + [Reserved Deep-Section Drilldown Slots] + [General RRF Candidates]` so deep evidence cannot be truncated out.

## 4. Code-Slot Masking + Versioned 3-Axis Citation Manifests

1. **Code-Slot Masking Before Marker Projection**:
   - Extract fenced code blocks and inline code spans into indexed placeholders (`\x00CODE_0\x00`) so array indexing like `arr[K1]` or regex examples inside code are never altered.
   - Normalize composite citations (`[K1, K3]`, `[K1、K2]`) into atomic `[K1][K3]` badges, drop any label outside the turn's retrieved whitelist, and restore code slots verbatim.
   - Apply the exact same pattern to meeting/audio transcript timestamps (`[12:34]`), projecting against observed transcript time-anchor ranges.
2. **Versioned Citation Manifests (`note_citation_manifests`)**:
   - Persist `{schemaVersion: 1, label, docId, docRevision, chunkId, snippetSha256}` alongside saved AI notes (and include the table in backup/restore manifests).
   - On read, resolve each badge dynamically:
     - `verified`: `docId` exists and `currentRevision == docRevision` (or `snippetSha256` still matches).
     - `stale_version`: `docId` exists, content changed since note generation.
     - `missing`: source document was deleted.
   - Legacy notes without a manifest use heuristic title/snippet matching rendered explicitly with an `unverified_candidate` style.
3. **Offline Golden Evals & 3-Axis Verification**:
   - Maintain a zero-API JSON golden suite testing recall/MRR/nDCG, follow-up routing regex ordering, and 3 independent citation axes: `labelValid` (syntax & whitelist), `locatorValid` (target page/section/offset resolves), and `claimSupported` (numeric/factual claim matches source span, catching "valid `[K1]` badge attached to mutated numbers").
