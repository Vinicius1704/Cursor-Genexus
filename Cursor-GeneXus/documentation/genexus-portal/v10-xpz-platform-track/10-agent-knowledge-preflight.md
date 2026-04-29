---
id: v10-xpz-agent-knowledge-preflight
titulo: Preflight Agentico Da Knowledge Layer
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
fontes_principais:
  - README.md
  - ../../genexus-knowledge/README.md
confianca_maxima: confirmado
relacionados:
  - ../../references/genexus-knowledge-manifest.json
  - ../../genexus-knowledge/cards/concepts/xpz-agent-preflight.md
  - ../../genexus-knowledge/cards/concepts/xpz-conservative-builder.md
  - ../../genexus-knowledge/cards/concepts/xpz-kb-intelligence-index.md
  - ../../genexus-knowledge/cards/concepts/xpz-msbuild-headless.md
  - ../../genexus-knowledge/cards/concepts/xpz-source-sanity-gate.md
  - ../../genexus-knowledge/cards/concepts/xpz-package-round-collision.md
tags:
  - portal
  - generic
  - xpz
  - preflight
  - knowledge
---

# Preflight Agentico Da Knowledge Layer

Toda tarefa GeneXus ou XPZ deve comecar por uma consulta de preflight quando houver duvida operacional, autoria de XPZ, KB Intelligence, MSBuild/headless, daemon ou documentacao derivada.

## Comando

```bash
python utilities/genexus_knowledge.py preflight --task "descreva a tarefa" --json
```

## Como interpretar

- `intent_profile` indica o tipo de tarefa detectado.
- `recommended_skills` lista as skills locais que devem guiar a execucao.
- `required_cards` lista os cards que o agente deve ler antes de agir.
- `guardrails` registra limites que nao podem ser ignorados.
- `risks` separa riscos remanescentes de validacao externa.
- cards de SourceSanity, colisao de pacote, revisao por blocos ou drift de metadados funcionam como gates antes de empacotar, consultar indice amplo ou ampliar escopo de edicao.

## Limite

O preflight organiza o trabalho do agente. Ele nao prova que um XPZ importa, que uma KB especifica compila ou que um fluxo headless funciona em producao.
