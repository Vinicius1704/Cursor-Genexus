---
id: v10-xpz-empirical-xml-corpus
titulo: Corpus Empirico XPZ XML
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
fontes_principais:
  - README.md
  - 04-remote-markdown-coverage.md
confianca_maxima: sinal forte
relacionados:
  - ../../../skills-in-preparation/genexus-xpz-reader/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-builder/SKILL.md
  - ../../../templates/README.md
tags:
  - portal
  - generic
  - xpz
  - xml
  - corpus
---

# Corpus Empirico XPZ XML

Este capitulo consolida os documentos remotos de base empirica, matriz de Part Types, campos estaveis, campos variaveis, diffs estruturais e moldes sanitizados. A leitura local trata esses dados como padroes de observacao, nao como contrato universal do GeneXus.

## Blocos estruturais

O corpus reforca que XPZ deve ser lido a partir de blocos confirmaveis: `KMW`, `Source`, `KnowledgeBase`, `Attributes`, `Dependencies`, `Objects`, `Part`, `Source` e `ObjectsIdentityMapping`. A ausencia de um bloco pode ser normal em um export parcial ou um risco para autoria, dependendo da operacao pretendida.

Leitura nao implica copia. Para gerar pacote importavel, `KnowledgeBase`, `Version`, `Environment` e `Attributes` globais devem ficar fora do delta, a menos que o proprio objeto candidato seja uma criacao/alteracao explicita dessa familia. O pacote deve carregar o menor conjunto de objetos e dependencias que descreve a mudanca.

## Part Types e familias

Part Types precisam ser resolvidos a partir de `Dependencies` ou referencia valida da mesma KB. A trilha local nao fixa GUIDs como verdades globais; ela ensina a extrair e reutilizar GUIDs de referencia.

## Campos estaveis e variaveis

Campos estruturais e metadados de ambiente devem ser separados. Nomes, usuarios, caminhos, timestamps, GUIDs e dados de origem podem variar entre exports e nao devem virar template fixo sem revisao.

## Moldes sanitizados

Os moldes remotos inspiram os templates locais, mas o workspace versiona apenas exemplos neutros. Qualquer template que receber GUID, nome real de objeto ou path de KB passa a ser artefato operacional temporario.

## Uso local

- use `genexus-xpz-reader` para identificar blocos e riscos
- use `genexus-xpz-builder` para reutilizar somente metadata minima e dependencias do delta
- use `templates/README.md` para modelos iniciais de objeto e wrappers XPZ
