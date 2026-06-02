---
id: v10-xpz-structural-reading
titulo: Leitura Estrutural XPZ
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
fontes_principais:
  - README.md
  - ../../analyses/2026-04-29-gxbrasil-xpz-platform-curation.md
confianca_maxima: confirmado
relacionados:
  - ../../../skills-in-preparation/genexus-xpz-reader/SKILL.md
  - ../../../skills-in-preparation/genexus-validation-and-gxtest/SKILL.md
tags:
  - portal
  - generic
  - xpz
  - reading
---

# Leitura Estrutural XPZ

Leitura XPZ comeca tratando o pacote como evidencia, nao como garantia de importacao. Um XPZ pode estar bem formado como ZIP/XML e ainda falhar por header incompleto, Dependencies ausentes, objeto incompativel ou erro de especificacao no GeneXus.

## O que observar

- blocos `KMW`, `Source`, `KnowledgeBase`, `Attributes` e `Dependencies`
- objetos, nomes, GUIDs, Parts e fontes CDATA
- variaveis declaradas dentro de cada Part
- relacao entre `Dependencies` e os tipos usados nos objetos
- presenca de `ObjectsIdentityMapping` quando o export trouxer esse bloco

Para leitura, `KnowledgeBase`, filhos `Version`/`Environment` de `Source` e `Attributes` globais sao evidencia contextual. Para pacote de importacao delta, esses blocos nao devem ser copiados: o XPZ candidato deve carregar apenas objetos novos ou alterados e dependencias minimas.

## Evidencia e confianca

Leitura estrutural pode confirmar existencia de nos XML, valores e relacoes internas do pacote. Ela nao confirma que a KB destino aceita o pacote, que a especificacao passa ou que o runtime funciona.

## Skill principal

Use [genexus-xpz-reader](../../../skills-in-preparation/genexus-xpz-reader/SKILL.md) para conduzir a leitura e [genexus-validation-and-gxtest](../../../skills-in-preparation/genexus-validation-and-gxtest/SKILL.md) quando a leitura virar diagnostico de erro.
