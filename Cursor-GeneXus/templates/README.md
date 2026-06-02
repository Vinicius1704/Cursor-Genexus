# Templates de Objetos GeneXus

Templates XML para tipos comuns de objeto GeneXus e templates PowerShell sanitizados para a trilha XPZ. Eles servem como ponto de partida para autoria programatica com `compose_xpz.py`, `edit_xpz.py` e o fluxo XPZ do workspace.

## Uso

1. Copie o template do tipo de objeto desejado.
2. Substitua todos os `{{PLACEHOLDER}}` por dados reais do alvo.
3. Extraia GUIDs, tipos de Part e evidencia estrutural a partir de um XPZ valido da mesma KB:
   ```bash
   python utilities/inspect_xpz.py referencia.xpz --json
   ```
4. Monte o XPZ final com um dos fluxos abaixo:
   ```bash
   python utilities/compose_xpz.py from-reference referencia.xpz --out base.xpz
   python utilities/compose_xpz.py add-object base.xpz meu_objeto.xml --out saida.xpz
   ```

   ou

   ```bash
   python utilities/compose_xpz.py from-objects referencia.xpz meu_objeto.xml --out saida.xpz
   ```

## Header delta-only preservado

`compose_xpz.py` usa o XPZ de referencia para montar um pacote de importacao minimo. O pacote gerado preserva apenas:

- `KMW`
- `Source/@kb`
- `Dependencies` vazio, preenchido depois somente com dependencias declaradas pelos XMLs dos objetos candidatos
- `Objects` contendo somente os objetos adicionados
- `ObjectsIdentityMapping` dos objetos adicionados

Ele nao copia `KnowledgeBase`, filhos `Version`/`Environment` de `Source`, catalogo global `Attributes`, usuario, UNCPath nem Dependencies antigas da referencia. Esses blocos podem ser lidos para diagnostico, mas nao entram no delta de importacao.

## Templates disponiveis

| Template | Tipo GeneXus |
|----------|--------------|
| `procedure-template.xml` | Procedure com Parts de `Rules` e `Source` |
| `webpanel-template.xml` | Web Panel com Parts de `Events` e `Layout` |
| `masterpage-template.xml` | Web Master Panel / MasterPage |
| `transaction-template.xml` | Transaction com `Structure`, `Rules` e `Events` |
| `sdt-template.xml` | Structured Data Type |
| `data-provider-template.xml` | Data Provider |

## Templates PowerShell XPZ

Os arquivos em `powershell/xpz-platform/` sao exemplos sanitizados. Eles nao sao comandos oficiais do workspace e nao promovem scripts remotos a automacao pronta; a superficie operacional local para MSBuild/GeneXus e `utilities/xpz_external_automation.py`, com dry-run padrao e execucao real apenas por gate aprovado.

PowerShell operacional para esta superficie e `pwsh` 7.4 ou superior. Windows PowerShell 5.1 nao deve ser usado para validar ou executar esses exemplos.

Papel esperado:

- mostrar quais parametros um wrapper seguro deveria exigir
- favorecer `-Preview` antes de qualquer import/export real
- manter logs e caminhos explicitos fora do repositorio
- delegar indice local para `utilities/genexus_kb_intelligence.py`
- delegar plano, dry-run ou execucao gated MSBuild/headless para `utilities/xpz_external_automation.py`
- lembrar que PowerShell/MSBuild nao substitui importacao, especificacao, build ou validacao real no GeneXus
- modelar build/specify/generate pos-import com `will_execute: false` por padrao e execucao real apenas com token, paths, logs JSON, backup e reorg gates
- manter runtime freshness, KB consistency, transaction coherence, import envelope e wrapper inventory como diagnosticos revisaveis
- modelar pre-push mecanico separado de veredicto semantico
- manter ObjectList, IncludeItems, ExcludeItems, IndexPath e ParallelKbRoot como contexto explicito de plano
- manter `ConfirmAutomaticImport` e `ConfirmPostImportBuild` como permissao separada; import nao autoriza build

Matriz de decisao de permissao:

- `Invoke-GeneXusXpzImport.example.ps1` deve mostrar `permission_cards` para `confirm-automatic-import` com default `deny` e indicar que o proximo passo possivel e `next_permission_card=confirm-post-import-build`;
- `Invoke-GeneXusKbBuildAll.example.ps1` e `Invoke-GeneXusKbSpecifyGenerate.example.ps1` devem mostrar `permission_cards` para `confirm-post-import-build`, `required_flag`, `never_infer_from_context`, `AfterImportLog` e `ExternalImportConfirmed`;
- nenhum template deve executar GeneXus/MSBuild por ter recebido contexto anterior, token generico, import aprovado ou XPZ recem-gerado;
- permissao ausente, ambigua ou negada deve aparecer como `blocked_reason`, nao como tentativa real.

| Template | Uso esperado |
|----------|--------------|
| `Test-XpzPowerShellRuntime.example.ps1` | Validar `pwsh` 7.4+ antes de checks XPZ |
| `Invoke-PrePushMechanicalChecks.example.ps1` | Planejar checks mecanicos pre-push sem emitir veredicto semantico |
| `Test-KbGate.example.ps1` | Conferir estrutura minima de pasta paralela |
| `Test-GeneXusMsBuildSetup.example.ps1` | Sondar caminhos MSBuild/headless informados explicitamente |
| `Invoke-GeneXusXpzExport.example.ps1` | Esbocar export XPZ via MSBuild em modo preview bloqueado |
| `Invoke-GeneXusXpzImport.example.ps1` | Esbocar import XPZ via MSBuild em modo preview bloqueado |
| `Register-XpzWatchTask.example.ps1` | Planejar automacao local antes de registrar tarefa |
| `Test-GeneXusSourceSanity.example.ps1` | Exemplo de gate leve para XML bem-formado e Source sanity |
| `Test-KbSourceSanity.example.ps1` | Wrapper local sanitizado para aplicar Source sanity em frente de pasta paralela |
| `Test-XpzKbMetadataWrapper.example.ps1` | Motor compartilhado sanitizado para validar wrapper local de metadata |
| `Get-KbMetadata.example.ps1` | Wrapper local sanitizado para expor metadata operacional da pasta paralela |
| `Test-KbMetadataWrapper.example.ps1` | Wrapper local sanitizado para chamar o motor de metadata wrapper |
| `Test-XpzPackageCollision.example.ps1` | Motor compartilhado sanitizado para bloquear colisao de rodada `nn` |
| `Test-KbPackageCollision.example.ps1` | Wrapper local sanitizado para gate de colisao de pacote |
| `Test-XpzSetupAudit.example.ps1` | Motor compartilhado sanitizado para consolidar auditoria de setup |
| `Test-KbSetupAudit.example.ps1` | Wrapper local sanitizado para auditoria agregada da pasta paralela |
| `Update-KbFromXpz.example.ps1` | Esbocar sync XPZ -> pasta paralela -> rebuild do indice local |
| `Invoke-GeneXusKbBuildAll.example.ps1` | Planejar BuildAll pos-import com log, watcher e gate explicito de reorg |
| `Invoke-GeneXusKbSpecifyGenerate.example.ps1` | Planejar SpecifyAll/GenerateOnly como handoff externo auditado |
| `Watch-GeneXusMsBuildLog.example.ps1` | Esbocar acompanhamento de log MSBuild sem iniciar GeneXus |
| `Test-GeneXusKbConsistency.example.ps1` | Planejar CheckKnowledgeBase diagnostico, bloqueando Fix sem aprovacao |
| `Test-GeneXusRuntimeFreshness.example.ps1` | Diagnosticar frescor de runtime por evidencias explicitas |
| `Test-GeneXusTransactionCoherence.example.ps1` | Conferir coerencia local de Transaction antes de pacote ou handoff |
| `Build-GeneXusImportFileEnvelope.example.ps1` | Planejar envelope `import_file.xml` com preview e confirmacao de escrita |
| `Test-GeneXusImportFileEnvelope.example.ps1` | Validar estrutura do envelope sem importar XPZ |
| `Test-XpzWrapperInventory.example.ps1` | Inventariar wrappers locais sem copiar, remover ou corrigir automaticamente |
| `New-XpzImportPackage.example.ps1` | Planejar pacote com ObjectList, IncludeItems, ExcludeItems, IndexPath e ParallelKbRoot |
| `Get-GeneXusImportPackageObjectInventory.example.ps1` | Resumir inventario de pacote sem versionar dados brutos |
| `Test-GeneXusFrontAcervoDrift.example.ps1` | Comparar frente e acervo em modo dry-run |
| `Edit-GeneXusXmlSurgical.example.ps1` | Planejar edicao XML cirurgica com escopo minimo |
| `Set-XpzSetupAuditTimestamp.example.ps1` | Modelar timestamp de setup audit sem escrever memoria versionada |

O contrato completo do indice citado por esses exemplos esta em [documentation/guides/kb-intelligence-local-playbook.md](../documentation/guides/kb-intelligence-local-playbook.md).

## GUIDs obrigatorios

Todo template precisa de GUIDs especificos da KB de destino:

- `Object type GUID`: identifica o tipo do objeto
- `Part type GUID`: identifica cada Part (`Source`, `Events`, `Rules`, etc.)
- `Object GUID`: identifica unicamente o objeto novo

Extraia esses GUIDs da secao `Dependencies` e dos objetos existentes em um XPZ valido da mesma KB.

## Guardrails

- nunca inventar GUIDs
- sempre usar um XPZ de referencia da mesma KB
- gerar pacote delta-only: somente objetos novos/alterados e dependencias minimas
- expor `permission_cards` com default `deny` para import automatico e build pos-import
- nunca incluir propriedades globais de KB, Version, Environment ou inventario completo de Attributes em pacote de importacao
- sempre declarar no XML as variaveis usadas no source
- validar o pacote final com `inspect_xpz.py` e, quando houver mutacao, com `genexus_platform.py validate`
- diferenciar XML bem-formado de Source provavelmente importavel antes de gerar `import_file.xml`
- abortar colisao de `NomeCurto_GUID_YYYYMMDD_nn` por gate deterministico em vez de sobrescrever rodada existente
- validar wrappers de metadata e setup audit antes de declarar uma pasta paralela como atualizada
- bloquear `Procedure` de relatorio quando `CDATA`, `Rules`, `Source`, `PrintBlock` ou `RPT_INTERNAL_NAME` ficarem incoerentes
- tratar templates PowerShell como exemplos revisaveis, nao como automacao pronta
- reconstruir KB Intelligence pelo motor Python local, nao por adaptacao opaca de script remoto
- exigir aprovacao explicita para reorg, Fix, importacao, build, watcher real ou qualquer operacao externa
- nao declarar sucesso funcional a partir de `exitCode 0`; ler logs, watcher e validacao externa
- nunca versionar logs, XMLs, SQLite ou metadata real gerados por esses exemplos
