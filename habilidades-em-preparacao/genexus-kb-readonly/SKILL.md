---
name: genexus-kb-readonly
description: Use when analyzing GeneXus KB directories, XPZ exports, or generated artifacts as read-only inputs in the current workspace without modifying the source KB.
id: genexus-kb-readonly
titulo: GeneXus KB Read-Only Analysis
stack_profile: generic
skill_type: analysis
kb_scope: generic
frameworks:
  - genexus
  - gam
  - k2btools
  - workwithplus
fontes_principais:
  - ../../documentacao/portal-genexus/README.md
  - ../../documentacao/portal-genexus/v01-fundamentos/README.md
  - ../../documentacao/guias/genexus-kb-readonly-playbook.md
  - ../../utilitarios/inspect_genexus_kb.py
  - ../../utilitarios/search_nav_objects.py
relacionados:
  - ../genexus-framework-triage/SKILL.md
  - ../genexus-menu-security/SKILL.md
  - ../externalproject-erp-kb-adapter/SKILL.md
  - ../externalproject-kb-adapter/SKILL.md
maturidade: audited
tags:
  - kb-readonly
  - analysis
  - xpz
  - workspace-contract
---

# GeneXus KB Read-Only Analysis

## Purpose

Provide a safe, repeatable workflow for reading KBs, XPZs, and generated artifacts without writing into the source directories.

## When to use

Use this skill when the task is to understand, explain, inspect, or triage a KB, XPZ, or export while keeping the source material read-only.

## Primary references

- `documentacao/portal-genexus/README.md`
- `documentacao/portal-genexus/v01-fundamentos/README.md`
- `documentacao/guias/genexus-kb-readonly-playbook.md`
- `utilitarios/inspect_genexus_kb.py`
- `utilitarios/search_nav_objects.py`

## Workflow

1. Treat the KB or XPZ as read-only input from the first step.
2. Start with the portal and the closest workspace dossier before reopening source material.
3. Use `inspect_genexus_kb.py` for a KB overview and `search_nav_objects.py` for targeted lookups.
4. Separate framework signals from business signals before explaining ownership.
5. Route to a project adapter or stack skill when the request becomes project-specific or authoring-specific.

## Guardrails

- Never write into `C:\KBs\ExternalProject` or `C:\KBs\ExternalProject`.
- Do not present inferred behavior as confirmed KB evidence.
- Keep outputs in the workspace only.

## Outputs

- Read-only summary anchored in workspace evidence
- Object and framework slices involved
- Gaps or uncertainties that still require source verification
- The next skill or utility to use if the request narrows

## Handoff

- Route to `genexus-framework-triage` for ownership classification.
- Route to `genexus-menu-security` when access or menus are central.
- Route to `externalproject-erp-kb-adapter` or `externalproject-kb-adapter` when the KB is known.
