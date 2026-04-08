---
name: genexus-stack-selector
description: Use when a GeneXus authoring request needs an explicit choice between generic GeneXus, K2BTools, or WorkWithPlus before giving any practical guidance.
---

# GeneXus Stack Selector

Stack target: generic

Use this skill as the operational entry point for GeneXus authoring.

## Core rule

- Pick one stack before giving any recipe: `generic`, `k2b`, or `wwp`.
- Refuse mixed-stack guidance.
- Route `ExternalProject` to `k2b`.
- Route `ExternalProject` to `wwp`.

## Primary references

- `documentacao/portal-genexus/README.md`
- `documentacao/portal-genexus/v07-fundamentos-de-autoria/README.md`
- `documentacao/portal-genexus/v08-trilha-k2btools/README.md`
- `documentacao/portal-genexus/v09-trilha-workwithplus/README.md`

## Workflow

1. Confirm whether the request is `generic`, `k2b`, or `wwp`.
2. If a KB is available, use `python utilitarios/catalogar_objetos_autoria.py --kb-dir "<kb_dir>" --stack <perfil>`.
3. If the KB rejects the requested stack, stop and reroute.
4. Read the matching portal volume before offering practical steps.

## Output expectations

- State the selected stack.
- State the lab and KB that match the stack.
- State what must not be mixed with it.
