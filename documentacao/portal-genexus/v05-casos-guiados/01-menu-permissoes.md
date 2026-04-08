---
id: portal-genexus-v05-01
titulo: Menu e Permissoes
data_referencia: 2026-04-07
snapshot: ExternalProject
escopo: jornada guiada para menu, permissao e GAM
tipo: capitulo
stack_profile: generic
frameworks:
  - gam
  - k2btools
  - genexus
fontes_principais:
  - ../../analises/2026-04-07-externalproject-erp-kb-inspecao.md
  - ../../../utilitarios/search_nav_objects.py
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
confianca_maxima: confirmado
relacionados:
  - 05-quando-abrir-o-que.md
tags:
  - menu
  - permissao
  - gam
---

# Menu e Permissoes

## Leitura executiva

Este caso guiado resolve o caminho mais recorrente do projeto: descobrir se um problema de menu nasce de visibilidade, permissao, carga inicial ou ponte entre K2B e GAM.

## Como ler o problema

Quando a duvida e "por que um menu aparece ou nao aparece", a primeira pergunta e se o caminho veio do GAM, do K2B ou de um objeto custom.
No ExternalProject, a evidencia local mostra convivencia entre `K2BFSG.*`, `WW*` e objetos custom de menu.

## Sequencia pratica

1. Busque o nome no `nav_objs.xml`.
2. Verifique se ha familia `k2b`, `wwp`, `gam` ou `custom`.
3. Compare com o dossie e com o `model.ini`.
4. Identifique se o carregamento do menu acontece por orquestracao do K2B ou por codigo proprio.

## Sinais que merecem mais atencao

- `K2BListAllMenusInitializations`
- `K2BListAllStaticMenus`
- `K2BFSG.FastStartGAMMenuLoader`
- `K2BFSG.GAMApplicationMenuToK2BMultiLevelMenu`
- `prCRUDGAMMenu`

## Uso pratico

Ao final, a resposta deve dizer se o problema esta em:
- carga do menu
- permissao GAM
- ponte K2B
- extensao custom

