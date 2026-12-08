# Evidence-to-IR Deterministic Compilers & Ontology Validators

Reusable pattern for migrating legacy workflows/forms, generating multi-table schemas, or compiling declarative decks without LLM drift.

## 1. Four-Stage Compilation Pipeline

Replace ad-hoc manual configuration or prompt-only generation with a four-stage deterministic pipeline:

1. **Stage 1 — Read-Only Source Evidence Freezing (`evidence/`)**:
   - Capture raw source schemas, API payloads, lookup tables, and UI field rules into versioned snapshots (never share mutable task cards across versions).
2. **Stage 2 — Dual Representation (Plain-Language Review Doc + Typed JSON IR)**:
   - Emit `business-rules-and-acceptance.md` using plain, business-readable tables (page inventory & role permissions, field visibility/read-only rules, user/org cascading rules, validation blockers, branch routing, and dual `[ ] Review Confirmed` / `[ ] Runtime Accepted` checkboxes). Avoid invented or ambiguous buzzwords (for example, distinguish standard DDD domain modeling from platform-specific object catalogs).
   - Emit machine-validated `ir.json` (`flow_ir.json` / `deck-schema.json`) as the sole input to code/config generators. When human reviewers edit the Markdown spec, sync `ir.json` and recompile deterministically.
3. **Stage 3 — Clean-Template Deterministic Compilation**:
   - Generate target entities, functions, pages, or OOXML packages from parameterized templates driven by `ir.json`, preserving source-faithful groupings and empty placeholders (never inventing artificial numbered section headers or default dropdown selections unless present in source).
   - **Never clone sibling modules via `replaceAll`**: string replacement leaks sibling navigation links, IDs, and copy.
   - **Cyclic Loop -> Acyclic DAG Lowering**: When a legacy workflow contains backward loops (`Node B -> Node A` for partial batch receipts or rework) targeting an engine that requires a strict DAG, lower the loop into acyclic stage nodes guarded by cumulative state variables + pre-submit validation rules.
4. **Stage 4 — Three-Tier Verification (Offline -> Readback -> Live Branch E2E)**:
   - Run `< 1s` offline IR + bundle schema lint, verify server/file readback parity (`0 errors, 0 warnings`), and execute live positive branch completion + negative `dirtyWrites === 0` blocker probes. Never sum test counts across non-equivalent scopes.

## 2. Ontology & Multi-Table Referential Integrity Validator

When modeling complex business domains across multiple relational or Bitable/spreadsheet workbooks:

1. **Separate True Data Entities from Actors, Behaviors & Rules**:
   - Prevent LLM entity hallucination by classifying domain nouns into distinct tables/views (Entities, Attributes, Relationships, Processes, Roles, Permissions, Validation Rules, Pages) with explicit requirement traceability IDs (`100%` requirement coverage check).
2. **Zero-Dependency Cross-Table Referential Linter**:
   - Before human review or platform import, run a deterministic script asserting:
     - Every foreign-key / relationship endpoint resolves to an existing canonical entity and attribute name (catching dangling refs and orphan entities).
     - Every enum/single-select value matches the canonical dictionary (no delimiter characters like `;` that split cells on import, and no case-insensitive duplicate keys like `REJECTED` vs `rejected` on MySQL-backed stores).
     - Lifecycle-shared views (e.g., Draft / Pending Approval / Completed sharing one table) filter user ownership by stage-appropriate columns rather than a single nullable column.

## 3. Single-Source Catalogs with Alias Compatibility

When consolidating overlapping templates, prompts, or presets:

- Deduplicate items into strictly mutually exclusive canonical IDs (`P01..`, `T01..`, `A01..`) stored in a single JSON registry that drives both UI pickers and CLI lookup tools.
- Preserve a backward-compatible `aliases` array on merged items so historical references and saved user configs continue resolving cleanly, verified by a `doctor.py` registry consistency check.
