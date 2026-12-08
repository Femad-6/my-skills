---
name: bootstrapping-project-harness
description: "Use when starting, taking over, or reconfiguring a repository or workspace with AI agent harness conventions — scaffolding or auditing root AGENTS.md, progressive .github/skills packages, offline verification gates, read-only reviewer subagents, or cross-environment hygiene."
---

# Bootstrapping & Auditing a Project Agent Harness

Configure any new or inherited repository so agents execute predictably with minimal always-loaded context, deterministic offline gates, independent verification, and cross-environment safety.

## Progressive Reference & CLI Routing

Let `<skill-dir>` be the directory containing this `SKILL.md`. Load only the reference matching your active branch:

| Active Branch / Need | Disclosed Reference or Tool |
| --- | --- |
| Designing 3-layer quality gates, blank-context read-only reviewers, `write_agent` Delta-Only reuse, slot-isolated parallel waves, or read-first test matrices | [Multi-Agent & Verification Gate Patterns](./references/multi-agent-and-gate-patterns.md) |
| Preventing Windows headless `EPERM`, PNG payload `403` lockups, proxy `git push` blocks, desktop build drift, Canvas/Pointer-Lock races, or `.xlsx` `rId` collisions | [Desktop, Web & Environment Pitfalls](./references/desktop-web-and-env-pitfalls.md) |
| Scaffolding `AGENTS.md` + 4-layer `.github/skills/` or linting skill contracts & secret hygiene | `python "<skill-dir>/scripts/bootstrap_and_lint_harness.py" --help` |

## Reconfiguration Workflow

### 1. Audit Existing Truth Before Writing Config

1. Inspect the repository's actual stack, package manifests, test runners, build scripts, and existing `AGENTS.md` / `CLAUDE.md` / `.github/skills/`.
2. Cache only non-obvious invariants, architectural boundaries, verification commands, and domain traps. Leave one-command lookups (file listings, CLI `--help`) to the live workspace.
3. Confirm target scope and preserve existing files; create new files additively or back up before any requested replacement.

**Completion criterion**: Every architectural boundary, test runner, and existing agent config file in the repo is inventoried with verified paths.

### 2. Establish a Lean Root `AGENTS.md` (`<= 120` Lines)

Structure root `AGENTS.md` into three compact blocks:

1. **Architecture Invariants**: Data/storage boundaries, single source of truth for versions/schemas, and module ownership rules.
2. **Verification & Safety Gates**: One default headless offline gate command (no unprompted GUI windows, zero external network dependency) plus targeted subset commands; explicit opt-in flags (`--interactive-desktop`) for UI probes.
3. **Progressive Domain Skill Pointers**: One-line Markdown context pointers (`[SKILL.md](.github/skills/<name>/SKILL.md)`) front-loaded with distinct trigger branches, never `@path` force-loads.

**Completion criterion**: `AGENTS.md` is `<= 120` lines, every relative link resolves, and zero environment-specific credentials, employee IDs, or transient task notes appear.

### 3. Package Domain Rules as 4-Layer Progressive Skills

When domain procedures or pitfalls exceed a few lines in `AGENTS.md`, scaffold or refactor into `.github/skills/<kebab-name>/`:

- `SKILL.md` (`<= 220` lines): YAML frontmatter (`name` matching folder, `description` starting with `"Use when "` under `500` chars), branch routing table, ordered invariants, rationalization counter-table, and binary completion criterion.
- `references/*.md`: Deep domain contracts, edge-case tables, or protocol details loaded on demand.
- `scripts/*.py` or `*.mjs`: Zero-dependency deterministic validators, AST/schema linters, or batch probes (`< 2s` runtime) shifting runtime traps left into static checks.
- `tests/test_*.py` + `evals/evals.json`: Unit tests proving the validator catches injected defects plus `>= 4` realistic evaluation cases (`>= 3` concrete expectations each).

**Completion criterion**: `python "<skill-dir>/scripts/bootstrap_and_lint_harness.py" lint --repo-root <repo> --run-skill-tests` exits `0`.

### 4. Wire Generator / Verifier Separation & Environment Hygiene

Apply the patterns in [Multi-Agent & Verification Gate Patterns](./references/multi-agent-and-gate-patterns.md) and [Desktop, Web & Environment Pitfalls](./references/desktop-web-and-env-pitfalls.md):

- **Shift runtime traps left**: Encode silent schema/enum/RPC/layout traps into the offline gate and post-deploy readback gate.
- **Isolate acceptance**: Use a read-only blank-context reviewer/verifier subagent with low reasoning overhead; reuse the same `idle` verifier via `write_agent` for `Delta-Only` re-checks after fixes.
- **Protect shared & proxy environments**: Run account/target ownership preflights before writes; keep large binary/audio/model artifacts local-only via `.gitignore` with graceful test skips when absent.

**Completion criterion**: The repository's offline gate and skill contract linter both pass with `0` errors on saved files.

## Rationalization Counter-Table

| Excuse | Reality |
| --- | --- |
| "Put every coding rule and pitfall directly into `AGENTS.md` so the agent never misses it." | Always-loaded sprawl dilutes attention on every turn. Keep `AGENTS.md <= 120` lines and push branch-specific rules behind progressive skill pointers. |
| " borrow a heavy third-party agent/eval framework via `pip install`." | Borrow state-machine contracts, metrics, and edge cases; implement gates natively with repository stdlib tools for zero dependency drift. |
| "Launch a fresh verifier subagent on every fix round." | Cold-starting heavy subagents burns >80% wall time re-reading context. Wake the existing `idle` verifier with `write_agent` for `Delta-Only` checks. |
| "Unit tests passed, so the desktop app / deployed portal is updated." | Installed shortcuts, cached bundles, or stale background deploy processes keep serving old artifacts until build metadata and live readback are verified. |

## Red Flags — STOP Immediately

- Writing `@path/to/file` force-loads or `> 120`-line `AGENTS.md` monoliths instead of progressive Markdown pointers.
- Embedding internal URLs, account IDs, proxy credentials, or hardcoded environment primary keys in portable templates or skills.
- Claiming UI, audio, layout, or deployment success without running the deterministic gate and checking live readback / close-up artifacts.
