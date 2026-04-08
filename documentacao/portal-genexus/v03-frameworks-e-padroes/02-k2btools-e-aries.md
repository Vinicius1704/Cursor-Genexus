---
id: v03-k2btools-aries
titulo: K2BTools e Aries no ExternalProject
data_referencia: 2026-04-07
snapshot: C:\\KBs\\ExternalProject
escopo: design system, menus, entity services e estrutura Aries
tipo: capitulo
stack_profile: generic
frameworks:
  - k2btools
fontes_principais:
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
  - ../../analises/2026-04-07-externalproject-erp-kb-inspecao.md
  - ../../analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md
confianca_maxima: confirmado
relacionados:
  - README.md
  - 04-gerado-vs-customizado.md
tags:
  - k2btools
  - aries
  - menumodel
  - entity-services
---

# K2BTools e Aries

## Leitura executiva

O ExternalProject usa K2BTools como uma camada estrutural forte. O tema Aries, o menu vertical e os recursos de Entity Services e K2BMenu mostram que grande parte da experiencia visual e de navegacao nasce do framework, nao do projeto puro.

## Leitura cruzada com fontes oficiais

- Entity Services: `https://wiki.k2btools.com/k2btools/wiki?22151,Creating+an+Entity+Services+instance`
- Aries samples: `https://wiki.k2btools.com/k2btools/wiki?22496,Aries+sample+applications`
- Services builder: `https://wiki.k2btools.com/k2btools/servlet/wiki?22802,Services+builder+basic+concepts=`

## Fatos observaveis na KB

- `K2BToolsStatus=Active`.
- `Resources:K2BEntityServices==10.3`.
- `Resources:K2BMenu=K2BMenuBasicObjects=16.0`.
- `selectedThemeName=K2BTools.DesignSystems.Aries.Aries`.
- `selectedMasterPageName=K2BTools.DesignSystems.Aries.MasterPage1_VerticalMenu`.
- `K2BTools_Module_*` e `K2BTools_Theme_*` em `model.ini`.

## Uso pratico

Leia este capitulo quando a pergunta for sobre:

- menu gerado ou atualizado por padrao
- design system e master page
- Entity Services e objetos gerados
- notificacoes, comentarios e outros blocos K2B

