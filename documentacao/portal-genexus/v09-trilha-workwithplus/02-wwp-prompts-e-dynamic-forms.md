---
id: v09-wwp-prompts-dynamic-forms
titulo: Prompts, Dynamic Forms e menu GAM
data_referencia: 2026-04-08
snapshot: ExternalProject
escopo: recursos especificos de WorkWithPlus na trilha WWP
tipo: capitulo
stack_profile: wwp
frameworks:
  - genexus
  - gam
  - workwithplus
fontes_principais:
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
  - ../../analises/2026-04-08-externalproject-autoria-wwp.md
  - ../../analises/2026-04-08-externalproject-kb-authoring-dossie.md
confianca_maxima: confirmado
relacionados:
  - README.md
  - 01-wwp-authoring.md
  - ../../analises/2026-04-08-externalproject-autoria-wwp.md
  - ../../analises/2026-04-08-externalproject-kb-authoring-dossie.md
  - ../v05-casos-guiados/01-menu-permissoes.md
tags:
  - wwp
  - prompt
  - dynamic-forms
  - gam
---

# Prompts, Dynamic Forms e menu GAM

## Leitura executiva

Esta e a parte mais especifica da trilha `wwp`. `ExternalProject` traz um conjunto extenso de `WorkWithPlus.DynamicForms.*`, prompts e menu GAM carregado por `WWPBaseObjects.LoadMenu_GAMMenu`.

## Fatos observaveis

- `WorkWithPlus.DynamicForms.WWP_FormWW`
- `WorkWithPlus.DynamicForms.WWP_DF_Wizard_WC`
- `WorkWithPlus.DynamicForms.WWP_DF_LoadFormDefinition`
- `WWPBaseObjects.LoadMenu_GAMMenu`
- `GAMWWUsers`, `GAMWWRoles`, `GAMWWAppMenus`

## Inferencias e confianca

- `confirmado`: Dynamic Forms e menu GAM fazem parte da trilha `wwp` do estudo de caso.
- `sinal forte`: prompts, filtros e master pages devem ser pensados junto com a infraestrutura WWP.

## Leitura cruzada com fontes externas

- WorkWithPlus docs para `Filter Prompt`.
- WorkWithPlus for Web para fluxo de setup e produtividade.

## Leitura cruzada com evidencia local

- `2026-04-08-externalproject-autoria-wwp.md`
- `2026-04-08-externalproject-kb-authoring-dossie.md`

## Riscos e limites

- Dynamic Forms traz infraestrutura propria; nao deve ser explicado com semantica `k2b`.
- `GAMWW*` e `LoadMenu_GAMMenu` formam um ecossistema proprio de menu e seguranca.

## Uso pratico

- Se a tarefa mencionar `Prompt`, `Dynamic Forms`, `WWPBaseObjects` ou `GAMWW*`, este e o primeiro capitulo da trilha.
