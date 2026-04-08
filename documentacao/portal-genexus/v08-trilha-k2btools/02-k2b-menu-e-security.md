---
id: v08-k2b-menu-e-security
titulo: Menu, seguranca e GAM com K2B
data_referencia: 2026-04-08
snapshot: C:\\KBs\\ExternalProject
escopo: menu, permissao e startup flow na trilha K2B
tipo: capitulo
stack_profile: k2b
frameworks:
  - genexus
  - gam
  - k2btools
fontes_principais:
  - ../../analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
confianca_maxima: confirmado
relacionados:
  - README.md
  - 01-k2b-authoring.md
  - ../v05-casos-guiados/01-menu-permissoes.md
tags:
  - k2b
  - menu
  - permissao
  - gam
---

# Menu, seguranca e GAM com K2B

## Leitura executiva

Na trilha `k2b`, menu e seguranca devem ser lidos juntos. `K2BFSG.FastStartGAMMenu` e os objetos `K2BListAll*` formam a espinha de inicializacao e visibilidade, com `GAM` como backbone de acesso.

## Fatos observaveis

- `K2BFSG.FastStartGAMMenu`
- `K2BListAllMenusInitializations`
- `K2BListAllStaticMenus`
- datastore `GAM` presente

## Inferencias e confianca

- `confirmado`: o fluxo de menu do estudo de caso e k2b+gam.
- `sinal forte`: qualquer alteracao de visibilidade precisa ser validada contra startup, permissoes e inicializacao.

## Leitura cruzada com fontes externas

- GAM applications registration.
- Entity Services e patterns K2B relacionados a menu e infraestrutura.

## Riscos e limites

- Esconder item de menu nao implica bloquear URL.
- Permissao em `GAM` sem acoplamento ao startup continua incompleta.

## Uso pratico

- Se o pedido for "entender menu/permissoes", use primeiro este capitulo.
- Se o pedido for "criar" algo nessa area, mantenha a trilha presa ao laboratorio `k2b`.
