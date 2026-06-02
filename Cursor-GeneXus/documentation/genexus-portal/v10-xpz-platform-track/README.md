---
id: v10-xpz-platform-track
titulo: V10 XPZ Platform Track
tipo: volume
stack_profile: generic
frameworks:
  - genexus
fontes_principais:
  - ../README.md
  - ../../analyses/2026-04-29-gxbrasil-xpz-platform-curation.md
  - ../../analyses/2026-04-29-gxbrasil-xpz-skills-incremental-update.md
confianca_maxima: confirmado
relacionados:
  - 01-structural-reading.md
  - 02-conservative-build-and-sync.md
  - 03-parallel-folder-index-and-automation.md
  - 04-remote-markdown-coverage.md
  - 05-empirical-xml-corpus.md
  - 06-object-families-risk-and-agent.md
  - 07-kb-intelligence-track.md
  - 08-msbuild-headless-and-daemon.md
  - 09-history-and-traceability.md
  - 10-agent-knowledge-preflight.md
  - 11-source-sanity-package-and-drift-gates.md
  - 12-export-task-labels-and-package-inventory.md
  - 13-pre-push-review.md
  - ../../guides/estado-operacional-atual-do-projeto.md
  - ../../guides/kb-intelligence-local-playbook.md
  - ../../guides/xpz-end-to-end-operational-playbook.md
  - ../../../skills-in-preparation/genexus-xpz-workflow/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-reader/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-builder/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-sync/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-doc-builder/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-kb-parallel-setup/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-index-triage/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-msbuild-import-export/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-msbuild-build/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-daemon/SKILL.md
tags:
  - portal
  - generic
  - volume
  - xpz
  - platform
---

# V10 XPZ Platform Track

Este volume organiza a plataforma XPZ local como uma trilha completa do `Cursor-GeneXus`. A proposta e transformar a curadoria do projeto remoto em um conjunto de skills, contratos, documentos e templates operacionais reutilizaveis, sem versionar copia bruta de KB ou XPZ externo.

Para tarefas de agente, a entrada operacional e a [GeneXus Knowledge Layer](../../genexus-knowledge/README.md). Ela transforma esta trilha em cards consultaveis e em preflight obrigatorio antes de acoes GeneXus/XPZ.

Para saber o que esta utilizavel hoje, quais comandos existem, quais gates bloqueiam execucao real e quais validacoes sustentam o workspace, use o [Estado Operacional Atual do Projeto](../../guides/estado-operacional-atual-do-projeto.md) como mapa pratico antes de abrir uma frente ampla.

Para o indice SQLite derivado, a fonte normativa e o [KB Intelligence Local Playbook](../../guides/kb-intelligence-local-playbook.md). Este volume explica o contexto da trilha; o guia define comandos, schema, frescor, validacao e bloqueios.

Para uma frente XPZ completa, a fonte operacional e o [XPZ End-to-End Operational Playbook](../../guides/xpz-end-to-end-operational-playbook.md). Ele ordena preflight, pasta paralela, sync, indice, triagem, geracao, empacotamento e handoff para validacao externa real no GeneXus.

## Escopo

- leitura estrutural de XPZ e XML exportado pelo GeneXus
- autoria e clonagem conservadora com header e GUIDs reais de referencia
- sincronizacao entre XPZ exportado, XML operacional e documentacao derivada
- pasta paralela, gate, indice derivado e triagem por `KbIntelligence`
- motor local Python para build/query/validate de KB Intelligence derivado
- plano, dry-run e execucao gated de MSBuild/headless com token, paths explicitos, working directory seguro e logs JSON
- build/specify/generate pos-import como fluxo gated, com permissao separada, evidencia de import concluido, backup, gate de reorg, watcher, runtime freshness e KB consistency
- automacao recorrente apenas depois de gate e aprovacao explicita
- Source sanity, permissao explicita de import/build, pacote delta-only, colisao deterministica de pacote, `Procedure` de relatorio, metadata wrapper, setup audit, wrapper inventory, WorkWithWeb CDATA, UCW `gxControlType`, transaction coherence e drift de metadados antes de empacotar, auditar setup ou consultar indice amplo

## Skills da trilha

- [genexus-xpz-workflow](../../../skills-in-preparation/genexus-xpz-workflow/SKILL.md) roteia a familia XPZ.
- [genexus-xpz-reader](../../../skills-in-preparation/genexus-xpz-reader/SKILL.md) le XPZ/XML sem prometer importacao.
- [genexus-xpz-builder](../../../skills-in-preparation/genexus-xpz-builder/SKILL.md) cria ou clona pacote de forma conservadora.
- [genexus-xpz-sync](../../../skills-in-preparation/genexus-xpz-sync/SKILL.md) sincroniza XPZ exportado com copia operacional.
- [genexus-xpz-doc-builder](../../../skills-in-preparation/genexus-xpz-doc-builder/SKILL.md) gera documentacao derivada e sanitizada.
- [genexus-xpz-kb-parallel-setup](../../../skills-in-preparation/genexus-xpz-kb-parallel-setup/SKILL.md) prepara pasta paralela e gate.
- [genexus-xpz-index-triage](../../../skills-in-preparation/genexus-xpz-index-triage/SKILL.md) consulta indice derivado depois do gate.
- [genexus-xpz-msbuild-import-export](../../../skills-in-preparation/genexus-xpz-msbuild-import-export/SKILL.md) cobre plano, dry-run e execucao gated de import/export controlado.
- [genexus-xpz-msbuild-build](../../../skills-in-preparation/genexus-xpz-msbuild-build/SKILL.md) cobre plano, dry-run e execucao gated de specify/generate/build pos-import com permissao separada, watcher, runtime freshness e KB consistency.
- [genexus-xpz-daemon](../../../skills-in-preparation/genexus-xpz-daemon/SKILL.md) descreve plano auditado de observacao recorrente e agendamento externo.

## Capitulos

- [Leitura estrutural](01-structural-reading.md)
- [Build conservador e sync](02-conservative-build-and-sync.md)
- [Pasta paralela, indice e automacao](03-parallel-folder-index-and-automation.md)
- [Cobertura Markdown remota](04-remote-markdown-coverage.md)
- [Corpus empirico XPZ XML](05-empirical-xml-corpus.md)
- [Familias, risco e agente](06-object-families-risk-and-agent.md)
- [Trilha KB Intelligence](07-kb-intelligence-track.md)
- [MSBuild/headless e daemon](08-msbuild-headless-and-daemon.md)
- [Historico e rastreabilidade](09-history-and-traceability.md)
- [Preflight agentico da Knowledge Layer](10-agent-knowledge-preflight.md)
- [Source sanity, pacotes e drift](11-source-sanity-package-and-drift-gates.md)
- [Export task labels e inventario de pacote](12-export-task-labels-and-package-inventory.md)
- [Revisao pre-push](13-pre-push-review.md)
- [Estado Operacional Atual do Projeto](../../guides/estado-operacional-atual-do-projeto.md)
- [KB Intelligence Local Playbook](../../guides/kb-intelligence-local-playbook.md)
- [XPZ End-to-End Operational Playbook](../../guides/xpz-end-to-end-operational-playbook.md)

## Preflight obrigatorio

```bash
python utilities/genexus_knowledge.py preflight --task "descreva a tarefa" --json
```

Use a resposta para escolher skills, cards, guardrails, riscos e validacoes antes de executar qualquer acao operacional.

Quando a acao atravessar mais de uma fase XPZ, use tambem o playbook ponta a ponta para manter a ordem dos gates e deixar claro o que ainda depende de validacao externa no GeneXus.

Quando a resposta pedir KB Intelligence, consulte tambem:

```bash
python utilities/genexus_kb_intelligence.py query --index-path caminho --query index-metadata --format text
```

Essa consulta nao libera o trabalho sozinha. Ela apenas revela o estado do indice; a liberacao depende do gate de pasta paralela e do frescor explicito de metadata.

## Limites

Esta trilha nao transforma templates em comandos oficiais e nao substitui importacao, especificacao, reorg, build ou runtime reais no GeneXus. Quando um fluxo tocar KB real, XPZ real, build externo ou automacao persistente, o trabalho deve ter caminho explicito, backup externo, approval e evidencias de validacao. A existencia de um indice nao prova que a KB esta atualizada, nem que um objeto ausente inexiste.
