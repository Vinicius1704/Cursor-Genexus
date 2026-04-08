---
id: v03-genexus-gam
titulo: GeneXus e GAM como base de leitura do portal
data_referencia: 2026-04-07
snapshot: C:\\KBs\\ExternalProject
escopo: conceitos essenciais de KB, preferencias e GAM
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
  - gam
fontes_principais:
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
  - ../../analises/2026-04-07-externalproject-erp-kb-inspecao.md
confianca_maxima: confirmado
relacionados:
  - README.md
  - 04-gerado-vs-customizado.md
tags:
  - genexus
  - gam
  - kb
---

# GeneXus e GAM

## Leitura executiva

GeneXus e a camada base da KB, mas o ExternalProject mostra que GAM nao e detalhe acessorio: ele participa da definicao de seguranca, identidade e aplicacao. Por isso o portal trata GeneXus e GAM juntos quando o tema e leitura da plataforma.

## Leitura cruzada com fontes oficiais

- KB preferences: `https://wiki.genexus.com/commwiki/wiki?6775,Tools+-+Options+-+Knowledge+Base=`
- GAM repositories and applications: `https://wiki.genexus.com/commwiki/wiki?18685,Managing+GAM+Repositories+and+GAM+Applications+in+GX+development+time=`

## Fatos observaveis na KB

- `IntegratedSecurityLevel=SecurityHigh`.
- `PWFEnableGamRolesSynchronization=Yes`.
- `GAM` como data store.
- `ApiFiles` com artefatos de GAM.

## Uso pratico

Se o pedido e sobre autenticacao, autorizacao, aplicacao ou repositorio, este capitulo e a base. Se o pedido for sobre objeto de tela ou menu, siga para K2BTools e WorkWithPlus.

