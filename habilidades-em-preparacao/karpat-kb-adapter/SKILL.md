---
name: externalproject-kb-adapter
description: Use when the read-only GeneXus KB under analysis is ExternalProject and you need project-specific orientation for WorkWithPlus, GAM, prompts, Dynamic Forms, or WWP business surfaces.
---

# ExternalProject KB Adapter

Stack target: wwp

## Primary references

- `documentacao/portal-genexus/v09-trilha-workwithplus/README.md`
- `documentacao/portal-genexus/v09-trilha-workwithplus/01-wwp-authoring.md`
- `documentacao/portal-genexus/v09-trilha-workwithplus/02-wwp-prompts-e-dynamic-forms.md`
- `documentacao/analises/2026-04-08-externalproject-autoria-wwp.md`
- `documentacao/analises/2026-04-08-matriz-confianca-wwp.md`

## Project anchors

- `PessoaWW`
- `SolicitacaoServicoWW`
- `WWPBaseObjects.LoadMenu_GAMMenu`
- `WorkWithPlus.DynamicForms.WWP_FormWW`
- `GAMWWUsers`
- `GAMWWRoles`

## Workflow

1. Start from `genexus-stack-selector`.
2. Confirm the stack is `wwp`.
3. Use `ExternalProject` objects as concrete exemplars.
4. Keep outputs read-only when the KB is the source.
5. Prefer `PessoaWW`, `SolicitacaoServicoWW`, `WWPBaseObjects.LoadMenu_GAMMenu`, and `DynamicFormExternalProject` as the first study cases.

## Guardrails

- Do not reroute ExternalProject guidance through K2BTools.
- Do not reuse the K2B installation or ExternalProject-specific menu objects.
