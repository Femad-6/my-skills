---
name: engineering-rag-and-ir-pipelines
description: "Use when designing, implementing, or debugging RAG knowledge bases, PDF/LaTeX/document ingestion pipelines, hybrid retrieval, deterministic citation/timestamp audits, agent memory ledgers, or legacy-to-IR deterministic compilers in any project."
---

# Engineering RAG, Document Ingestion, Agent Memory & IR Pipelines

Apply battle-tested, zero-bloat architectures for trustworthy retrieval, resilient document parsing, structured long-term memory, and deterministic legacy-to-target compilation.

## Progressive Reference & Verifier Routing

Let `<skill-dir>` be the directory containing this `SKILL.md`. Load only the reference matching your active branch:

| Active Branch / Problem | Disclosed Reference or Tool |
| --- | --- |
| Storage vs. index chunking, content-addressed vector sync, hybrid BM25+RRF, shallow-hit drilldown, bounded Deep Ask, `[K1]` citation audit, or offline golden evals | [RAG Retrieval, Drilldown & Citation Gates](./references/rag-retrieval-and-citation-gates.md) |
| Ingestion security bounds, PDF CMap 2-tier defense + VLM fallback, LaTeX/TikZ/table self-healing, 5D atomic memory + 3-state mounting, or 2-phase Fail-Open archiving | [Document/PDF Ingestion & Memory Control Plane](./references/document-ingestion-and-memory-control.md) |
| Legacy system migration, frozen evidence -> plain-language spec + JSON IR -> compiler, cyclic loop to DAG conversion, or cross-table ontology validators | [Evidence-to-IR Compilers & Ontology Validators](./references/ir-compiler-and-ontology-validation.md) |
| Reusable deterministic audit CLI/module (code-masked citation/timestamp projection, manifest status, GB2312 CMap radar, DAG/reference checks) | `python "<skill-dir>/scripts/rag_and_ir_audit.py" --help` |

## Core Architectural Invariants

### 1. Decouple Lossless Storage from Rebuildable Retrieval Indexes

- Keep canonical document storage lossless and fixed/immutable so edits and exports reconstruct exact source text; run structure-aware heading/fence/section chunking strictly inside a rebuildable index layer.
- Lock embeddings and cached insights to `(chunk_id, sha256(title + body_digest))`. Short-circuit unchanged chunks with zero API calls; when live embedding dimensions diverge from stored vectors (same model alias, swapped backend), re-embed mismatched rows transactionally and emit explicit Fail-Open degradation telemetry rather than silently falling back to lexical-only search.

### 2. Gate Every LLM Output with Deterministic Post-Audit

- **Assign `[K1..Kn]` only after final fusion, dedup, and diversity reranking** so labels remain contiguous and match UI source drawers.
- **Mask code slots before auditing markers**: Replace fenced ` ```...``` ` and inline `` `...` `` spans with placeholders before expanding composite `[K1, K2]` citations or `[MM:SS]` timestamps and intersecting against the retrieved/transcript whitelist.
- **Persist versioned citation manifests**: Store `schemaVersion`, `sourceDocId`, `sourceRevision`, and snippet digest with generated notes; dynamically classify each citation on read as `verified`, `stale_version`, or `missing`, and evaluate golden sets across `labelValid`, `locatorValid`, and `claimSupported` independently.

### 3. Defend Document & PDF Ingestion Without Blind Text Guessing

- Enforce strict input bounds (file size, page count, zip-bomb expansion ratio, encrypted-archive rejection, XXE-safe XML, DNS-resolved public-IP SSRF checks, and secret-file rejection).
- Repair delimiter-slot PDF pseudo-glyphs via structural context statistics while protecting valid CJK vocabulary; when GB2312 Level-1 common-character coverage drops below `65%`, flag `cmap_glyph_corruption` and route selected page ranges to in-place VLM OCR instead of hallucinating content nouns.
- Protect `$...$` math spans and `\|` escapes before splitting Markdown tables, and repair legacy formulas/layouts idempotently on both ingest and read.

### 4. Structure Agent Memory & Cross-System Compilation via Typed IR

- Store distilled knowledge as source-anchored atoms (`method / bottleneck / baseline / idea / constraint` gated by valid `source_doc_ids` and dynamic deduplicated evidence counts) with a 3-state control plane: **Pinned** (always injected), **On-Demand** (hybrid retrieved), and **Archived** (purged from prompt and vector index, retained in ledger).
- Split async LLM post-processing from primary writes (**Two-Phase Lock-Split Fail-Open**): commit raw records inside a short lock, release the lock, then run LLM distillation asynchronously.
- For legacy migrations or multi-table modeling, follow **Frozen Evidence -> Plain-Language Review Markdown + Typed JSON IR -> Deterministic Compiler + Zero-Dep Referential Validator**, converting cyclic approval loops into acyclic DAG state machines and generating each module from clean templates rather than `replaceAll` cloning.

## Completion Criterion

1. Touching RAG/ingestion/memory/IR code includes deterministic offline golden or invariant tests covering the failure mode.
2. `python "<skill-dir>/scripts/rag_and_ir_audit.py" selftest` (or the project's equivalent offline harness gate) exits `0`.

## Rationalization Counter-Table

| Excuse | Reality |
| --- | --- |
| "Add a multi-turn LLM reflection loop to every real-time Q&A request." | Real-time/latency-sensitive paths need zero-LLM deterministic preflights and post-audits; reserve bounded multi-hop (`max_hops=2`) for Deep Ask / synthesis modes. |
| "Use regex replace to guess corrupted Chinese words in broken PDFs." | Guessing content words fabricates facts. Only infer structural delimiter slots statistically; route low-coverage (`< 65%`) CMap scrambles to pixel-level VLM OCR. |
| "Clone an existing flow compiler script and `replaceAll` the module name." | String-cloning leaks sibling navigation buttons, IDs, and copy. Compile each module from its own frozen IR through a parameterized template. |
| "Count `evidenceCount += 1` each time a memory card is re-extracted." | Re-runs inflate counts and deleted docs leave ghost support. Recompute `len(valid_unique_source_doc_ids)` dynamically against live documents. |
