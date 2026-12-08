# Multi-Agent Orchestration & Verification Gate Patterns

Distilled architecture patterns for high-reliability AI agent delivery across codebases, configuration platforms, and interactive frontends.

## 1. Three-Layer Generator / Verifier Separation

Prevent confirmation bias ("same-context self-grading") by separating generation from three progressively deeper gates:

1. **Layer 1 — Fast Deterministic Offline Gate (`< 2s`)**:
   - Validate syntax, schemas, cross-layer RPC command parity (e.g., Frontend invoke names ⇄ Backend router ⇄ Native host bridge), enum whitelists, and AST/VM load safety without network or GUI dependencies.
   - Shift silent runtime failures left: whenever a bug escapes to runtime (unrecognized JSON keys, case-insensitive dictionary collisions, missing default-deny guards), encode an assertion in the offline linter immediately accompanied by a defect-injection unit test.
2. **Layer 2 — Live Readback & Artifact Parity Gate**:
   - After saving to a database, configuration server, `.xlsx` workbook, or desktop install directory, read back the persisted artifact and assert exact structural parity (`status === published`, `build-info.json` commit/timestamp match, `Page.reload` view persistence).
   - Pair dirty-state tracking (`onPostToolUse` / stamp file) with completion guards so a task cannot be marked complete while modified artifacts lack a fresh passing gate stamp.
3. **Layer 3 — Blank-Context Read-Only Reviewer / Red-Team Subagent**:
   - Dispatch an independent read-only subagent (`code-review`, `html_reviewer`, or domain QA verifier) holding **only** the user requirements, target spec/IR, and gate outputs — never the generator's reasoning chain or build script internals.
   - Require structured defect tickets (`Location -> Observed Evidence -> Impact -> Observable Fix Criterion`), separating confirmed defects from evidence gaps.

## 2. Subagent Latency & Cost Governance

Unbounded verification subagents easily consume >85% of total task wall time by over-thinking and rummaging through source code. Enforce four bounds:

- **Main-Heavy, Verifier-Light Model Profile**: Keep architectural synthesis on the primary high-capability model; run deterministic probe/QA subagents with lightweight reasoning effort (`reasoning-effort: low`) without hardcoding brittle provider model IDs.
- **Physical Source-Read Ban & Tool Budgets**: Restrict black-box QA subagents from reading generator build scripts or invoking broad repo searches; cap browser/probe calls per round (e.g., `<= 12` tool calls on Round 1, `<= 8` on Round 2).
- **Single-Instance `write_agent` Delta-Only Reuse**: When Round 1 returns `FAIL`, fix the root cause, re-run the offline/readback gate, and wake the **same** `idle` verifier instance via `write_agent(agent_id)` to re-verify only failed items and regression neighbors (`Delta-Only`). Start a fresh `task` only when switching to an unrelated module.
- **Declarative Batch Probes**: Replace slow step-by-step UI clicking loops with a single declarative CLI/SDK batch probe covering form fill, negative dirty-write assertions (`dirtyWrites === 0`), and state transitions in seconds.

## 3. Slot-Isolated Parallel Waves & Shared-Container Merge

When multiple sub-sessions or teammates modify a shared host application, portal, or monorepo registry concurrently:

1. **Wave 1 (Coordinator Preflight & Exclusive Slot Allocation)**:
   - Run an ownership/environment preflight (`currentUser === owner` or explicit shared-target opt-in) and dynamically resolve environment directory IDs instead of hardcoding historical IDs.
   - Pre-allocate mutually exclusive ID/port/file ranges per worker (`basePrefix + slotNumber`) and dedicated background browser tabs (closing temporary tabs on exit).
2. **Wave 2 (Isolated Module Build & Narrow Gate)**:
   - Each worker builds and validates only its assigned directory and slot (`--slot <N>`), writing idempotent progress checkpoints (`deployed_assets_meta.json`) to support zero-loss resume after rate limits or interruptions.
   - Throttle same-origin write bursts (`<= 3` concurrent writes per batch with `250-300ms` spacing); on gateway sliding-window `403` rate limits, halt polling immediately and wait `>= 75s` before a single probe.
3. **Wave 3 (Live Readback + Keyed Idempotent Merge)**:
   - Only the coordinator updates shared menus, portals, or registries: read the live remote state first, deduplicate and merge entries by stable unique key (never overwrite from a stale local snapshot or blindly append duplicates), and verify physical tree order via native reorder APIs.

## 4. Structured Takeover for Drifting Sessions

When an earlier or external session drifts (e.g., cloning a sibling module with `replaceAll` instead of following source evidence):

1. Freeze raw source evidence into an immutable `evidence/` snapshot first.
2. Spawn a clean takeover sub-chat/task injected with three structured inputs: (a) frozen source evidence + plain-language acceptance table, (b) verified platform invariants, and (c) strict isolation boundaries protecting already-passing sibling modules.

## 5. Multi-Modal & Interactive Frontend Gate ("Vision Loop")

DOM assertions or downscaled full-screen thumbnails miss overlapping labels, detached child sprites, and audio clipping:

1. **Zero-Port Static & Phonetic Lint**: Run VM/AST checks for duplicate identifiers, TDZ errors, zero external CDN leaks, bounding-box collisions, and TTS polyphone/year normalization (`screen text != spoken phonetic string`).
2. **Offline Audio & Dual-Viewport Frame Capture**: Assert peak dBFS and `0` clipping samples via `OfflineAudioContext`; capture headless frames across both `1920x1080` and `1366x768` asserting `anyLayoutOverflow === false`.
3. **1:1 Stage Close-Up Inspection**: Export cropped `1:1` stage close-ups alongside full frames and inspect attachment points, layering, and optical centering before final regression.

## 6. Read-First Test Matrix Execution on Live Systems

1. Decompose each feature into atomic test cases across **Normal Flow / Boundary Values / Error Handling / Interaction State**.
2. Execute **zero-write read-only probes** first to catalog existing defects and state blockers without polluting shared data.
3. Run state-mutating tests only on designated sandbox records after authorization, verifying both persistence and clean rollback of sample data.
