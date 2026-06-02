# Cursor-GeneXus Agent Guide

## What This Workspace Does

This is a Python workspace for documenting, validating, and automating GeneXus development workflows. It provides utilities for read-only KB inspection, XPZ composition and mutation, workspace contract validation, a local XPZ platform track, a GeneXus knowledge preflight layer, and generic documentation about GeneXus, K2B Tools, WorkWithPlus, and GAM.

## Core Policy

- **No KB-specific data in versioned files.** Names, GUIDs, paths, and credentials from third-party KBs must never be committed.
- **External inputs are ephemeral.** Work with explicit paths; temporary outputs go to `artifacts/temporary/`.
- **Documentation is generic.** All patterns, skills, and guides must be reusable across any GeneXus KB.

## Repository And Branch Policy

- Current GitHub repository: `https://github.com/Vinicius1704/Cursor-Genexus`.
- Default branch: `main`.
- Operational branch: `main`.
- The Git repository root contains the external README, `LICENSE`, and the internal workspace folder `Cursor-GeneXus/`.
- Run project commands from the internal workspace folder unless a Git command needs the outer root.
- Do not recreate old branches as an operational surface after their content is already in `main`.
- Publish ordinary finished work to `origin/main` only after local validation.
- Use `documentation/guides/repositorio-e-publicacao.md` for the full repository, validation, push, and branch-cleanup contract.

## Directory Structure

```
Cursor-GeneXus/
  utilities/           # Python tools for KB inspection, XPZ handling, platform flows, and contracts
  tests/               # Unit and contract tests with fixtures
  documentation/       # Generic GeneXus portal, knowledge layer, guides, references, and superpowers
  skills-in-preparation/  # 19 agent skills with domain knowledge
  templates/           # XML templates and sanitized XPZ PowerShell examples
  artifacts/           # Exports, reports, temporary outputs
  .cursor/rules/       # Cursor rules for AI guidance
  .github/workflows/   # CI pipeline
```

## Available Skills (skills-in-preparation/)

| Skill | Focus |
|-------|-------|
| genexus-authoring-foundations | GeneXus syntax, variables, control structures, calls |
| genexus-kb-readonly | KB file inspection, metadata extraction |
| genexus-xpz-workflow | Router for the local XPZ platform |
| genexus-xpz-reader | Structural XPZ/XML reading |
| genexus-xpz-builder | Conservative XPZ creation and cloning |
| genexus-xpz-sync | Sync from exported XPZ to operational XML |
| genexus-xpz-doc-builder | Sanitized derived documentation |
| genexus-xpz-kb-parallel-setup | Parallel folder, gate, and KbIntelligence setup |
| genexus-xpz-index-triage | Triage through derived indexes |
| genexus-xpz-msbuild-import-export | Planned, dry-run, and gated MSBuild/headless import-export |
| genexus-xpz-msbuild-build | Planned, dry-run, and gated post-import specify/generate/build |
| genexus-xpz-daemon | Supervised local automation |
| genexus-framework-triage | K2B vs WWP vs GAM detection |
| genexus-validation-and-gxtest | Error catalog, pre-build validation |
| genexus-k2b-authoring | K2B Tools: Entity Services, menus, security |
| genexus-wwp-authoring | WorkWithPlus: panels, prompts, dynamic forms |
| genexus-object-authoring | All GeneXus object types (Transaction, Procedure, API, etc.) |
| genexus-gam-integration | GAM API, user attributes, OAuth, seeding |
| genexus-multi-tenant | Multi-tenancy: EVENT_BEFORE_CONNECT, WebSession, DBConnection |

## Key Utilities

| Utility | Purpose |
|---------|---------|
| `inspect_genexus_kb.py` | Read-only KB inspection for metadata, security, framework signals, and design system |
| `search_nav_objects.py` | Query `nav_objs.xml` for candidate objects before authoring |
| `inspect_xpz.py` | Parse and summarize XPZ contents |
| `edit_xpz.py` | Extract/replace source, set properties in XPZ |
| `compose_xpz.py` | Build new XPZ files while preserving the structural header from a reference XPZ |
| `validate_genexus_source.py` | Pre-validate GeneXus source before packaging |
| `genexus_platform.py` | Full pipeline: snapshot, catalog, plan, apply, validate |
| `workspace_contracts.py` | Validate skills, portal pages, references, core editorial rules, and the XPZ structural audit |
| `genexus_knowledge.py` | Search/preflight local GeneXus XPZ knowledge cards before agent action |
| `genexus_kb_intelligence.py` | Build/query a derived KB Intelligence SQLite index from XML folders, XPZ, or exported XML |
| `xpz_external_automation.py` | Generate MSBuild/headless plans and run real GeneXus operations only with default dry-run, approval token, explicit paths, JSON logs, and gates |

## Cursor Rules (.cursor/rules/)

| Rule | Scope |
|------|-------|
| `genexus-code-generation.mdc` | GeneXus syntax rules for code generation |
| `xpz-manipulation.mdc` | Rules for XPZ file creation and editing |
| `workspace-policy.mdc` | No-KB-reference policy (always active) |
| `genexus-error-catalog.mdc` | Error codes with causes and fixes |

## Working With External KBs/XPZs

1. User provides an explicit path to a KB or XPZ
2. Run `python utilities/genexus_knowledge.py preflight --task "<task>" --json` and follow the returned cards, skills, guardrails, and risks
3. Use `inspect_genexus_kb.py`, `search_nav_objects.py`, or `inspect_xpz.py` to understand the content
4. Use `genexus_platform.py` for structured analysis (snapshot, catalog, plan, apply, validate)
5. When the task crosses setup, sync, indexing, triage, package generation, and handoff, read `documentation/guides/xpz-end-to-end-operational-playbook.md`
6. When the task needs KB Intelligence, read `documentation/guides/kb-intelligence-local-playbook.md` before building or querying the SQLite index
7. All derived outputs go to `artifacts/temporary/`
8. After work is complete, discard ephemeral data

XPZ import packages are delta-only. Include only newly created or materially changed objects plus the minimum dependencies those objects require. Do not package `KnowledgeBase`, `Version`, `Environment`, global `Attributes`, unchanged objects, or broad KB metadata. MSBuild export requires `ObjectList`; import requires `IncludeItems` or `ObjectList`; local generated plans keep `ImportKBInformation=false` and `ReferenceType=Minimal`.

Automatic import and post-import build require separate explicit user permission. Never infer either action from context, prior conversation, a generated XPZ, or the generic approval token alone. Real import requires `--confirm-automatic-import`; real `build-all` or `specify-generate` requires `--confirm-post-import-build` plus completed import evidence from `--after-import-log` or `--external-import-confirmed`.

## Explicit Import/Build Permission Matrix

- Planning or dry-run: emit `permission_cards` with `default_response=deny`, `confirmed=false`, `will_execute=false`, and `never_infer_from_context=true`.
- Real import: ask the user whether automatic import is authorized, then require `--confirm-automatic-import`, the external approval token, backup confirmation, explicit paths, and JSON logging.
- Completed import: return `next_permission_card` for `confirm-post-import-build` and stop; do not chain BuildAll or specify/generate.
- Real post-import build: ask a new question, require `--confirm-post-import-build`, and require completed import evidence from `--after-import-log` or `--external-import-confirmed`.
- Never infer import or build permission from context, prior messages, an XPZ you just generated, a dry-run result, or `I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION`.

For the current operational baseline, read `documentation/guides/estado-operacional-atual-do-projeto.md`. It is the shortest path to the public CLIs, expected validation commands, MSBuild/GeneXus gates, PATH notes, and handoff rules.

## KB Intelligence Local Workflow

Use `utilities/genexus_kb_intelligence.py` only as a derived index over XML/XPZ input. The source of truth remains the GeneXus export or materialized XML.

1. Confirm the input kind: `source-root`, `xpz`, `xml`, or explicit `auto`.
2. Confirm the parallel-folder gate when operating over real materialized KB data.
3. Build the index with `build --input PATH --input-kind KIND --output-path PATH`.
4. Include `--source-metadata-path PATH` only when metadata is explicit and sanitized.
5. Use `--parallel-kb-root PATH` or `--catalog-override-path PATH` only for an explicit local object type catalog override.
6. Query `index-metadata` before any broad triage.
7. Compare `last_index_build_run_at` with `last_xpz_materialization_run_at` when freshness matters.
8. Use `search-objects`, `list-by-type`, `attribute-info`, `transaction-writable-attributes`, `object-info`, `who-uses`, `what-uses`, `show-evidence`, `impact-basic`, or `functional-trace-basic` according to the question.
9. Treat missing results as absence of indexed evidence, never as proof of nonexistence.
10. Treat semantic query blocks with `reason=QUERY_NOT_SEMANTIC_FOR_TYPE` and exit `11` as catalog guardrails, not query failures to bypass.
11. Validate synthetic cases with `validate-queries` when the index supports an automated gate or handoff.

Do not commit SQLite files, real XML materializations, real validation cases, local KB paths, GUID inventories, or reports derived from a third-party KB.

## Mandatory GeneXus Knowledge Preflight

- Any GeneXus/XPZ task must start with `genexus_knowledge.py preflight` unless the task is purely editorial and unrelated to GeneXus behavior.
- Read the returned `required_cards` before implementing.
- Treat `guardrails` and `risks` as hard constraints for the current task.
- Preflight does not prove import, specification, build, or runtime success.
- Packaging, setup, or post-import tasks that mention `Source`, `import_file`, report `Procedure`, WorkWithPlus, WorkWithWeb CDATA, UCW `gxControlType`, metadata freshness, setup audit, wrappers, broad KB Intelligence triage, runtime freshness, KB consistency, transaction coherence, BuildAll, reorg, or global skill setup must honor the returned cards before proceeding.

## XPZ Platform Track

- Start with `genexus-xpz-workflow` when the exact XPZ action is unclear.
- Use `documentation/genexus-portal/v10-xpz-platform-track/README.md` as the human-facing map.
- Use `documentation/genexus-knowledge/README.md` and `utilities/genexus_knowledge.py` as the agent-facing map.
- Use `documentation/guides/xpz-end-to-end-operational-playbook.md` as the full XPZ operational flow from preflight to external GeneXus handoff.
- Use `documentation/guides/estado-operacional-atual-do-projeto.md` as the current workspace status and command map.
- Use `documentation/guides/kb-intelligence-local-playbook.md` as the normative contract for the local SQLite KB Intelligence motor.
- Treat `maturidade: audited` on local XPZ skills as structural workspace audit only; it does not prove GeneXus import, specification, build, or runtime.
- Use `utilities/xpz_external_automation.py` before any MSBuild/headless or Task Scheduler handoff. `msbuild-plan` and dry-run `msbuild-run` keep `will_execute: false`; real execution requires `--execute --approval-token I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION`, explicit paths, JSON log path, safe working directory, operation-specific backup/reorg gates, and separate permission flags for import/build.
- Use `pwsh` 7.4+ for PowerShell template parsing and execution planning; Windows PowerShell 5.1 is not a valid runtime for absorbed XPZ PowerShell templates.
- Run pre-push mechanical checks and then a semantic `VEREDICTO` before publishing broad XPZ platform changes.
- Treat `templates/powershell/xpz-platform/*.example.ps1` as sanitized examples, not official commands.
- Treat build/specify/generate, reorg, runtime freshness, KB consistency, wrapper inventory, and global skill setup as audited handoffs unless explicitly proven otherwise by local contract and external approval.
- Keep remote clones and raw inventories in `artifacts/temporary/`.
- Separate well-formed XML from probably importable GeneXus Source before presenting an XPZ package as ready for external validation.
- Treat `genexus_kb_intelligence.py` indexes as derived and regenerable; check explicit metadata freshness before broad triage.

## GeneXus/MSBuild Gate Summary

- `msbuild-plan` emits JSON and never executes.
- `msbuild-run` is dry-run by default and writes a JSON log.
- Real execution requires `--execute --approval-token I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION`.
- Real import additionally requires `--confirm-automatic-import`.
- Real build/specify/generate after import additionally requires `--confirm-post-import-build` and completed import evidence.
- Real execution also requires explicit `--kb-path`, `--working-directory`, `--log-path`, and `--xpz-path` for XPZ operations.
- `import`, `build-all`, `consistency --fix`, and reorg paths require backup or reorg confirmation flags.
- If logs are inside the repo, keep them under `artifacts/temporary`.
- `GeneXus.exe` is the expected executable; do not invent or alias `gx.exe`.

## Current Verification Baseline

Use these commands before saying the workspace is healthy:

```bash
python utilities/workspace_contracts.py
python utilities/genexus_knowledge.py validate --json
python -m unittest discover -s tests
git diff --check
git status -sb
```

## Documentation Hygiene

- Keep human-facing workspace docs aligned with the actual tracked surface under `documentation/`, `templates/`, and the top-level `README.md`.
- Prefer generic, reusable guidance over case-specific notes.
- Validate documentation and skills with `python utilities/workspace_contracts.py` after edits.
- Treat `artifacts/exports/`, `artifacts/reports/`, and `artifacts/temporary/` as local output roots; only `.gitkeep` is meant to stay tracked there.

## Error Reference

See `documentation/references/genexus-error-database.json` for the full error database with causes, solutions, and code examples.
