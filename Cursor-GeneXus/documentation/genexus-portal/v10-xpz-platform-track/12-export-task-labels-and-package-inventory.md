---
id: v10-xpz-export-task-labels-package-inventory
titulo: Export Task Labels E Inventario De Pacote
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
fontes_principais:
  - ../../genexus-knowledge/cards/remote-markdown/remote-10a-gx-export-task-labels-md.md
  - ../../genexus-knowledge/cards/remote-markdown/remote-xpz-builder-quality-checklist-md.md
confianca_maxima: sinal forte
relacionados:
  - 04-remote-markdown-coverage.md
  - 11-source-sanity-package-and-drift-gates.md
tags:
  - portal
  - generic
  - xpz
  - export-task-label
  - package-inventory
---

# Export Task Labels E Inventario De Pacote

A rodada `b00e213` adiciona a superficie curada de `exportTaskLabel`, inventario de pacote e alias operacional `WorkWith` -> `WorkWithForWeb`. A regra local e validar identidade de objeto e tipo declarado antes de empacotar, sem promover matrizes historicas ou JSON empirico para memoria fixa.

## Uso Do Agente

- tratar `exportTaskLabel` como contrato de rastreabilidade do pacote;
- resolver alias `WorkWith` para `WorkWithForWeb` quando o inventario real confirmar esse tipo;
- exigir inventario do pacote antes de declarar cobertura de importacao;
- manter historico `export-task-label-matrix-*` apenas como fonte resumida de aprendizado.

## Bloqueios

- nao copiar XPZ ou JSON bruto de KB externa;
- nao declarar que o pacote importa no GeneXus sem validacao externa;
- nao aceitar divergencia entre label, ObjectList e inventario.
