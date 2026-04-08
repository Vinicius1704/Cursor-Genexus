---
id: v02-atlas-externalproject-erp
titulo: Atlas do ExternalProject em modo read-only
data_referencia: 2026-04-07
snapshot: C:\\KBs\\ExternalProject
escopo: perfil tecnico do projeto e hotspots centrais
tipo: volume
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
  - ../README.md
  - ../v01-fundamentos/README.md
  - ../v03-frameworks-e-padroes/README.md
tags:
  - externalproject-erp
  - atlas
  - hotspots
  - menu
  - permissao
---

# Atlas do ExternalProject

## Leitura executiva

Este volume descreve a KB real como um sistema composto por nucleo de negocio, camada de menu e seguranca, e varias extensoes de framework. O atlas nao tenta explicar tudo de uma vez; ele aponta onde estao as areas densas e por que elas importam.

Os fatos locais mais fortes mostram uma KB com `K2BTools` ativo, `GAM` presente como data store e uma base visual `AriesCustom`, com navegacao vertical e menu estruturado.

## Capitulos

- [Perfil geral do projeto](01-perfil-geral.md)
- [Menu, seguranca e GAM](02-menu-seguranca-gam.md)
- [Hotspots e familias funcionais](03-hotspots-e-familias.md)

## Leitura do atlas

Leitura sugerida:

1. Comece pelo perfil geral.
2. Depois entenda a costura entre menu, permissao e identidade.
3. Por fim, olhe os hotspots para localizar rapidamente o que tende a ser consultado com mais frequencia.

## O que o atlas resolve

- Evita espalhar o estudo da KB em milhares de nomes soltos.
- Mostra quais familias de objeto dominam a superficie de navegacao.
- Ajuda a decidir se uma questao pertence ao negocio, ao framework ou a um ponto de integracao.

## Uso pratico

- Use este volume para localizar rapidamente hotspots, familias de objeto e areas de maior densidade.
- Quando a duvida virar classificacao de framework, siga para o v03.

