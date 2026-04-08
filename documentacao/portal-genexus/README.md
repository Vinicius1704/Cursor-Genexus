---
id: portal-genexus-readonly
titulo: Portal Enciclopedico Read-Only para GeneXus, GAM, K2BTools e WorkWithPlus
data_referencia: 2026-04-07
snapshot: ExternalProject
escopo: portal central de consulta e estudo em PT-BR
tipo: portal
frameworks:
  - genexus
  - gam
  - k2btools
  - workwithplus
fontes_principais:
  - ../guias/genexus-kb-readonly-playbook.md
  - ../analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md
  - ../analises/2026-04-07-externalproject-erp-kb-inspecao.md
  - ../referencias/genexus-k2b-wwp-gam-fontes.md
confianca_maxima: confirmado
relacionados:
  - v01-fundamentos/README.md
  - v02-atlas-externalproject-erp/README.md
  - v03-frameworks-e-padroes/README.md
  - v04-operacao-e-diagnostico/README.md
  - v05-casos-guiados/README.md
  - v06-referencias-e-apendices/README.md
tags:
  - portal
  - kb-readonly
  - externalproject-erp
---

# Portal Enciclopedico Read-Only

## Leitura executiva

Este portal organiza o estudo do KB `ExternalProject` em modo somente leitura e separa o conteudo em volumes tematicos para servir tanto a humanos quanto a agentes.
Ele nao substitui os artefatos originais; ele cria uma camada de navegacao, decisao e referencia sobre o que ja foi medido, analisado e confirmado.

O foco aqui e operacional: decidir o que olhar, em que ordem, com qual ferramenta, e quando confiar em um sinal local, em uma fonte oficial ou em um caso da comunidade.

## Regras do portal

- `C:\KBs\ExternalProject` continua intocavel para escrita.
- Todo o material novo vive no workspace atual.
- Cada pagina deve separar fato, inferencia e limite.
- A classificacao deve usar `confirmado`, `sinal forte`, `sinal fraco` ou `desconhecido`.
- As fontes externas ficam sempre separadas em `oficial`, `pratica validada` e `comunidade`.

## Mapa de leitura

1. Comece pelos fundamentos e pela disciplina de evidencias.
2. Passe pelo atlas do ExternalProject para entender o que esta na KB real.
3. Leia os volumes de framework para reconhecer padroes gerados e convencoes.
4. Use a metade operacional quando precisar decidir, diagnosticar ou orientar uma acao.
5. Feche nos apendices quando precisar de fontes, glossario ou atalho de consulta.

## Volumes existentes e novos

| Volume | Status | Foco | Entrada principal |
| --- | --- | --- | --- |
| v01 - Fundamentos | existente | metodo de leitura read-only | [Playbook de leitura](../guias/genexus-kb-readonly-playbook.md) |
| v02 - Atlas ExternalProject | existente | dossie e inspecao da KB | [Dossie](../analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md) |
| v03 - Frameworks e padroes | existente | fontes e heuristicas base | [Catalogo de fontes](../referencias/genexus-k2b-wwp-gam-fontes.md) |
| v04 - Operacao e diagnostico | novo | matrizes e leitura operacional | [README do volume](v04-operacao-e-diagnostico/README.md) |
| v05 - Casos guiados | novo | cenarios prontos de decisao | [README do volume](v05-casos-guiados/README.md) |
| v06 - Referencias e apendices | novo | catalogo de fontes e atalho de consulta | [README do volume](v06-referencias-e-apendices/README.md) |

## Como este portal conversa com o restante do workspace

- Os dossies em `documentacao/analises/` sao o registro factual.
- Os guias em `documentacao/guias/` sao o metodo de trabalho.
- As referencias em `documentacao/referencias/` sao a ponte para fontes externas.
- Os utilitarios em `utilitarios/` produzem evidencias reproduziveis.
- As skills em `habilidades-em-preparacao/` continuam como a camada de uso operacional, mesmo que o portal seja a porta de entrada humana.

## Uso pratico

- Para entender o projeto rapido, leia primeiro o v04 e o v05.
- Para justificar uma conclusao, volte ao v02 e ao v06.
- Para explicar um comportamento de framework, ancore a resposta em v03 e nas fontes oficiais.

