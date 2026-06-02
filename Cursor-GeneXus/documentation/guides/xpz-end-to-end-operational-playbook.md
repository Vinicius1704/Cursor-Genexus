# XPZ End-to-End Operational Playbook

## Objetivo

Definir o fluxo operacional completo para uma frente XPZ segura: preflight, pasta paralela, materializacao, indice, triagem, geracao local, gates de empacotamento e handoff para validacao externa real no GeneXus.

Este playbook promove o fluxo local auditavel sem transformar GeneXus IDE, MSBuild, importacao, especificacao, build ou runtime em garantias automaticas.

Para confirmar a superficie utilizavel hoje, os comandos publicos, os gates de execucao real e a linha de base de validacao, consulte tambem o [Estado Operacional Atual do Projeto](./estado-operacional-atual-do-projeto.md). Este playbook descreve a ordem operacional; o estado operacional mostra o que esta implementado, como validar e onde cada saida deve ficar.

## Escopo

Use este guia quando a tarefa envolver uma frente XPZ que pode passar por varias etapas:

- receber ou materializar XML/XPZ em pasta paralela;
- reconstruir ou consultar `KbIntelligence`;
- gerar XML candidato para importacao manual;
- empacotar `import_file.xml`;
- preparar handoff para validacao externa real no GeneXus.

Nao use este guia para tocar diretamente uma KB real, apagar pasta paralela com historico, rodar importacao real sem aprovacao explicita ou transformar template PowerShell em comando oficial sem revisao local.

## Fase 1: Preflight

Antes de qualquer acao GeneXus/XPZ, execute:

```bash
python utilities/genexus_knowledge.py preflight --task "descreva a tarefa" --json
```

Leia `required_cards`, `guardrails`, `agent_actions`, `risks` e `validation_commands`. Se o preflight indicar delta-only package, SourceSanity, colisao de pacote, `Procedure` de relatorio, metadata wrapper, setup audit, drift ou WorkWithPlus, trate esses cards como gates da frente.

No snapshot atual, tambem trate WorkWithWeb CDATA, UCW `gxControlType`, transaction coherence, runtime freshness, KB consistency, wrapper inventory, `xpz-skills-setup` e `xpz-msbuild-build` como cards de gate quando aparecerem no preflight.

## Fase 2: Pasta paralela e setup audit

Para uma pasta paralela existente, classifique a intencao operacional:

- `auditar_setup`: diagnosticar aderencia e pendencias sem corrigir tudo na mesma rodada;
- `corrigir_wrapper_local`: corrigir wrapper quebrado ou defasado e rerodar o gate afetado;
- `atualizar_bootstrap_local`: incorporar wrappers ou secoes documentais faltantes.

Quando disponivel, rode `Test-*KbSetupAudit.ps1`. Ele deve consolidar `sync/materializacao`, `indice/gate`, `metadata wrapper`, `empacotamento local` e `estado_operacional_sugerido`.

O setup audit nao substitui gates especificos. Use tambem:

- `Test-*KbGate.ps1` para estrutura/frescor;
- `Test-*KbMetadataWrapper.ps1` para contrato de metadata;
- `Test-*KbSourceSanity.ps1` quando houver XML local candidato;
- `Test-*KbPackageCollision.ps1` antes de qualquer escrita de pacote.
- `Test-*WrapperInventory.ps1` quando a frente depender de wrappers locais.

Se `Test-*KbMetadataWrapper.ps1` mostrar que `Get-*KbMetadata.ps1` retorna `(ausente)` para valores presentes em `kb-source-metadata.md`, corrija o wrapper local. Nao altere metadata real para mascarar defeito de wrapper.

## Fase 3: Sync e materializacao

Use `genexus-xpz-sync` quando o fluxo receber XPZ exportado, XML oficial ou uma pasta operacional que precisa ser atualizada.

Regras:

- preservar o artefato oficial;
- materializar somente a copia operacional definida;
- registrar origem, escopo e timestamp explicito quando houver;
- atualizar `last_xpz_materialization_run_at` apenas quando a materializacao real for conhecida;
- nao inferir frescor por data de arquivo.

Depois da materializacao, qualquer memoria local em `AGENTS.md` ou `README.md` da pasta paralela deve continuar coerente com `kb-source-metadata.md`.

## Fase 4: Indice KbIntelligence

Reconstrua o indice derivado com o motor local:

```bash
python utilities/genexus_kb_intelligence.py build --input ParallelRoot/ObjetosDaKbEmXml --input-kind source-root --output-path ParallelRoot/KbIntelligence/kb-intelligence.sqlite --source-metadata-path ParallelRoot/kb-source-metadata.md
```

Antes de triagem ampla, consulte:

```bash
python utilities/genexus_kb_intelligence.py query --index-path ParallelRoot/KbIntelligence/kb-intelligence.sqlite --query index-metadata --format text
```

O `index-metadata` deve sustentar `schema_version`, `input_kind`, `last_index_build_run_at` e, quando aplicavel, `last_xpz_materialization_run_at`. Ausencia no indice nao prova inexistencia; prova apenas ausencia de evidencia indexada.

## Fase 5: Triagem

Use `genexus-xpz-index-triage` para localizar objetos, chamadas, dependencias, impactos e evidencias sem abrir XML bruto fora de gate.

Consultas esperadas:

- `search-objects`;
- `list-by-type`;
- `object-info`;
- `who-uses`;
- `what-uses`;
- `show-evidence`;
- `impact-basic`;
- `functional-trace-basic`.

Se a triagem virar autoria ou empacotamento, volte ao preflight da frente e carregue os cards de SourceSanity, colisao, bloco funcional e risco da familia de objeto.

## Fase 6: Geracao e empacotamento

Para XML local candidato, aplique os gates antes de gerar `import_file.xml`:

- `xpz-delta-only-import-package`: pacote contem somente objetos novos/alterados e dependencias minimas;
- `Test-*KbSourceSanity.ps1`: separa XML bem-formado de Source provavelmente importavel;
- `Test-*KbPackageCollision.ps1`: bloqueia colisao de `NomeCurto_GUID_YYYYMMDD_nn`;
- `Test-*TransactionCoherence.ps1`: diagnostica coerencia local de Transaction quando `Structure`, `Rules`, `Events` ou Business Component forem tocados;
- revisao por bloco funcional: abre bloco adjacente apenas quando ha dependencia explicita;
- gate de `Procedure` de relatorio: preserva `CDATA` literal, separa `Rules` de `Source` e exige coerencia `printBlock`/`RPT_INTERNAL_NAME`.

Para relatorio `Procedure`, se o `Source` chama `print printBlockX`, o layout deve materializar o `PrintBlock` correspondente com `RPT_INTERNAL_NAME` coerente. Falha nesse par bloqueia o pacote.

Antes de gravar XPZ ou envelope, revise o inventario:

- `ObjectList` lista apenas objetos criados ou materialmente alterados;
- `IncludeItems` deve bater com o inventario esperado para import;
- `ExcludeItems` registra exclusoes deliberadas, como tema legado ou objeto fora da frente;
- `KnowledgeBase`, `Source/Version`, `Source/Environment`, catalogo global `Attributes`, usuario, UNCPath e Dependencies antigas da referencia nao entram no pacote;
- se o inventario estiver vazio, amplo ou divergente do diff, o pacote fica bloqueado.

Quando a frente exigir envelope de importacao, use `Build-*ImportFileEnvelope.ps1` e `Test-*ImportFileEnvelope.ps1` como exemplos de preview. O envelope escrito ainda e candidato; ele nao prova importacao nem compatibilidade de runtime.

## Fase 7: Build pos-import externo controlado

Depois de importacao real ou import-preview aprovado por gate, a etapa de especificacao, geracao e build continua sendo controlada por `genexus-xpz-msbuild-build`. A primeira acao e sempre dry-run local por `utilities/xpz_external_automation.py msbuild-run`; execucao real so ocorre com `--execute --approval-token I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION`, paths explicitos, working directory seguro, log JSON e gates aprovados.

- `msbuild-plan --operation export` exige `--object-list`; o projeto gerado usa `Objects`, `DependencyType=ReferencesTo`, `ReferenceType=Minimal` e `ExportKBInfo=false`;
- `msbuild-plan --operation import-preview|import` exige `--include-item` ou `--object-list`; o projeto gerado usa `ImportType=DifferentObject`, `ImportKBInformation=false`, `IncludeItems` e `ExcludeItems`;
- `msbuild-run --operation import --execute` exige `--confirm-automatic-import`; planos e dry-runs devem exibir `permission_cards` com default `deny`;
- `msbuild-run --operation build-all` com log explicito, watcher e `will_execute: false` por padrao;
- `msbuild-run --operation specify-generate` quando a frente separar `SpecifyAll`, `GenerateOnly` ou `SpecifyAndGenerate`;
- `build-all` e `specify-generate` reais exigem `--confirm-post-import-build` e evidencia de import concluido por `--after-import-log` ou `--external-import-confirmed`;
- `msbuild-run --operation watch-log` para acompanhar log externo ou registrar o dry-run do watcher;
- `Invoke-*KbBuildAll`, `Invoke-*KbSpecifyGenerate` e `Watch-*MsBuildLog` permanecem nomes de templates PowerShell sanitizados para revisao, nao comandos oficiais por default;
- `Test-*KbConsistency` como diagnostico, bloqueando `Fix` sem aprovacao especifica;
- `Test-*RuntimeFreshness` para comparar evidencias de runtime sem inferir frescor por data solta.

Reorg e gate explicito: se o build, specify ou consistency check indicar reorg, o fluxo para. Reorg real exige aprovacao humana, `--backup-confirmed`, `--allow-reorg --confirm-reorg` e declaracao no handoff. `exitCode 0`, log iniciado ou watcher sem erro nao provam sucesso funcional; a conclusao depende de logs completos e validacao real no GeneXus.

Permissao de import automatico nunca autoriza build. Apos import real concluido com `status=completed`, o payload deve retornar `next_permission_card` perguntando se o usuario deseja buildar; sem resposta afirmativa nova, o build fica bloqueado.

### Matriz de decisao de permissao

| Momento | O que o workspace pode fazer | O que fica bloqueado |
|---------|------------------------------|----------------------|
| `msbuild-plan` ou `msbuild-run` sem `--execute` | Gerar plano/dry-run com `permission_cards`, `default_response=deny`, `confirmed=false` e `never_infer_from_context=true` | Abrir GeneXus, importar XPZ, buildar ou inferir consentimento |
| Antes de import real | Perguntar explicitamente se o usuario autoriza import automatico daquela KB/XPZ | Usar contexto anterior, pedido amplo, XPZ recem-gerado ou token generico como permissao |
| Import real autorizado | Executar apenas se tambem houver `--approval-token I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION`, `--backup-confirmed`, paths/logs explicitos e `--confirm-automatic-import` | Build, specify ou generate na mesma permissao |
| Import real concluido | Registrar log com `operation=import`, `will_execute=true`, `status=completed` e devolver `next_permission_card` para build | Disparar BuildAll ou specify-generate automaticamente |
| Antes de build pos-import | Perguntar de novo se o usuario deseja buildar ou rodar specify/generate | Reaproveitar o sim do import |
| Build/specify/generate real autorizado | Executar apenas com `--confirm-post-import-build` e evidencia de import concluido por `--after-import-log` ou `--external-import-confirmed` | Rodar sem evidencia de import ou por interpretacao de historico |

## Fase 8: Documentacao derivada

Use `genexus-xpz-doc-builder` apenas para documentacao sanitizada. Ela pode registrar estrutura, riscos, evidencias e lacunas, mas nao deve versionar inventario real, paths privados, GUIDs de terceiros ou dados de negocio.

Quando um aprendizado so fizer sentido por causa de uma KB externa especifica, ele deve ficar em `artifacts/temporary`, nao em `documentation`.

## Fase 9: Handoff

O fechamento da frente deve declarar:

- o que foi validado localmente;
- quais gates passaram ou bloquearam;
- se `index-metadata` sustenta triagem ampla;
- se pacote foi gerado ou bloqueado;
- se build pos-import foi apenas planejado, bloqueado, executado em dry-run ou executado por gate com logs;
- se reorg, KB consistency ou runtime freshness continuam pendentes;
- quais validacoes externas ainda faltam.

Nunca apresente XML valido, pacote escrito, indice existente, wrapper presente ou documento gerado como prova de importacao, especificacao, build ou runtime. A etapa final continua sendo validacao externa real no GeneXus.

## Maturidade

Este playbook, junto com `utilities/workspace_contracts.py`, sustenta maturidade `audited` estrutural para:

- `genexus-xpz-workflow`;
- `genexus-xpz-reader`;
- `genexus-xpz-builder`;
- `genexus-xpz-kb-parallel-setup`;
- `genexus-xpz-sync`;
- `genexus-xpz-index-triage`;
- `genexus-xpz-doc-builder`;
- `genexus-xpz-msbuild-import-export`;
- `genexus-xpz-msbuild-build`;
- `genexus-xpz-daemon`.

Para MSBuild/headless, build pos-import e daemon, `audited` significa que o workspace consegue gerar plano seguro por `utilities/xpz_external_automation.py`, executar dry-run com `will_execute: false`, exigir `approval`, conferir templates sanitizados, registrar logs JSON em `artifacts/temporary` quando dentro do repo e exportar o status no catalogo. Execucao real de GeneXus/MSBuild existe apenas por `msbuild-run --execute` com token, paths explicitos, backup/reorg quando aplicavel e revisao humana; daemon continua sem registro real por default.

O auditor confere a existencia deste playbook, os gates essenciais, os templates PowerShell sanitizados, a maturidade declarada das skills e o consumo pelo catalogo exportado. A palavra `audited` aqui significa auditoria estrutural local do workspace, nao prova funcional de importacao, especificacao, build, runtime ou registro de tarefa.
