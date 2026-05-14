---
id: v10-xpz-msbuild-headless-and-daemon
titulo: MSBuild Headless E Daemon XPZ
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
fontes_principais:
  - README.md
  - 04-remote-markdown-coverage.md
confianca_maxima: sinal fraco
relacionados:
  - ../../../skills-in-preparation/genexus-xpz-msbuild-import-export/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-msbuild-build/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-daemon/SKILL.md
  - ../../../templates/README.md
  - ../../guides/kb-intelligence-local-playbook.md
tags:
  - portal
  - generic
  - xpz
  - msbuild
  - daemon
---

# MSBuild Headless E Daemon XPZ

Este capitulo consolida a base operacional remota sobre MSBuild/headless e a ideia de daemon XPZ. No workspace local, estes fluxos sao auditados como adaptadores externos controlados: o repositorio gera plano, dry-run, approval e handoff; execucao real de GeneXus/MSBuild so ocorre por CLI local com token explicito, paths explicitos, working directory seguro, logs JSON e gates aprovados. Registro de daemon continua apenas planejado.

## MSBuild/headless

Antes de import/export real, o agente deve executar apenas probe de ambiente: localizar ferramenta, versao, parametros esperados e caminho de log. A importacao real exige aprovacao explicita, backup externo e log completo.

Use `utilities/xpz_external_automation.py msbuild-plan` para gerar o plano JSON. O plano deve declarar `will_execute: false`, `approval`, caminhos explicitos e log esperado. Use `utilities/xpz_external_automation.py msbuild-run` sem `--execute` para dry-run local com log JSON. A execucao real exige `--execute --approval-token I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION`, `--kb-path`, `--working-directory`, `--log-path`, `--xpz-path` quando aplicavel, ferramenta resolvida por parametro/PATH/fallback e bloqueios de backup/reorg conforme a operacao. Os templates locais cobrem o desenho de probe, export e import sem promover acao real por padrao.

## Build pos-import

Build/specify/generate pos-import pertence a `genexus-xpz-msbuild-build`. O workspace registra plano e dry-run por `msbuild-run --operation specify-generate|build-all|consistency|watch-log`; `Invoke-GeneXusKbBuildAll.example.ps1`, `Invoke-GeneXusKbSpecifyGenerate.example.ps1` e `Watch-GeneXusMsBuildLog.example.ps1` continuam exemplos revisaveis com preview, parametros e `will_execute: false`.

O gate de reorg e explicito. Se qualquer etapa indicar reorg, Fix ou correcao de consistencia, a execucao real fica bloqueada ate haver aprovacao humana, `--backup-confirmed` e, quando houver reorg, `--allow-reorg --confirm-reorg`. `Test-GeneXusKbConsistency.example.ps1` e `Test-GeneXusRuntimeFreshness.example.ps1` sao diagnosticos: eles nao provam build funcional, navegacao nem runtime.

## Daemon

Daemon ou Task Scheduler so deve observar pasta operacional declarada, preferencialmente pasta paralela. Use `utilities/xpz_external_automation.py daemon-plan` para gerar o plano JSON com `will_register_task: false`, `approval`, intervalo, script e log. O fluxo manual precisa passar primeiro; automacao vem depois, com comandos de status, stop e rollback documentados.

## Templates locais

Os exemplos em `templates/powershell/xpz-platform/` sao guardrails de partida. Eles fazem preview ou falham antes de uma acao real, justamente para evitar que um template seja confundido com comando pronto. A superficie operacional local versionada e a CLI Python; PowerShell/MSBuild permanece exemplo revisavel ou handoff controlado.

Para sync, o caminho recomendado continua sendo: XPZ exportado pela IDE, materializacao em pasta paralela, atualizacao de metadata explicita, rebuild do indice local e validacao de consultas. O motor Python `genexus_kb_intelligence.py` cobre somente o indice derivado; ele nao abre a IDE, nao importa XPZ e nao prova runtime.

O contrato do indice fica em [kb-intelligence-local-playbook](../../guides/kb-intelligence-local-playbook.md). Um export headless bem-sucedido nao libera triagem ampla sozinho; ainda e necessario gate de pasta paralela, metadata explicita, build do SQLite e consulta de `index-metadata`.

## Uso local

- use `genexus-xpz-msbuild-import-export` para probe e plano controlado
- use `genexus-xpz-msbuild-build` para specify/generate/build pos-import, runtime freshness e KB consistency
- use `genexus-xpz-daemon` para rotina supervisionada
- use `xpz_external_automation.py` para gerar plano auditavel antes de qualquer handoff externo
- use `genexus-xpz-sync` antes de automatizar sync recorrente
- use `genexus_kb_intelligence.py` para indice local, nao PowerShell/MSBuild
