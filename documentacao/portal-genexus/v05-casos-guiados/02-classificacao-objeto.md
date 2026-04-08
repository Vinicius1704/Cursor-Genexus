---
id: portal-genexus-v05-02
titulo: Classificacao de Objeto
data_referencia: 2026-04-07
snapshot: ExternalProject
escopo: jornada guiada para classificar objetos gerados ou custom
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
  - k2btools
  - workwithplus
  - gam
fontes_principais:
  - ../../analises/2026-04-07-externalproject-erp-kb-inspecao.md
  - ../../../utilitarios/search_nav_objects.py
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
confianca_maxima: confirmado
relacionados:
  - 03-customizacao-pattern.md
  - ../v07-fundamentos-de-autoria/01-stack-selector-e-perfis.md
  - ../v08-trilha-k2btools/01-k2b-authoring.md
  - ../v09-trilha-workwithplus/01-wwp-authoring.md
tags:
  - classificacao
  - gerado
  - custom
---

# Classificacao de Objeto

## Leitura executiva

Este caso guiado serve para classificar rapidamente um objeto como framework, custom ou hibrido antes de aprofundar a leitura. A meta aqui e evitar conclusoes precipitadas baseadas apenas em prefixo.

## Regra curta

Se o nome e o caminho apontam para `K2B`, `WWP` ou `GAM`, o objeto provavelmente pertence a uma camada de framework.
Se o objeto nao entra nessas familias, mas referencia essas camadas, ele tende a ser custom sobre padrao.

## Ordem de classificacao

1. `nav_objs.xml`
2. `model.ini`
3. dossie da KB
4. fonte oficial do framework
5. leitura do objeto interno, se ainda necessario

## Sinais uteis

- `WWPedido`, `ExportWWPedido`, `ReportWWPedido` indicam trilha WWP.
- `K2BTools.Notifications.*` e `K2BTools.Comments.*` indicam trilha K2B.
- `K2BFSG.*` normalmente aponta para orquestracao.
- `MenuGeneral`, `Menu`, `EntityManagerMenu` aparecem como custom com convivio de padrao.
- `WWPBaseObjects.*`, `WorkWithPlus.DynamicForms.*`, `PessoaWW` e `SolicitacaoServicoWW` indicam trilha WWP.
- `GAMWW*` costuma ser GAM operando dentro do ecossistema WWP, nao K2B.

## Uso pratico

Fale sempre em termos de:
- `confirmado`
- `sinal forte`
- `sinal fraco`
- `desconhecido`

Depois de classificar:
- se for `k2b`, siga para o v08
- se for `wwp`, siga para o v09
- se ainda nao houver stack claro, fique no v07

