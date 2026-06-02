# Estado Operacional Atual Do Projeto

## Objetivo

Este guia descreve, em uma unica leitura, o que esta utilizavel no workspace `Cursor-GeneXus`, quais comandos formam a superficie publica local, quais gates protegem operacoes externas e como validar que o projeto continua coerente.

Use este documento quando precisar responder uma destas perguntas:

- o projeto esta pronto para uso local?
- qual CLI devo usar para uma tarefa GeneXus/XPZ?
- quais validacoes preciso rodar antes de confiar em uma mudanca?
- quando e permitido executar GeneXus/MSBuild real?
- onde ficam logs, indices, reports e derivados de KB externa?

## Resumo Do Estado Atual

O workspace esta organizado como uma plataforma local de contratos, documentacao, skills, utilitarios Python e templates sanitizados para trabalhar com GeneXus, XPZ, KB Intelligence, K2B Tools, WorkWithPlus e GAM sem transformar uma KB externa em memoria fixa.

## Repositorio E Publicacao

Estado Git atual:

- repositorio GitHub: `https://github.com/Vinicius1704/Cursor-Genexus`
- branch default: `main`
- branch operacional unica: `main`
- remoto esperado: `origin`
- raiz Git externa: contem o README de entrada, `LICENSE` e a pasta `Cursor-GeneXus/`
- raiz interna operacional: `Cursor-GeneXus/`

`main` deve permanecer a branch default. Mudancas de documentacao, skills, templates, manifestos e utilitarios devem ser validadas localmente antes de push para `origin/main`. Branches antigas nao sao superficie oficial do projeto depois que o conteudo estiver absorvido em `main`.

O contrato detalhado fica em [repositorio-e-publicacao.md](./repositorio-e-publicacao.md).

Superficies consideradas operacionais:

- `utilities/workspace_contracts.py`: valida contratos editoriais, skills, portal, referencias, auditoria XPZ e manifesto dos scripts.
- `utilities/genexus_knowledge.py`: valida e consulta a Knowledge Layer, incluindo preflight para tarefas GeneXus/XPZ.
- `utilities/genexus_kb_intelligence.py`: gera e consulta um SQLite derivado de XML/XPZ/export XML.
- `utilities/xpz_external_automation.py`: gera planos e dry-runs MSBuild/headless; executa GeneXus/MSBuild real somente com gates aprovados.
- `documentation/genexus-portal/`: portal humano por trilha e stack.
- `documentation/genexus-knowledge/`: cards curados usados por agentes e pelo preflight.
- `documentation/guides/`: contratos normativos de uso.
- `skills-in-preparation/`: 19 skills versionadas, com a trilha XPZ em maturidade estrutural `audited`.
- `templates/`: templates XML e PowerShell `.example.ps1` sanitizados.
- `tests/`: suite deterministica com fixtures sinteticos.

Superficies externas ou condicionais:

- GeneXus IDE, importacao, specify, generate, build, reorg, runtime e MSBuild real dependem de ambiente real, KB real, backup, token e revisao humana.
- `gx.exe` nao e assumido nem criado. O executavel instalado esperado e `GeneXus.exe`.
- O SQLite de KB Intelligence e derivado e regeneravel; XML/XPZ exportado continua sendo a fonte normativa.

## Regras Invariantes

1. Nenhum dado real de KB externa deve ser versionado.
2. Caminhos privados, GUIDs de terceiros, inventarios reais e logs reais ficam fora da documentacao permanente.
3. Saidas locais ficam em `artifacts/temporary`, `artifacts/reports` ou `artifacts/exports`, conforme o caso.
4. Dentro do repositorio, logs reais de MSBuild/GeneXus so podem ser escritos sob `artifacts/temporary`.
5. Ausencia no indice SQLite nao prova inexistencia; prova apenas ausencia de evidencia no escopo indexado.
6. `maturidade: audited` significa auditoria estrutural local, nao sucesso funcional no GeneXus.
7. Execucao real de GeneXus/MSBuild nunca e default.
8. Templates `.example.ps1` sao exemplos revisaveis, nao comandos oficiais prontos.
9. Casos de teste e validacao versionados precisam ser sinteticos.
10. Mudancas em docs, skills, manifestos ou contratos precisam passar por `workspace_contracts.py`.

## Mapa De Pastas

| Pasta | Papel | Pode guardar dados reais? |
|---|---|---|
| `utilities/` | CLIs Python operacionais e validadores | Nao |
| `tests/` | testes unitarios e contratuais com fixtures sinteticos | Nao |
| `documentation/` | documentacao humana, portal, guias, cards e referencias | Nao |
| `skills-in-preparation/` | skills locais versionadas | Nao |
| `templates/` | templates XML e PowerShell sanitizados | Nao |
| `artifacts/temporary/` | scratchpad local e logs descartaveis | Sim, mas nunca versionar |
| `artifacts/reports/` | reports gerados localmente | Somente local, nunca memoria fixa de KB externa |
| `artifacts/exports/` | bundles locais de mutacao/validacao | Somente local, nunca memoria fixa de KB externa |
| `.cursor/rules/` | regras para AI/Cursor | Nao |

## Entradas Principais

Para humanos:

- [README raiz](../../README.md)
- [Documentacao do workspace](../README.md)
- [Guias](./README.md)
- [Repositorio e publicacao](./repositorio-e-publicacao.md)
- [Trilha XPZ](../genexus-portal/v10-xpz-platform-track/README.md)
- [KB Intelligence Local Playbook](./kb-intelligence-local-playbook.md)
- [XPZ End-to-End Operational Playbook](./xpz-end-to-end-operational-playbook.md)
- [Contratos do workspace](./plataforma-de-contratos-do-workspace.md)

Para agentes:

- [AGENTS.md](../../AGENTS.md)
- [GeneXus Knowledge Layer](../genexus-knowledge/README.md)
- `python utilities/genexus_knowledge.py preflight --task "..." --json`
- `python utilities/workspace_contracts.py`

## Knowledge Layer

A Knowledge Layer e o catalogo local de cards GeneXus/XPZ. Ela serve para preflight, busca e validacao de cobertura curada.

Estado esperado:

- 145 cards totais.
- 105 Markdown remotos cobertos.
- Snapshot remoto XPZ: `b00e213f09710cdd2ad5799adc95b3b4a0fb82b6`.
- `previous_commit`: `5b6c094ac2eb8b8ac5ea01c6d12e03c985ebe85b`.
- Cards novos ou reforcados para permissao explicita de import/build, pacote XPZ delta-only, export task labels, pre-push, catalogo efetivo, queryability, gravabilidade transacional, exit codes MSBuild, package inventory, WorkWithWeb CDATA, UCW `gxControlType`, KB Intelligence, MSBuild/headless, BuildAll, runtime freshness, KB consistency, transaction coherence, wrapper inventory e setup global de skills.

Comandos principais:

```bash
python utilities/genexus_knowledge.py validate --json
python utilities/genexus_knowledge.py search --query "BuildAll reorg MSBuild" --json
python utilities/genexus_knowledge.py preflight --task "importar XPZ e rodar BuildAll" --json
```

Como interpretar o preflight:

- `required_cards`: leitura obrigatoria antes de agir.
- `recommended_skills`: skills locais que guiam a tarefa.
- `guardrails`: restricoes duras.
- `risks`: limites e perigos conhecidos.
- `validation_commands`: comandos sugeridos para a frente.

O preflight nao prova sucesso operacional. Ele orienta o caminho seguro.

## KB Intelligence

`utilities/genexus_kb_intelligence.py` cria um SQLite derivado para triagem tecnica e funcional inicial.

Entradas aceitas:

- pasta materializada por tipo, normalmente `ObjetosDaKbEmXml`;
- `.xpz`;
- `.xml` exportado pelo GeneXus;
- `--input-kind auto` para inferencia simples.

Contrato SQLite preservado:

- `metadata`
- `objects`
- `evidence`
- `relations`
- `schema_version = 2`

Metadados importantes:

- `schema_version`: deve bater com a versao esperada pelo motor.
- `extractor_signature`: assinatura do extrator schema 2.
- `inventory_validation_status`: status de inventario associado ao indice.
- `object_type_catalog_override_path`: override efetivo, quando usado.
- `last_index_build_run_at`: gerado no build do indice.
- `input_kind`: origem usada no build.
- `source_root`, `source_xpz` ou `source_xml`: caminho de origem.
- `last_xpz_materialization_run_at`: so entra quando fornecido explicitamente por metadata.

Queries suportadas:

| Query | Uso |
|---|---|
| `index-metadata` | conferir schema, origem, escopo e frescor do indice |
| `search-objects` | buscar objetos por nome ou padrao |
| `list-by-type` | listar objetos de um tipo |
| `attribute-info` | resumir atributo, dominio e Transactions gravaveis |
| `transaction-writable-attributes` | listar atributos gravaveis por Transaction |
| `object-info` | ver arquivo, GUID, hash e contagens de relacoes |
| `who-uses` | ver quem aponta para um objeto |
| `what-uses` | ver o que um objeto aponta |
| `show-evidence` | abrir snippet, linha, regra extratora e papel da evidencia |
| `impact-basic` | triagem de impacto tecnico direto |
| `functional-trace-basic` | trilha tecnica e plano de leitura funcional |

Tipos com `queryableByKbIntelligence=false` bloqueiam `who-uses`, `what-uses`, `impact-basic` e `functional-trace-basic` com `reason=QUERY_NOT_SEMANTIC_FOR_TYPE` e exit `11`.

Extracoes atuais:

- chamadas diretas de `Procedure`;
- chamadas `.Call()`;
- links `.Link()` para `WebPanel`;
- chamadas diretas de `DataProvider`;
- leitura `For each` para `Table`;
- pistas de Business Component por `.Load()`;
- `Transaction -> Table`;
- `Transaction -> Attribute`;
- `Attribute -> Domain`;
- `SDT -> Transaction/SDT/Domain/Table/Attribute` por custom type;
- `WorkWithForWeb -> Transaction`;
- `WorkWithForWeb -> WebPanel`;
- `WorkWithForWeb -> Procedure/DataProvider/WebPanel` por actions/eventos observaveis.

Fluxo minimo:

```bash
python utilities/genexus_kb_intelligence.py build ^
  --input PATH ^
  --input-kind auto ^
  --output-path artifacts/temporary/kb-intelligence.sqlite

python utilities/genexus_kb_intelligence.py query ^
  --index-path artifacts/temporary/kb-intelligence.sqlite ^
  --query index-metadata ^
  --format text

python utilities/genexus_kb_intelligence.py query ^
  --index-path artifacts/temporary/kb-intelligence.sqlite ^
  --query list-by-type ^
  --object-type Transaction
```

Limites:

- O indice orienta leitura, mas nao fecha semantica funcional sozinho.
- O motor nao prova runtime, navegacao, build, importacao ou reorg.
- Se houver nomes que diferem apenas por caixa dentro do mesmo tipo, o build deve bloquear por ambiguidade.
- Schema ausente ou incompativel exige rebuild.

## XPZ Scripts Absorvidos

O manifesto [genexus-xpz-scripts-manifest.json](../references/genexus-xpz-scripts-manifest.json) cobre 132 scripts remotos de topo e 6 scripts de manutencao do snapshot XPZ.

Modos de absorcao:

| Modo | Significado |
|---|---|
| `python_engine` | comportamento incorporado a utilitarios Python locais |
| `local_xml_gate` | comportamento convertido em gate local seguro sobre XML/XPZ |
| `real_msbuild_gate` | comportamento disponivel via MSBuild/GeneXus real, mas somente com gates |
| `doc_generation` | comportamento absorvido como documentacao, inventario sanitizado ou gerador seguro |
| `synthetic_fixture_only` | entrada remota especifica de `kbexemplo` substituida por testes sinteticos |

Regra importante: absorver scripts nao significa vendorizar scripts oficiais nem tornar PowerShell remoto comando oficial. O workspace registra contrato, superficie local revisavel, testes e limites.

## MSBuild E GeneXus Com Gates

`utilities/xpz_external_automation.py` e a ponte local para planos e execucao gated.

Subcomandos:

- `msbuild-plan`: emite plano JSON e nunca executa.
- `msbuild-run`: faz dry-run por padrao; executa somente com token e gates.
- `daemon-plan`: planeja automacao recorrente e nunca registra tarefa por default.

Operacoes `msbuild-run`:

- `probe`
- `open`
- `kb-property`
- `import-preview`
- `import`
- `export`
- `specify-generate`
- `build-all`
- `consistency`
- `watch-log`

Dry-run:

```bash
python utilities/xpz_external_automation.py msbuild-run ^
  --operation probe ^
  --kb-path C:\ExternalKb ^
  --working-directory artifacts\temporary\probe ^
  --log-path artifacts\temporary\probe\probe.json
```

Execucao real:

```bash
python utilities/xpz_external_automation.py msbuild-run ^
  --operation build-all ^
  --kb-path C:\ExternalKb ^
  --working-directory C:\SafeWorkingDirectory ^
  --log-path C:\SafeLogs\build-all.json ^
  --execute ^
  --approval-token I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION ^
  --backup-confirmed
```

Gates obrigatorios:

- `--execute` ausente: nunca executa.
- `--approval-token I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION`: obrigatorio para execucao real.
- `--kb-path`: obrigatorio sempre.
- `--working-directory`: obrigatorio sempre e nao pode ficar sob `Program Files (x86)`.
- `--log-path`: obrigatorio sempre; se estiver dentro do repo, precisa ficar sob `artifacts/temporary`.
- `--xpz-path`: obrigatorio para `import`, `import-preview` e `export`.
- `--backup-confirmed`: obrigatorio para `import` e `build-all`; tambem obrigatorio para `consistency --fix`.
- `--allow-reorg --confirm-reorg`: obrigatorio quando `build-all` permitir reorg.

Resolucao de ferramentas:

1. parametro explicito `--msbuild-path` ou `--geneXus-dir`;
2. PATH da sessao, User PATH e Machine PATH;
3. fallbacks conhecidos:
   - `C:\Program Files (x86)\GeneXus\GeneXus18`
   - `C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\MSBuild\Current\Bin\MSBuild.exe`

Observacoes de ambiente:

- Em sessoes antigas de PowerShell, `Get-Command MSBuild.exe` e `Get-Command GeneXus.exe` podem nao refletir o User PATH recem-atualizado.
- A CLI ainda consegue resolver os caminhos por fallback quando os arquivos existem.
- `gx.exe` nao faz parte do contrato atual.

## Templates PowerShell

Os arquivos `templates/powershell/xpz-platform/*.example.ps1` sao exemplos sanitizados.

Eles servem para:

- mostrar parametros esperados por wrappers seguros;
- registrar preview/diagnostico;
- lembrar dos logs explicitos;
- reforcar gates de backup, reorg, consistency e runtime freshness;
- documentar o que um wrapper real precisaria provar.

Eles nao servem para:

- substituir `xpz_external_automation.py`;
- executar GeneXus por padrao;
- carregar dados reais de KB;
- virar memoria permanente de uma KB externa.

## Fluxo XPZ Ponta A Ponta

Fluxo recomendado para qualquer frente XPZ ampla:

1. Rodar `genexus_knowledge.py preflight`.
2. Ler cards obrigatorios e skills recomendadas.
3. Confirmar pasta paralela e origem explicita.
4. Materializar XML/XPZ apenas em superficie operacional segura.
5. Rebuildar KB Intelligence, se a frente precisar de triagem.
6. Consultar `index-metadata` antes de triagem ampla.
7. Usar `search-objects`, `list-by-type`, `who-uses`, `what-uses`, `impact-basic` ou `functional-trace-basic` conforme a pergunta.
8. Abrir XML oficial quando a resposta precisar de semantica funcional.
9. Aplicar gates de SourceSanity, package collision, report Procedure, transaction coherence, metadata wrapper e setup audit antes de empacotar.
10. Usar `msbuild-plan` ou `msbuild-run` em dry-run antes de qualquer import/export/build real.
11. Executar GeneXus/MSBuild real somente com token, backup e logs.
12. Registrar handoff com o que foi provado localmente e o que ainda depende de GeneXus real.

## Comandos De Validacao

Rode a partir da raiz interna `Cursor-GeneXus/`:

```bash
python utilities/workspace_contracts.py
python utilities/genexus_knowledge.py validate --json
python -m unittest discover -s tests
git diff --check
git status -sb
```

Quando quiser validar suites afetadas individualmente:

```bash
python -m unittest discover -s tests -p test_genexus_knowledge.py
python -m unittest discover -s tests -p test_dual_authoring_tools.py
python -m unittest discover -s tests -p test_genexus_kb_intelligence.py
python -m unittest discover -s tests -p test_xpz_external_automation.py
python -m unittest discover -s tests -p test_xpz_scripts_absorption.py
python -m unittest discover -s tests -p test_compose_and_validate_xpz.py
```

Estado esperado em uma base saudavel:

- `workspace_contracts.py`: `Errors: 0`.
- `genexus_knowledge.py validate`: `error_count: 0`.
- Knowledge Layer: `remote_markdown_count = 105`.
- XPZ scripts: `top_level_script_count = 132`, `maintenance_script_count = 6`, `script_count = 138`.
- Unittest: suite completa sem falhas.
- Git: sem diff acidental ou arquivo temporario rastreado.

## Handoff E Declaracao De Resultado

Ao fechar uma frente, declare separadamente:

- validacoes locais executadas;
- arquivos alterados;
- comandos de teste e resultado;
- se houve dry-run MSBuild/GeneXus;
- se houve execucao real GeneXus/MSBuild;
- onde estao logs locais;
- o que ainda depende de validacao humana externa;
- se houve ou nao material real de KB externa e onde ele ficou.

Nunca escreva que uma importacao, especificacao, build, reorg ou runtime funcionou apenas porque:

- XML e bem-formado;
- XPZ foi criado;
- SQLite foi gerado;
- preflight recomendou cards;
- dry-run resolveu caminho de MSBuild;
- `exitCode` foi zero sem leitura de log final;
- watcher nao mostrou erro imediato.

## Checklist Rapido

Antes de agir:

- [ ] ha caminho explicito para entrada externa?
- [ ] rodei preflight quando a tarefa e GeneXus/XPZ?
- [ ] sei quais cards e skills se aplicam?
- [ ] a saida vai para `artifacts/temporary` se for efemera?
- [ ] estou evitando dados reais em docs/tests?

Antes de triagem KB Intelligence:

- [ ] o indice foi reconstruido?
- [ ] `index-metadata` foi consultado?
- [ ] o frescor foi comparado com metadata explicita?
- [ ] vou tratar ausencia no indice como limite, nao como prova?

Antes de GeneXus/MSBuild real:

- [ ] rodei dry-run?
- [ ] tenho backup?
- [ ] tenho token explicito?
- [ ] tenho log JSON?
- [ ] working directory e seguro?
- [ ] reorg/Fix/import/build tem flags e aprovacao necessarias?

Antes de versionar:

- [ ] rodei `workspace_contracts.py`?
- [ ] rodei `genexus_knowledge.py validate --json` se mexi em cards/manifestos?
- [ ] rodei testes afetados ou suite completa?
- [ ] `git diff --check` esta limpo?
- [ ] `git status -sb` nao mostra artefatos efemeros?
