---
id: v09-wwp-authoring
titulo: Autoria com WorkWithPlus
data_referencia: 2026-04-08
snapshot: ExternalProject
escopo: superficie WWPBaseObjects, Work With e telas de negocio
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
  - ../../analises/2026-04-08-externalproject-autoria-wwp.md
  - ../../analises/2026-04-08-externalproject-kb-authoring-dossie.md
  - 02-wwp-prompts-e-dynamic-forms.md
  - ../v07-fundamentos-de-autoria/04-data-providers-sdts-e-telas.md
tags:
  - wwp
  - workwith
  - externalproject
  - master-page
---

# Autoria com WorkWithPlus

## Leitura executiva

No stack `wwp`, a superficie de autoria se apoia em `WWPBaseObjects`, Work With customizados e recursos de produtividade do pattern. `ExternalProject` mostra isso com nitidez em `PessoaWW`, `SolicitacaoServicoWW`, `WWPBaseObjects.WorkWithPlusMasterPage` e `WWPBaseObjects.LoadMenu_GAMMenu`.

## Fatos observaveis

- Tema ativo `WorkWithPlusDS`.
- Muitos objetos `WWPBaseObjects.*`.
- `PessoaWW`, `PessoaWWExport`, `SolicitacaoServicoWW`, `SolicitacaoServicoWWGetFilterData`.

## Inferencias e confianca

- `confirmado`: `ExternalProject` e um estudo de caso `wwp`.
- `sinal forte`: superficies `WW` custom e `WWPBaseObjects` precisam ser lidas como camadas diferentes, nao como a mesma coisa.

## Leitura cruzada com fontes externas

- WorkWithPlus for Web.
- Working without base table.
- Filter Prompt e seguranca com GAM.

## Leitura cruzada com evidencia local

- `2026-04-08-externalproject-autoria-wwp.md`
- `2026-04-08-externalproject-kb-authoring-dossie.md`

## Riscos e limites

- Tentar portar patterns ou nomenclatura `k2b` para esse stack so gera ruido.
- Nem todo objeto `WW` e framework; muitos sao objetos de negocio apoiados pelo pattern.

## Uso pratico

- Use `PessoaWW` e `SolicitacaoServicoWW` como exemplares de tela de negocio.
- Use `WWPBaseObjects.*` como exemplares de infraestrutura do pattern.
