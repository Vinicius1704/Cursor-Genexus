# Cursor-GeneXus

Workspace para estudar, documentar e automatizar fluxos de GeneXus com foco em contratos, documentacao generica, validacao estrutural, inspecao somente leitura de KBs, manipulacao segura de XPZ, trilha local XPZ e uma camada de conhecimento para agentes.

## Repositorio Atual

- GitHub: `https://github.com/Vinicius1704/Cursor-Genexus`
- Branch default: `main`
- Branch operacional unica: `main`
- Raiz Git externa: contem o README de entrada, `LICENSE` e esta pasta `Cursor-GeneXus/`
- Raiz interna operacional: esta pasta, de onde rodam `utilities/`, `tests/`, `documentation/`, `skills-in-preparation/` e `templates/`

Use `main` como fonte canonica. Branches antigas ou experimentais nao fazem parte da superficie permanente do projeto, salvo pedido explicito. O contrato completo de publicacao fica em [documentation/guides/repositorio-e-publicacao.md](documentation/guides/repositorio-e-publicacao.md).

## Principios

- nenhuma KB ou XPZ de terceiros pode virar memoria fixa do repositorio
- entradas externas devem ser tratadas como efemeras
- documentacao versionada deve permanecer generica e reutilizavel
- validadores e testes devem bloquear regressao conceitual

## Estrutura

```
Cursor-GeneXus/
  utilities/              # ferramentas Python (inspect, search, compose, validate, platform, contracts, knowledge, kb intelligence)
  tests/                  # Testes unitarios e contratuais com fixtures sinteticos
  documentation/          # Portal generico GeneXus (10 volumes) + knowledge layer + guias + referencias
  skills-in-preparation/  # 19 skills com conhecimento de dominio real
  templates/              # Templates XML e PowerShell sanitizado para XPZ
  artifacts/              # Bundles de exportacao, reports gerados e saidas temporarias locais
  .cursor/rules/          # 4 Cursor Rules para guiar o AI
  .github/workflows/      # CI: validacao de contratos + testes
  AGENTS.md               # Guia para agentes AI
```

## Skills (skills-in-preparation/)

| Skill | Foco |
|-------|------|
| genexus-authoring-foundations | Sintaxe GeneXus, variaveis, controle, chamadas |
| genexus-kb-readonly | Inspecao de KB, metadados, indices |
| genexus-xpz-workflow | Roteador da plataforma XPZ local |
| genexus-xpz-reader | Leitura estrutural de XPZ/XML |
| genexus-xpz-builder | Criacao e clonagem conservadora de XPZ |
| genexus-xpz-sync | Sync entre XPZ exportado e XML operacional |
| genexus-xpz-doc-builder | Documentacao derivada e sanitizada |
| genexus-xpz-kb-parallel-setup | Pasta paralela, gate e KbIntelligence |
| genexus-xpz-index-triage | Triagem por indice derivado |
| genexus-xpz-msbuild-import-export | Plano, dry-run e execucao gated de import/export MSBuild/headless |
| genexus-xpz-msbuild-build | Plano, dry-run e execucao gated de specify/generate/build pos-import |
| genexus-xpz-daemon | Automacao local supervisionada |
| genexus-framework-triage | Deteccao K2B vs WWP vs GAM |
| genexus-validation-and-gxtest | Catalogo de erros, validacao pre-build |
| genexus-k2b-authoring | K2B Tools: Entity Services, menus, seguranca |
| genexus-wwp-authoring | WorkWithPlus: panels, prompts, dynamic forms |
| genexus-object-authoring | Todos os tipos de objeto GeneXus |
| genexus-gam-integration | GAM API, user attributes, OAuth |
| genexus-multi-tenant | Multi-tenancy: EVENT_BEFORE_CONNECT, WebSession |

## Utilitarios Principais

| Utilitario | Funcao |
|-----------|--------|
| `inspect_genexus_kb.py` | Inspecionar KB GeneXus em modo somente leitura |
| `search_nav_objects.py` | Buscar objetos em `nav_objs.xml` com filtros por stack |
| `inspect_xpz.py` | Inspecionar conteudo de XPZ |
| `edit_xpz.py` | Extrair/substituir source, alterar propriedades |
| `compose_xpz.py` | Compor XPZ preservando o header estrutural do XPZ de referencia |
| `validate_genexus_source.py` | Validar codigo GeneXus antes de empacotar |
| `genexus_platform.py` | Pipeline completo: snapshot, catalog, plan, apply, validate |
| `workspace_contracts.py` | Validar contratos de skills, portal, referencias, linguagem editorial e auditoria XPZ |
| `genexus_knowledge.py` | Preflight e busca local de cards GeneXus/XPZ para agentes |
| `genexus_kb_intelligence.py` | Gerar e consultar indice SQLite derivado de pasta XML, XPZ ou XML exportado |
| `xpz_external_automation.py` | Gerar planos MSBuild/headless e executar operacoes GeneXus reais somente com dry-run padrao, token, paths, logs JSON e gates aprovados |

## Cursor Rules (.cursor/rules/)

| Regra | Escopo |
|-------|--------|
| `genexus-code-generation.mdc` | Sintaxe GeneXus para geracao de codigo |
| `xpz-manipulation.mdc` | Criacao e edicao de XPZ |
| `workspace-policy.mdc` | Politica de nao-persistencia (sempre ativa) |
| `genexus-error-catalog.mdc` | Erros com causas e solucoes |

## Como navegar

- [AGENTS.md](AGENTS.md) -- ponto de entrada para agentes AI
- [Documentacao](documentation/README.md) -- portal generico GeneXus
- [Guias](documentation/guides/README.md) -- regras operacionais e playbooks do workspace
- [Estado operacional atual](documentation/guides/estado-operacional-atual-do-projeto.md) -- mapa detalhado do que esta utilizavel, comandos, gates e validacoes
- [Repositorio e publicacao](documentation/guides/repositorio-e-publicacao.md) -- contrato de `origin`, `main`, validacao local, commit, push e limpeza de branches
- [Referencias](documentation/references/README.md) -- fontes oficiais, manifestos e base de erros
- [Superpowers](documentation/superpowers/README.md) -- apoio interno de processo e organizacao
- [Auditoria estrutural](documentation/analyses/2026-04-30-workspace-structure-audit.md) -- estado atual de pastas, contratos e maturidade
- [Trilha XPZ](documentation/genexus-portal/v10-xpz-platform-track/README.md) -- plataforma local XPZ baseada em skills
- [GeneXus Knowledge Layer](documentation/genexus-knowledge/README.md) -- cards e preflight agentico para tarefas GeneXus/XPZ
- [XPZ End-to-End Operational Playbook](documentation/guides/xpz-end-to-end-operational-playbook.md) -- fluxo operacional completo de preflight a handoff GeneXus
- [KB Intelligence Local Playbook](documentation/guides/kb-intelligence-local-playbook.md) -- contrato completo do indice SQLite derivado
- [Templates](templates/README.md) -- templates XML de objetos e PowerShell XPZ sanitizado

## Preflight GeneXus para agentes

Antes de agir em tarefas GeneXus/XPZ, rode:

```bash
python utilities/genexus_knowledge.py preflight --task "descreva a tarefa" --json
```

O preflight retorna skills, cards, guardrails, riscos e validacoes esperadas. Ele orienta o agente, mas nao substitui importacao, especificacao ou build reais no GeneXus.

Na trilha XPZ atual, o preflight tambem cobre gates de SourceSanity, colisao deterministica de pacote `import_file`, revisao por blocos funcionais, `Procedure` de relatorio, wrappers de metadata/setup audit, drift de metadados, ordem de importacao WorkWithPlus controlada, WorkWithWeb CDATA, UCW `gxControlType`, transaction coherence, runtime freshness, KB consistency, build pos-import e setup global de skills.

Pacotes XPZ para importacao devem ser delta-only: somente objetos criados ou alterados e dependencias minimas desses objetos. O projeto bloqueia `KnowledgeBase`, `Version`, `Environment`, `Attributes` globais, objetos inalterados e exports amplos como conteudo de pacote. Para MSBuild, export exige `ObjectList`; import exige `IncludeItems` ou `ObjectList`; `ImportKBInformation=false` e `ReferenceType=Minimal` sao defaults locais.

Import automatico e build pos-import tambem sao permissoes separadas. `msbuild-run --operation import --execute` exige `--confirm-automatic-import`; `build-all` e `specify-generate` reais exigem `--confirm-post-import-build` mais evidencia de import concluido por `--after-import-log` ou `--external-import-confirmed`. Um sim para import nunca autoriza build.

Matriz de decisao de permissao:

- plano ou dry-run: emitir `permission_cards` com `default_response=deny`, `confirmed=false` e `will_execute=false`;
- import real: perguntar antes, exigir `--confirm-automatic-import`, token externo, backup e log JSON;
- import concluido: retornar `next_permission_card=confirm-post-import-build` e parar;
- build/specify/generate real: perguntar de novo, exigir `--confirm-post-import-build` e evidencia por `--after-import-log` ou `--external-import-confirmed`;
- contexto anterior, intencao inferida, XPZ gerado ou token generico nunca autorizam a etapa seguinte.

Quando a tarefa atravessar setup de pasta paralela, sync, indice, triagem, geracao, empacotamento e handoff, use [documentation/guides/xpz-end-to-end-operational-playbook.md](documentation/guides/xpz-end-to-end-operational-playbook.md) como contrato operacional ponta a ponta.

`workspace_contracts.py` executa tambem a auditoria estrutural XPZ: dez skills locais da trilha ficam `audited` quando o playbook, os templates sanitizados, os planos externos e o catalogo exportado permanecem coerentes. Esse selo nao substitui validacao externa real no GeneXus.

## Estado operacional atual

O mapa completo de uso fica em [documentation/guides/estado-operacional-atual-do-projeto.md](documentation/guides/estado-operacional-atual-do-projeto.md). Em resumo:

- o projeto esta utilizavel para preflight, documentacao, validacao de contratos, leitura/edicao/composicao XPZ, KB Intelligence derivado e dry-runs MSBuild/GeneXus;
- a Knowledge Layer deve manter `145` cards, `105` Markdown remotos e `error_count = 0`;
- o manifesto XPZ deve cobrir `132` scripts remotos de topo e `6` scripts de manutencao do snapshot `b00e213f09710cdd2ad5799adc95b3b4a0fb82b6`;
- PowerShell operacional para templates XPZ e `pwsh` 7.4 ou superior; Windows PowerShell 5.1 nao e runtime valido para essa superficie;
- `xpz_external_automation.py msbuild-plan` nunca executa;
- `xpz_external_automation.py msbuild-run` faz dry-run por padrao e so executa com `--execute --approval-token I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION` mais permissao granular da operacao;
- logs reais dentro do repo precisam ficar sob `artifacts/temporary`;
- GeneXus IDE, importacao, specify, generate, build, reorg e runtime continuam dependendo de ambiente real, backup e revisao humana.

Para validar rapidamente a saude do workspace:

```bash
python utilities/workspace_contracts.py
python utilities/genexus_knowledge.py validate --json
python -m unittest discover -s tests
git diff --check
git status -sb
```

## KB Intelligence local

O utilitario `utilities/genexus_kb_intelligence.py` materializa um indice SQLite derivado para triagem tecnica e funcional inicial. Ele aceita pasta XML paralela, `.xpz` ou `.xml` exportado, e expoe consultas compativeis com a trilha remota curada: `index-metadata`, `search-objects`, `list-by-type`, `attribute-info`, `transaction-writable-attributes`, `object-info`, `who-uses`, `what-uses`, `show-evidence`, `impact-basic` e `functional-trace-basic`.

Esse indice nunca substitui XML/XPZ como fonte normativa. Antes de consulta ampla em acervo real, valide gate de pasta paralela e frescor explicito de metadata. A documentacao detalhada fica em [documentation/guides/kb-intelligence-local-playbook.md](documentation/guides/kb-intelligence-local-playbook.md).

Fluxo minimo:

```bash
python utilities/genexus_kb_intelligence.py build --input caminho --input-kind auto --output-path artifacts/temporary/kb-intelligence.sqlite
python utilities/genexus_kb_intelligence.py query --index-path artifacts/temporary/kb-intelligence.sqlite --query index-metadata --format text
python utilities/genexus_kb_intelligence.py query --index-path artifacts/temporary/kb-intelligence.sqlite --query list-by-type --object-type Transaction
python utilities/genexus_kb_intelligence.py validate-queries --index-path artifacts/temporary/kb-intelligence.sqlite --validation-cases-path cases.json
```

Regras essenciais:

- `metadata`, `objects`, `evidence`, `relations` e `schema_version = 2` formam o contrato do SQLite; indice schema 1 exige rebuild.
- o catalogo efetivo de tipos vem de `documentation/references/gx-object-type-catalog.json`, com override opcional por `--parallel-kb-root` ou `--catalog-override-path`.
- queries semanticas em tipo `queryableByKbIntelligence=false` retornam `blocked=true`, `reason=QUERY_NOT_SEMANTIC_FOR_TYPE` e exit `11`.
- `last_index_build_run_at` e gravado pelo build; `last_xpz_materialization_run_at` so entra quando fornecido explicitamente por metadata.
- ausencia no indice nao prova inexistencia; prova apenas que o extrator nao encontrou evidencia dentro do escopo indexado.
- fixtures, validacoes e exemplos versionados devem ser sinteticos.

## GeneXus/MSBuild com gates

`utilities/xpz_external_automation.py` concentra a superficie local para MSBuild/headless:

```powershell
python utilities/xpz_external_automation.py msbuild-plan --operation import-preview --kb-path "C:\Kb" --xpz-path "C:\Pacotes\candidato.xpz" --log-path "artifacts\temporary\import-preview-plan.json"

python utilities/xpz_external_automation.py msbuild-run --operation probe --kb-path "C:\Kb" --working-directory "artifacts\temporary\probe" --log-path "artifacts\temporary\probe\probe.json"
```

Operacoes reais usam o mesmo `msbuild-run`, mas exigem `--execute`, token, paths explicitos, log JSON, working directory seguro e gates da operacao. `import` exige `--confirm-automatic-import`; `build-all` e `specify-generate` exigem `--confirm-post-import-build` e evidencia de import concluido; `import`, `build-all`, `consistency --fix` e reorg exigem backup/aprovacao adicionais. O executavel esperado da instalacao local e `GeneXus.exe`; `gx.exe` nao e criado nem assumido.

## Convencoes de saida

- `artifacts/exports/` guarda bundles de mutacao e validacao gerados por `genexus_platform.py apply`
- `artifacts/reports/` guarda reports derivados do workspace, como exportacoes de corpus
- `artifacts/temporary/` guarda scratchpads e derivados efemeros de KBs e XPZs externos
- apenas `.gitkeep` fica versionado nessas pastas; o restante e saida local ignorada

## Validacao recomendada

Execute a partir da raiz interna `Cursor-GeneXus/` quando alterar documentacao, skills ou contratos:

```bash
python utilities/workspace_contracts.py
python utilities/genexus_knowledge.py validate --json
python -m unittest discover -s tests -p test_genexus_kb_intelligence.py
python -m unittest discover -s tests -p test_xpz_external_automation.py
python -m unittest discover -s tests -p test_xpz_scripts_absorption.py
python -m unittest discover -s tests -p test_genexus_knowledge.py
python -m unittest discover -s tests -p test_dual_authoring_tools.py
python -m unittest discover -s tests -p test_compose_and_validate_xpz.py
```

## Politica de persistencia

Analises de KB ou XPZ externo podem acontecer sob demanda, mas seus derivados devem permanecer fora da superficie versionada. O destino permitido para saidas temporarias do workspace e `artifacts/temporary/`; qualquer relatorio permanente precisa nascer como regra generica, nao como memoria de uma KB externa.
