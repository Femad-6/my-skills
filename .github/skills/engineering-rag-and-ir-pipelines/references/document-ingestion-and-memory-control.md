# Document/PDF Ingestion Defense & Structured Memory Control Plane

## 1. Ingestion Security & Resource Guardrails

Enforce deterministic pre-parse boundaries on every imported file or URL:

- **Secret & Credential Exclusion**: Reject `.env*`, SSH private keys (`id_rsa`), `credentials.json`, and `secrets.json`; redact inline key assignments (`[REDACTED]`) only in indexed text without mutating user source files.
- **Size & Archive Bomb Caps**: Cap single files (e.g., `20 MB`), PDF pages (`300` pages), extracted characters (`500,000` chars), and uncompressed `.docx`/`.xlsx`/`.pptx`/`.epub` zip streams (`50 MB`); reject encrypted zip entries (`flag_bits & 1`).
- **XML & SSRF Safety**: Reject `<!DOCTYPE` and `<!ENTITY` declarations before XML parsing; resolve target URL hostnames via DNS and block loopback, link-local, RFC1918 private, and metadata IPs before HTTP fetch.

## 2. Academic PDF, Dual-Column & LaTeX Self-Healing Pipeline

1. **Two-Tier Chinese PDF CMap Corruption Defense**:
   - **Tier 1 (Statistical Delimiter-Slot Inference)**: Legacy typesetters (e.g., Founder Book Edition CMap shifts) often map section spaces/delimiters to fixed rare characters (such as `鄄` or `摇`). Infer delimiter pseudo-glyphs only at structural boundaries (between numbering, English compounds, and indentation) while protecting legitimate CJK words (e.g., `波束摇摆`).
   - **Tier 2 (GB2312 Level-1 Coverage Radar -> In-Place VLM OCR)**: Normalize text (`t2s`) and compute the fraction of CJK characters falling inside the 3,755 GB2312 Level-1 common character set. When coverage `< 65%`, emit typed `cmap_glyph_corruption` and guide page-range **in-place VLM OCR** (replacing only the selected corrupted pages while preserving the rest of a long paper, guarded by `partial_legacy_range`, `missing_page_markers`, and `revision_conflict` checks). Never guess-replace content nouns with pure text heuristics.
2. **TeX Math, Dual-Column Layout & Figure/TikZ Handling**:
   - Map `CMEX10` control slots and Private Use Area radical/bracket glyphs, synthesize floating accents/negated operators, merge narrow dual-column wrapped lines, and strip cross-page running headers by cross-page frequency.
   - Protect `$...$` inline math and escaped `\|` before splitting Markdown table cells so set-cardinality bars (`$|S|$`) do not break table rendering.
   - Distinguish inline prose mentions (`see Fig. 2`) from standalone figure captions; when `arxiv-tex` sources contain raw `TikZ` / `pgfplots` coordinate blocks instead of raster images, identify them as vector-plot source blocks and link or crop the corresponding compiled PDF region rather than misdiagnosing them as OCR garble.
   - Run layout/formula self-healing idempotently on both import and document open (`autoRepairPdfLayout`) so historical documents heal without manual re-import.

## 3. Five-Dimension Agent Memory Ledger & Three-State Mounting

Avoid dumping raw chat logs into prompts. Structure long-term domain/research memory into an explicit ledger:

1. **Five Atomic Memory Types**:
   - `method` (reusable mechanism/algorithm), `bottleneck` (verified limitation/failure mode), `baseline` (metric/comparison anchor), `idea` (combinatorial hypothesis), and `constraint` (hard boundary/invariant).
2. **Strict Provenance & Dynamic Evidence Recount**:
   - Reject LLM-extracted memory atoms whose `source_doc_ids` are outside the active document whitelist.
   - Support zero-token direct promotion from user highlights/annotations via idempotent content anchors.
   - Compute `evidenceCount` dynamically as the count of distinct, currently resolvable `source_doc_ids` in the live `documents` table (eliminating duplicate-extraction inflation and deleted-doc ghost counts).
3. **Three-State Context Control Plane**:
   - **Pinned (`置顶`)**: Always injected into the active workspace/topic system context.
   - **On-Demand (`按需`)**: Indexed for hybrid retrieval and injected only when relevant to the turn's query.
   - **Archived (`雪藏`)**: Dual-isolated — excluded from prompt assembly AND purged from active vector/lexical recall while keeping the audit row in SQLite for instant restoration.

## 4. Two-Phase Lock-Split Fail-Open Archiving

When saving a transcript, note, or session triggers slow LLM summarization or memory distillation:

1. **Phase 1 (Short Lock, Atomic Primary Commit)**: Acquire the DB/file lock, persist the lossless raw record + metadata atomically, and immediately release the lock.
2. **Phase 2 (Lock-Free Async Distillation + Audit)**: Run LLM digest/anchor extraction outside the lock, validate timestamps/citations deterministically against the saved raw record, and write derived artifacts via optimistic revision check (`Fail-Open`: if the model times out, the user's primary data remains intact and retryable).
