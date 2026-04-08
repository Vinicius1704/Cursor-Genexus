---
id: v02-perfil-geral-externalproject-erp
titulo: Perfil geral do ExternalProject
data_referencia: 2026-04-07
snapshot: C:\\KBs\\ExternalProject
escopo: retrato sintetico da KB e dos sinais mais fortes
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
  - gam
  - k2btools
  - workwithplus
fontes_principais:
  - ../../analises/2026-04-07-externalproject-erp-kb-inspecao.md
  - ../../analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md
  - ../../analises/2026-04-06-externalproject-erp-xpz-dossie.md
confianca_maxima: confirmado
relacionados:
  - README.md
  - 02-menu-seguranca-gam.md
tags:
  - perfil
  - externalproject-erp
  - k2btools
  - wwp
---

# Perfil geral

## Leitura executiva

O `ExternalProject` aparenta ser uma KB de ERP com forte uso de `K2BTools`, convivendo com `WorkWithPlus` e `GAM`. A leitura da configuracao local mostra nao apenas a presenca dessas tecnologias, mas tambem a forma como elas se cruzam no nivel de menu, navegacao e seguranca.

O fato mais importante para o portal e que essa KB nao deve ser lida como "GeneXus puro". Ela e uma KB baseada em GeneXus, mas mediada por camadas de framework que organizam a geracao e a experiencia de uso.

## Fatos observaveis

- `GeneXus 18.0.187794 U14`.
- `Theme=AriesCustom`.
- `IntegratedSecurityLevel=SecurityHigh`.
- `PWFEnableGamRolesSynchronization=Yes`.
- `K2BToolsStatus=Active` em varias seccoes do `model.ini`.
- Data store `GAM` presente.
- `UserControls` contem `data001`.
- `nav_objs.xml` possui varias entradas de `K2B*`, `WW*`, `ExportWW*`, `ReportWW*` e `GAM*`.

## Interpretacao segura

- `K2BTools` parece ser a camada organizadora principal.
- `WorkWithPlus` aparece na superficie de navegacao e nos relatÃ³rios/exportacoes.
- `GAM` funciona como eixo de identidade e permissao.
- O projeto mistura objetos gerados, objetos de suporte e areas customizadas de negocio.

## Uso pratico

Use este perfil como pagina de entrada para responder perguntas do tipo:

- "Que tipo de KB e esta?"
- "Que frameworks dominam?"
- "Onde provavelmente esta o menu?"
- "Onde esta a linha entre padrao e customizacao?"

