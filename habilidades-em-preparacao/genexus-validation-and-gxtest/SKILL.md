---
name: genexus-validation-and-gxtest
description: Use when a GeneXus answer needs a validation plan, lab setup, GXtest guidance, or an explicit confidence statement before being treated as reliable.
id: genexus-validation-and-gxtest
titulo: GeneXus Validation and GXtest
stack_profile: generic
skill_type: validation
kb_scope: generic
frameworks:
  - genexus
  - k2btools
  - workwithplus
fontes_principais:
  - ../../documentacao/portal-genexus/v07-fundamentos-de-autoria/05-validacao-build-e-gxtest.md
  - ../../documentacao/portal-genexus/v06-referencias-e-apendices/01-catalogo-fontes.md
  - ../../utilitarios/verificar_perfis_genexus.py
relacionados:
  - ../genexus-stack-selector/SKILL.md
  - ../genexus-k2b-authoring/SKILL.md
  - ../genexus-wwp-authoring/SKILL.md
maturidade: operational
tags:
  - validation
  - gxtest
  - lab
  - confidence
---

# GeneXus Validation and GXtest

## Purpose

Make every authoring answer carry an explicit lab, validation mode, and confidence statement instead of implied certainty.

## When to use

Use this skill when the answer needs verification guidance, lab setup, GXtest direction, or a concrete confidence level.

## Primary references

- `documentacao/portal-genexus/v07-fundamentos-de-autoria/05-validacao-build-e-gxtest.md`
- `documentacao/portal-genexus/v06-referencias-e-apendices/01-catalogo-fontes.md`
- `utilitarios/verificar_perfis_genexus.py`

## Workflow

1. Confirm the installation and lab for the selected stack.
2. State the validation mode: KB evidence, lab smoke check, manual checklist, or GXtest.
3. State the confidence level explicitly.
4. Refuse to validate `k2b` work on the `wwp` installation or the reverse.

## Guardrails

- No completion claim without a concrete validation mode.
- No stack-agnostic lab instructions.

## Outputs

- Validation path
- Matching lab and installation
- Confidence statement

## Handoff

- Route back to the selected stack skill once the validation path is fixed.
- Route to `genexus-stack-selector` if the stack is still ambiguous.
