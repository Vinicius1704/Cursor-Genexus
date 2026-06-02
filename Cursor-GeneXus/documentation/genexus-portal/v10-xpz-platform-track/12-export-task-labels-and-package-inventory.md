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
- cruzar `exportTaskLabel`, `ObjectList`, `IncludeItems` e XML candidato antes de gerar XPZ;
- manter historico `export-task-label-matrix-*` apenas como fonte resumida de aprendizado.

## Contrato Delta-Only

O inventario de pacote deve representar o delta real da frente:

- objetos criados;
- objetos materialmente alterados;
- dependencias minimas desses objetos.

Nao entram por default:

- propriedades globais de `KnowledgeBase`;
- `Source/Version` ou `Source/Environment`;
- catalogo global `Attributes`;
- objetos inalterados;
- Dependencies herdadas da referencia sem uso pelo delta.

Para export MSBuild, `ObjectList` e obrigatorio e `ReferenceType=Minimal` e o padrao local. Para import MSBuild, `IncludeItems` ou `ObjectList` e obrigatorio e `ImportKBInformation=false` e o padrao local.

## Bloqueios

- nao copiar XPZ ou JSON bruto de KB externa;
- nao declarar que o pacote importa no GeneXus sem validacao externa;
- nao aceitar divergencia entre label, ObjectList e inventario.
- nao aceitar pacote cujo inventario esteja vazio, amplo demais ou contaminado por metadata global.
