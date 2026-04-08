---
name: genexus-wwp-prompts-and-dynamic-forms
description: Use when a WorkWithPlus-based GeneXus task is about prompts, filters, Dynamic Forms, or GAM-linked menu behavior in the WWP stack.
---

# GeneXus WWP Prompts and Dynamic Forms

Stack target: wwp

## Primary references

- `documentacao/portal-genexus/v09-trilha-workwithplus/02-wwp-prompts-e-dynamic-forms.md`
- `documentacao/portal-genexus/v06-referencias-e-apendices/01-catalogo-fontes.md`
- `documentacao/analises/2026-04-08-externalproject-autoria-wwp.md`

## Workflow

1. Confirm the stack is `wwp`.
2. Distinguish business screens from `WWPBaseObjects` and `DynamicForms` infrastructure.
3. Anchor the answer in `ExternalProject` objects such as `WWPBaseObjects.LoadMenu_GAMMenu` and `WorkWithPlus.DynamicForms.*`.
4. Explicitly state the validation path in the WWP lab.
5. Mention whether the answer is confirmed by KB evidence or still a strong signal.

## Guardrails

- Do not explain Dynamic Forms using K2B semantics.
- Do not recommend the K2B installation for this work.
- Do not map `GAMWW*` back to K2B menu loaders.
