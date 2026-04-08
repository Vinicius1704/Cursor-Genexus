---
id: v08-k2b-authoring
titulo: Autoria com K2BTools
data_referencia: 2026-04-08
snapshot: C:\\KBs\\ExternalProject
escopo: patterns, extensao segura e estudos de caso K2B
tipo: capitulo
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
  - README.md
  - 02-k2b-menu-e-security.md
  - ../v07-fundamentos-de-autoria/02-transactions-e-bc.md
tags:
  - k2b
  - pattern
  - aries
  - externalproject-erp
---

# Autoria com K2BTools

## Leitura executiva

No stack `k2b`, a regra principal e preservar a fronteira entre objeto base, configuracao do pattern e customizacao segura. `ExternalProject` mostra um ambiente hibrido onde `K2BTools` orquestra menu, seguranca e parte da superficie, enquanto objetos de negocio e APIs continuam custom.

## Fatos observaveis

- Tema ativo `AriesCustom`.
- `K2BToolsStatus=Active`.
- Objetos relevantes: `K2BFSG.FastStartGAMMenu`, `K2BListAllMenusInitializations`, `K2BListAllStaticMenus`, `WWPedido`, `prAPIClienteEmpresaCRUD`.

## Inferencias e confianca

- `confirmado`: o stack do `ExternalProject` e `k2b`.
- `sinal forte`: `WWPedido` e correlatos mostram superficie de consulta/export acoplada ao ecossistema do projeto.

## Leitura cruzada com fontes externas

- K2BTools patterns: quando instanciar, regenerar e visualizar preview.
- Entity Services: quando usar como infraestrutura e nao como deposito de regra de negocio.

## Riscos e limites

- Editar artefato gerado como se fosse objeto autoral pode ser perdido na proxima regeneracao.
- Tentar portar recipe `k2b` para `wwp` quebra o contrato do projeto.

## Uso pratico

- Para telas e manutencao de entidade, comece pela transacao e depois verifique a camada de pattern.
- Para estudo de caso, use `WWPedido` como superficie e `prAPIClienteEmpresaCRUD` como contraponto de codigo custom.
