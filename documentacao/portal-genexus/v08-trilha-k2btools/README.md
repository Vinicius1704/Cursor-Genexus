---
id: v08-trilha-k2btools
titulo: Trilha K2BTools
data_referencia: 2026-04-08
snapshot: C:\\KBs\\ExternalProject
escopo: autoria GeneXus com K2BTools e GAM em laboratorio isolado
tipo: volume
stack_profile: k2b
frameworks:
  - genexus
  - gam
  - k2btools
fontes_principais:
  - ../../analises/2026-04-07-externalproject-erp-kb-inspecao.md
  - ../../analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
confianca_maxima: confirmado
relacionados:
  - ../v07-fundamentos-de-autoria/README.md
  - 01-k2b-authoring.md
  - 02-k2b-menu-e-security.md
  - 03-laboratorio-k2b-e-segregacao.md
tags:
  - k2b
  - externalproject-erp
  - autoria
---

# Volume 8 - Trilha K2BTools

## Leitura executiva

Esta trilha traduz o conhecimento do `ExternalProject` para autoria segura com `K2BTools`. Ela assume instalacao dedicada em `C:\Program Files (x86)\Genexus U14 K2B Tools` e trata `K2BFSG`, `K2BListAll*`, `GenericLoadRoutine`, `WWPedido` e APIs custom como estudos de caso centrais.

## Regras da trilha

- KB exemplar: `C:\KBs\ExternalProject`
- Instalacao alvo: `C:\Program Files (x86)\Genexus U14 K2B Tools`
- Laboratorio alvo: `artefatos/temporarios/laboratorios/gx18u14-k2btools/`
- Nunca reutilizar receita desta trilha na instalacao `wwp`

## Capitulos

1. [Autoria com K2BTools](01-k2b-authoring.md)
2. [Menu, seguranca e GAM com K2B](02-k2b-menu-e-security.md)
3. [Laboratorio K2B e segregacao](03-laboratorio-k2b-e-segregacao.md)

## Uso pratico

- Use este volume quando o stack ja estiver confirmado como `k2b`.
- Use o laboratorio dedicado para qualquer ajuste que precise de prova pratica de segregacao.
- Se a tarefa for de leitura apenas, combine com o atlas do `ExternalProject`.
