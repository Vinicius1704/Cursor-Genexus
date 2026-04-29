# Cursor-GeneXus Agent Guide

## What This Workspace Does

This is a Python workspace for documenting, validating, and automating GeneXus development workflows. It provides utilities for read-only KB inspection, XPZ composition and mutation, workspace contract validation, a local XPZ platform track, and generic documentation about GeneXus, K2B Tools, WorkWithPlus, and GAM.

## Core Policy

- **No KB-specific data in versioned files.** Names, GUIDs, paths, and credentials from third-party KBs must never be committed.
- **External inputs are ephemeral.** Work with explicit paths; temporary outputs go to `artifacts/temporary/`.
- **Documentation is generic.** All patterns, skills, and guides must be reusable across any GeneXus KB.

## Directory Structure

```
Cursor-GeneXus/
  utilities/           # Python tools for KB inspection, XPZ handling, platform flows, and contracts
  tests/               # Unit and contract tests with fixtures
  documentation/       # Generic GeneXus portal (10 volumes), guides, references, and superpowers
  skills-in-preparation/  # 18 agent skills with domain knowledge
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
| genexus-xpz-msbuild-import-export | Experimental MSBuild/headless import-export |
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
| `workspace_contracts.py` | Validate skills, portal pages, references, and core editorial rules |

## Cursor Rules (.cursor/rules/)

| Rule | Scope |
|------|-------|
| `genexus-code-generation.mdc` | GeneXus syntax rules for code generation |
| `xpz-manipulation.mdc` | Rules for XPZ file creation and editing |
| `workspace-policy.mdc` | No-KB-reference policy (always active) |
| `genexus-error-catalog.mdc` | Error codes with causes and fixes |

## Working With External KBs/XPZs

1. User provides an explicit path to a KB or XPZ
2. Use `inspect_genexus_kb.py`, `search_nav_objects.py`, or `inspect_xpz.py` to understand the content
3. Use `genexus_platform.py` for structured analysis (snapshot, catalog, plan, apply, validate)
4. All derived outputs go to `artifacts/temporary/`
5. After work is complete, discard ephemeral data

## XPZ Platform Track

- Start with `genexus-xpz-workflow` when the exact XPZ action is unclear.
- Use `documentation/genexus-portal/v10-xpz-platform-track/README.md` as the human-facing map.
- Treat `templates/powershell/xpz-platform/*.example.ps1` as sanitized examples, not official commands.
- Keep remote clones and raw inventories in `artifacts/temporary/`.

## Documentation Hygiene

- Keep human-facing workspace docs aligned with the actual tracked surface under `documentation/`, `templates/`, and the top-level `README.md`.
- Prefer generic, reusable guidance over case-specific notes.
- Validate documentation and skills with `python utilities/workspace_contracts.py` after edits.
- Treat `artifacts/exports/`, `artifacts/reports/`, and `artifacts/temporary/` as local output roots; only `.gitkeep` is meant to stay tracked there.

## Error Reference

See `documentation/references/genexus-error-database.json` for the full error database with causes, solutions, and code examples.
