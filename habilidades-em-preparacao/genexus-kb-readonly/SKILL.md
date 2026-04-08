---
name: genexus-kb-readonly
description: Use when analyzing GeneXus KB directories, XPZ exports, or generated artifacts as read-only inputs in the current workspace. Covers K2BTools, WorkWithPlus, GAM, and custom business objects without modifying the source KB.
---

# GeneXus KB Read-Only Analysis

Stack target: generic

Use this skill when the task is to understand, explain, or triage a GeneXus KB, XPZ, or related export without editing the source material.

## Core rule

- Treat KB directories as read-only inputs.
- Never write into the KB source directory.
- Use the current workspace as the only writable area.
- If the user points at `C:\KBs\ExternalProject`, read from it only.
- If the user points at `C:\KBs\ExternalProject`, read from it only.
- Do not create or modify anything under `C:\KBs\ExternalProject`.
- Do not create or modify anything under `C:\KBs\ExternalProject`.

## Primary references

- Portal central:
  - `documentacao/portal-genexus/README.md`
- Read first, in order:
  - `documentacao/portal-genexus/v07-fundamentos-de-autoria/01-stack-selector-e-perfis.md`
  - `documentacao/portal-genexus/v01-fundamentos/README.md`
  - `documentacao/portal-genexus/v03-frameworks-e-padroes/README.md`
  - `documentacao/portal-genexus/v04-operacao-e-diagnostico/README.md`
- Authoring split:
  - `documentacao/portal-genexus/v08-trilha-k2btools/README.md`
  - `documentacao/portal-genexus/v09-trilha-workwithplus/README.md`
- ExternalProject study case:
  - `documentacao/portal-genexus/v02-atlas-externalproject-erp/README.md`
- Guided cases and appendix:
  - `documentacao/portal-genexus/v05-casos-guiados/README.md`
  - `documentacao/portal-genexus/v06-referencias-e-apendices/README.md`
- Playbook:
  - `documentacao/guias/genexus-kb-readonly-playbook.md`
- Reference map:
  - `documentacao/referencias/genexus-k2b-wwp-gam-fontes.md`
- Concrete ExternalProject dossier:
  - `documentacao/analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md`
- Read-only tools:
  - `python utilitarios/inspect_genexus_kb.py "<kb_dir>"`
  - `python utilitarios/search_nav_objects.py "<kb_dir>" --query "<texto>"`

## Fast workflow

1. Start from the portal central and the most relevant volume for the question.
2. Identify the input type:
   - KB directory
   - XPZ export
   - generated report or inventory
3. Run `inspect_genexus_kb.py` first when a KB directory is available and the portal does not already answer the question.
4. Use `search_nav_objects.py` for name/path lookup before reopening source material manually.
5. Separate framework-owned objects from custom business objects.
6. If the request touches menus, permissions, or GAM, pair this skill with `genexus-menu-security`.
7. If the request needs framework classification, pair this skill with `genexus-framework-triage`.
8. If the request turns into authoring guidance, route through `genexus-stack-selector` first.

## What to extract first

- Object names and object types.
- Framework slices involved:
  - K2BTools
  - WorkWithPlus
  - GAM
- Business objects that carry domain rules.
- Menu, security, startup, and permission entry points.
- Generated artifacts that can be used for explanation without reopening the KB.

## Working rules

- Prefer evidence from generated exports, inventories, and docs over memory.
- Re-open source only when you need line-level verification.
- Treat documentation and reports in the workspace as the analysis surface.
- If a requested output would require writing into the KB directory, redirect it to the workspace instead.

## Interpretation guide

- `K2B*` objects usually belong to framework orchestration, menu wiring, permissions, or generated infrastructure.
- `WW*`, `ExportWW*`, `ReportWW*`, and `WWPBaseObjects` usually belong to WorkWithPlus layers.
- `GAM` objects usually describe authentication, roles, groups, and access flow.
- Custom objects that reference those frameworks should be treated as business logic wrapped by framework conventions, not as pure framework artifacts.

## When to use companion skills

- Use `genexus-framework-triage` when you need to classify an object or dependency chain.
- Use `genexus-menu-security` when the request is about access, roles, menus, or visibility.
- Use `externalproject-erp-kb-adapter` when the KB in question is ExternalProject and you want project-specific orientation after checking the portal.

## Output expectations

- Keep the analysis in the workspace.
- Cite the source files or exports that support each conclusion.
- If the KB evidence is incomplete, say so explicitly and describe what was not visible.
