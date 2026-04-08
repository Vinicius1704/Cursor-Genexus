---
id: v02-hotspots-familias
titulo: Hotspots e familias funcionais do ExternalProject
data_referencia: 2026-04-07
snapshot: C:\\KBs\\ExternalProject
escopo: mapa rapido das areas mais densas da KB
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
  - gam
  - k2btools
  - workwithplus
fontes_principais:
  - ../../analises/2026-04-07-externalproject-erp-kb-inspecao.md
  - ../../analises/2026-04-06-externalproject-erp-xpz-dossie.md
  - ../../analises/2026-04-06-externalproject-erp-xpz-inventario.json
confianca_maxima: confirmado
relacionados:
  - README.md
  - 01-perfil-geral.md
tags:
  - hotspots
  - wwp
  - k2b
  - negocio
---

# Hotspots e familias funcionais

## Leitura executiva

O ExternalProject tem um grupo pequeno de objetos que aparecem repetidamente como pontos de concentracao. Eles combinam negocio, menu, seguranca e fluxo de trabalho. Para estudar a KB sem se perder, o portal trata essas areas como hotspots.

## Hotspots confirmados

### Menu e seguranca

- `K2BListAllMenusInitializations`
- `K2BListAllStaticMenus`
- `K2BGetUserMenu`
- `K2BFSG.FastStartGAMMenuLoader`
- `K2BFSG.GAMApplicationMenuToK2BMultiLevelMenu`

### Navegacao WorkWithPlus

- `WWPedido`
- `ExportWWPedido`
- `ReportWWPedido`
- `WWMenu`
- `WWMenuSubmenu`

### Colaboracao e notificacoes K2B

- `K2BTools.Comments.*`
- `K2BTools.Notifications.*`
- `K2BTools.Meetings.*`

### Negocio e carga

- `GenericLoadRoutine`
- `prCargaSistema`
- `APIAtulizaClienteEmpresas`
- `prAPIClienteEmpresaCRUD`

## Uso pratico

- Se a pergunta for sobre acesso, comece pelo bloco de menu e seguranca.
- Se a pergunta for sobre listagens e telas de consulta, comece pelo bloco WorkWithPlus.
- Se a pergunta for sobre integracao ou carga, comece pelo bloco de negocio e carga.
- Se a pergunta for sobre recursos de framework, pesquise o objeto por familia antes de abrir conclusao tecnica.

