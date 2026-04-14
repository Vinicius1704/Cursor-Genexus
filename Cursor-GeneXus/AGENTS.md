# Cursor-GeneXus Agent Guide

## What This Workspace Does

This is a Python workspace for documenting, validating, and automating GeneXus development workflows. It provides utilities for inspecting KBs and XPZs, modifying GeneXus objects programmatically, and maintaining generic documentation about GeneXus, K2B Tools, WorkWithPlus, and GAM.

## Core Policy

- **No KB-specific data in versioned files.** Names, GUIDs, paths, and credentials from third-party KBs must never be committed.
- **External inputs are ephemeral.** Work with explicit paths; temporary outputs go to `artifacts/temporary/`.
- **Documentation is generic.** All patterns, skills, and guides must be reusable across any GeneXus KB.

## Directory Structure

```
Cursor-GeneXus/
  utilities/           # Python tools (30 files)
  tests/               # Unit tests with fixtures
  documentation/       # Generic GeneXus documentation portal (9 volumes)
  skills-in-preparation/  # 10 agent skills with domain knowledge
  templates/           # XML templates for GeneXus objects
  artifacts/           # Exports, reports, temporary outputs
  .cursor/rules/       # Cursor rules for AI guidance
  .github/workflows/   # CI pipeline
```

## Available Skills (skills-in-preparation/)

| Skill | Focus |
|-------|-------|
| genexus-authoring-foundations | GeneXus syntax, variables, control structures, calls |
| genexus-kb-readonly | KB file inspection, metadata extraction |
| genexus-xpz-workflow | XPZ creation, modification, validation |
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
| `inspect_xpz.py` | Parse and summarize XPZ contents |
| `edit_xpz.py` | Extract/replace source, set properties in XPZ |
| `compose_xpz.py` | Build new XPZ files from reference + object XMLs |
| `validate_genexus_source.py` | Pre-validate GeneXus source before packaging |
| `inspect_genexus_kb.py` | Inspect KB files (model.ini, nav_objs.xml) |
| `genexus_platform.py` | Full pipeline: snapshot, catalog, plan, apply, validate |

## Cursor Rules (.cursor/rules/)

| Rule | Scope |
|------|-------|
| `genexus-code-generation.mdc` | GeneXus syntax rules for code generation |
| `xpz-manipulation.mdc` | Rules for XPZ file creation and editing |
| `workspace-policy.mdc` | No-KB-reference policy (always active) |
| `genexus-error-catalog.mdc` | Error codes with causes and fixes |

## Working With External KBs/XPZs

1. User provides an explicit path to a KB or XPZ
2. Use `inspect_genexus_kb.py` or `inspect_xpz.py` to understand the content
3. Use `genexus_platform.py` for structured analysis (snapshot, plan, apply)
4. All derived outputs go to `artifacts/temporary/`
5. After work is complete, discard ephemeral data

## Error Reference

See `documentation/references/genexus-error-database.json` for the full error database with causes, solutions, and code examples.
