---
name: externalproject-erp-kb-adapter
description: Use when the read-only GeneXus KB under analysis is ExternalProject and you need project-specific orientation for K2BTools, WorkWithPlus, GAM, menus, or permissions.
---

# ExternalProject KB Adapter

Stack target: k2b

Use this skill as the concrete ExternalProject adapter for the reusable read-only GeneXus analysis workflow.

## Scope

- ExternalProject KB analysis only
- Read-only source material only
- Workspace outputs only

## Project-specific reference

- Portal central:
  - `documentacao/portal-genexus/README.md`
- ExternalProject atlas:
  - `documentacao/portal-genexus/v02-atlas-externalproject-erp/README.md`
- Guided cases:
  - `documentacao/portal-genexus/v05-casos-guiados/README.md`
- Reference appendix:
  - `documentacao/portal-genexus/v06-referencias-e-apendices/README.md`
- `documentacao/analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md`
- `documentacao/analises/2026-04-07-externalproject-erp-kb-inspecao.md`
- `artefatos/relatorios/externalproject-erp-kb-inspecao.json`

## What this adapter adds

- Known ExternalProject hotspots.
- The most relevant framework slices for this KB.
- A starting point for menu/security investigations.
- A stable vocabulary for describing the project.

## Current ExternalProject hotspots

- `GenericLoadRoutine`
- `K2BListAllMenusInitializations`
- `K2BListAllStaticMenus`
- `K2BFSG.FastStartGAMMenu`
- `prCargaSistema`
- `prAPIClienteEmpresaCRUD`
- `APIAtulizaClienteEmpresas`
- Business centers around:
  - `Pedido`
  - `Cliente`
  - `Produto`
  - `Usuario`
  - `Menu`

## Recommended workflow

1. Start with the portal central and `genexus-kb-readonly`.
2. Triage the object or flow with `genexus-framework-triage`.
3. Add `genexus-menu-security` if the topic touches visibility, access, or startup.
4. Use the ExternalProject atlas and dossier to anchor the answer in project-specific evidence.

Useful ExternalProject commands:

```powershell
python utilitarios/inspect_genexus_kb.py "C:\KBs\ExternalProject"
python utilitarios/search_nav_objects.py "C:\KBs\ExternalProject" --query "WWPedido" --kind wwp --json
python utilitarios/search_nav_objects.py "C:\KBs\ExternalProject" --query "Comments" --kind k2b --json
```

## How to reason about ExternalProject

- Treat `K2BTools` as the primary orchestration layer.
- Treat `WorkWithPlus` as a presentation and productivity layer where present.
- Treat `GAM` as the access-control backbone.
- Treat the named business objects as the domain core that sits under those frameworks.

## Output expectations

- Stay in analysis mode.
- Avoid generic GeneXus language when a ExternalProject-specific term is clearer.
- Tie conclusions back to the dossier and other workspace artifacts.
- If the evidence is stale or partial, say so and identify the gap.
