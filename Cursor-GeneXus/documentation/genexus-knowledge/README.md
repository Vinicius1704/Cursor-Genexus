# GeneXus Knowledge Layer

Esta camada transforma a curadoria dos Markdown do `GeneXus-XPZ-Skills` em conhecimento local, rastreavel e acionavel por agentes. Ela fica separada do corpus oficial para nao misturar documentacao oficial com pratica curada de XPZ.

Snapshot curatorial atual: `5b6c094ac2eb8b8ac5ea01c6d12e03c985ebe85b`, com `previous_commit = 1701a40b91a372613d7035a46dd095a9735f8a94`. A cobertura local acompanha 88 Markdown remotos e adiciona cards para WorkWithWeb CDATA, UCW `gxControlType`, metodologia KB Intelligence, build/specify/generate pos-import, runtime freshness, KB consistency, transaction coherence, wrapper inventory e setup global de skills.

## Objetivo

- orientar agentes antes de tarefas GeneXus/XPZ
- reduzir leitura manual de arquivos longos
- preservar rastreabilidade dos 88 Markdown remotos
- expor guardrails, skills e riscos em formato consultavel
- manter o workspace livre de inventario real de KB ou XPZ de terceiros

## Como usar

```bash
python utilities/genexus_knowledge.py validate
python utilities/genexus_knowledge.py build --json
python utilities/genexus_knowledge.py search --query "criar XPZ de transaction" --json
python utilities/genexus_knowledge.py preflight --task "sincronizar XPZ exportado e consultar indice" --json
```

## Estrutura

- `cards/concepts/`: cards conceituais pequenos para decisao de agente
- `cards/remote-markdown/`: fichas curtas para cada Markdown remoto coberto
- `../references/genexus-knowledge-manifest.json`: manifesto legivel por maquina
- `../../artifacts/reports/genexus-knowledge-corpus.json`: corpus gerado localmente por `build`

## Tipos de card

`concept` representa uma regra, padrao ou decisao operacional que o agente deve conseguir aplicar. Exemplos: header XPZ, Part Types, campos estaveis, build conservador, gate, KB Intelligence, MSBuild e daemon.

Os cards incrementais de maior risco sao:

- `xpz-source-sanity-gate`: separa XML bem-formado de Source provavelmente importavel.
- `xpz-package-round-collision`: bloqueia sobrescrita de rodada `nn` ja existente.
- `xpz-functional-block-review`: obriga declarar bloco primario e limitar blocos adjacentes.
- `xpz-metadata-drift-gate`: bloqueia triagem ampla quando metadados e indice divergem.
- `xpz-wwp-import-order`: orienta importacao WorkWithPlus em fases controladas.
- `xpz-workwithweb-cdata-anchor`: ancora edicoes WorkWithForWeb por hierarquia CDATA real.
- `xpz-ucw-gxcontroltype-reference`: orienta leitura de UCW/FileUpload por `gxControlType`.
- `xpz-kb-intelligence-methodology`: separa evidencia direta, leitura XML, inferencia e hipotese.
- `xpz-msbuild-build`: planeja build/specify/generate pos-import como handoff externo.
- `xpz-runtime-freshness-gate`: diagnostica frescor de runtime sem inferir por timestamp solto.
- `xpz-kb-consistency-check`: trata CheckKnowledgeBase/Fix como gate externo controlado.

`remote_markdown` representa uma ficha curta de rastreabilidade para um arquivo `.md` remoto. Ela aponta para o card conceitual relacionado e evita copiar o documento bruto.

## Preflight obrigatorio

Antes de agir em tarefa GeneXus/XPZ, o agente deve rodar:

```bash
python utilities/genexus_knowledge.py preflight --task "descreva a tarefa" --json
```

A resposta indica:

- `intent_profile`: tipo de tarefa detectado
- `recommended_skills`: skills que devem guiar a execucao
- `required_cards`: cards que precisam ser lidos
- `guardrails`: restricoes da tarefa
- `risks`: riscos de validacao externa
- `validation_commands`: comandos esperados de validacao local

## KB Intelligence local

O card `xpz-kb-intelligence-index` aponta para o motor real `utilities/genexus_kb_intelligence.py`. Ele cobre build, query e validacao de um SQLite derivado de pasta XML paralela, `.xpz` ou `.xml` exportado.

O card `xpz-kb-intelligence-methodology` reforca a regra de leitura: o indice orienta a ordem da investigacao, mas o XML oficial fecha a semantica. Ausencia no indice nao prova inexistencia.

A fonte detalhada para esse fluxo e [../guides/kb-intelligence-local-playbook.md](../guides/kb-intelligence-local-playbook.md). Use o guia quando a tarefa envolver:

- `index-metadata`
- `search-objects`
- `object-info`
- `who-uses`
- `what-uses`
- `show-evidence`
- `impact-basic`
- `functional-trace-basic`
- frescor por `last_index_build_run_at` ou `last_xpz_materialization_run_at`

Os cards continuam pequenos de proposito. Eles lembram o agente do gate, dos riscos e do handoff; o playbook concentra os comandos completos e o contrato de schema.

## Limites

O preflight orienta o agente, mas nao substitui validacao real de XPZ, importacao, especificacao, reorg, build ou runtime no GeneXus. Qualquer resultado derivado de KB ou XPZ externo continua efemero e deve ficar em `artifacts/temporary`, salvo quando virar regra generica sanitizada.
