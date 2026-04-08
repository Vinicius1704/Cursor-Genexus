---
id: v02-menu-seguranca-gam
titulo: Menu, seguranca e GAM no ExternalProject
data_referencia: 2026-04-07
snapshot: C:\\KBs\\ExternalProject
escopo: leitura da costura entre menu, autenticacao e permissao
tipo: capitulo
stack_profile: generic
frameworks:
  - gam
  - k2btools
  - genexus
fontes_principais:
  - ../../analises/2026-04-07-externalproject-erp-kb-inspecao.md
  - ../../analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
confianca_maxima: confirmado
relacionados:
  - README.md
  - 01-perfil-geral.md
tags:
  - menu
  - permissao
  - gam
  - seguranca
---

# Menu, seguranca e GAM

## Leitura executiva

A KB mostra uma estrutura onde menu, permissao e identidade nao estao isolados. O fluxo observado envolve `K2BListAllMenusInitializations`, `K2BListAllStaticMenus`, `K2BGetUserMenu`, `K2BFSG.FastStartGAMMenuLoader` e procedimentos customizados de permissao.

O portal trata esse conjunto como uma mesma zona de leitura, porque em KBs com K2B e GAM o menu costuma ser a porta de entrada da permissao real.

## Fatos observaveis

- `IntegratedSecurityLevel=SecurityHigh`.
- `PWFEnableGamRolesSynchronization=Yes`.
- `GAM` aparece como data store.
- `model.ini` aponta recursos `K2BEntityServices` e `K2BMenu`.
- `nav_objs.xml` inclui `K2BFSG.GAMApplicationMenuToK2BMultiLevelMenu`.
- `nav_objs.xml` inclui `prGetPermissoesGrupoByMenu`, `prCRUDGAMMenu` e `prSubstituiMenuPrincipal`.

## Leitura cruzada

Fontes externas que ajudam a ler esse bloco:

- GeneXus GAM repository/app management: `https://wiki.genexus.com/commwiki/wiki?18685,Managing+GAM+Repositories+and+GAM+Applications+in+GX+development+time=`
- K2BTools GAM menu integration: `https://wiki.k2btools.com/k2btools/wiki?21267,Creating+application+menus+using+the+GAM+integration+module=`
- K2BTools menu display: `https://wiki.k2btools.com/k2btools/wiki?20750,How+to+show+the+menu+in+your+application=`

Essas referencias reforcam que menu pode ser carregado por K2B, espelhado para GAM e apresentado no master page sem ser apenas uma lista visual.

## Uso pratico

Quando a duvida for "quem controla acesso aqui?", este e o primeiro lugar a consultar. O centro de leitura e a combinacao:

1. `model.ini`
2. `nav_objs.xml`
3. `K2B*` de menu
4. objetos `GAM*`
5. procedures customizadas de permissao

