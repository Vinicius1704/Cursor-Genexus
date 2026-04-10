# Changelog

## 2026-04-09

### CI neutralization, path guards, body-link contracts, and modularization

- neutraliza a dependencia ambiental da CI refatorando `detect_installation_profiles` para aceitar caminhos configuraveis e reescrevendo o teste para usar fixtures deterministicas com `GeneXus.exe` fake
- adiciona smoke check real separado com `@unittest.skipUnless` para validacao local opcional de instalacoes GeneXus
- aplica `validate_workspace_mutation_path` em `gerar_xpz_ficha_cadastral_parceiro.py` para confinar toda escrita dentro do workspace, alinhando o gerador XPZ com a mesma politica de caminho dos outros utilitarios
- adiciona `validate_body_links` em `workspace_contracts.py` para rejeitar caminhos absolutos locais e validar existencia de caminhos relativos no corpo dos documentos Markdown, estendendo o contrato de front matter para o corpo
- corrige caminhos absolutos locais em `documentacao/superpoderes/README.md` para caminhos relativos
- extrai `genexus_platform_planning.py` (370 linhas, 7 funcoes), `genexus_platform_mutation.py` (315 linhas, 11 funcoes) e `genexus_platform_validation.py` (810 linhas, 14 funcoes) de `genexus_platform.py`, reduzindo o modulo principal de 2985 para 1570 linhas
- re-exports via `__getattr__` garantem compatibilidade retroativa com importacoes existentes

### Verificacao

- `python utilitarios\validar_contratos_workspace.py --json` -> `0` erros estruturais
- `python -m unittest discover -s testes -v` -> `114/114` testes OK

### Workspace hardening, documentation governance, and CI baseline

- estabiliza o smoke dependente de `KB` real em `testes/test_dual_authoring_tools.py`, trocando asserts de nomes rigidos por invariantes contratuais da curadoria de autoria
- oficializa `utilitarios/gerar_xpz_ficha_cadastral_parceiro.py` e `testes/test_gerar_xpz_ficha_cadastral_parceiro.py` como utilitario especializado suportado, sem promovelo ao nucleo universal `KB/XPZ`
- cria `utilitarios/front_matter.py` como helper unico para front matter e faz testes, `workspace_contracts.py` e `genexus_authoring_profiles.py` convergirem para a mesma fonte interpretativa
- reduz a concentracao de `utilitarios/genexus_platform.py` extraindo helpers de IO/runtime para `utilitarios/genexus_platform_io.py` e helpers de docs para `utilitarios/genexus_platform_docs.py`, mantendo o modulo principal como facade publica
- adiciona indices versionados em `documentacao/README.md`, `documentacao/analises/README.md`, `documentacao/guias/README.md` e `documentacao/referencias/README.md`
- consolida um hub explicito de contratos na camada `documentacao/`, reforca a trilha `wwp` com referencias locais e torna as matrizes de confianca mais acionaveis com lacunas residuais explicadas
- adiciona `.github/workflows/ci.yml` para validar contratos e executar a suite deterministica do repositorio sem depender de `KB` real nem de runtime GeneXus

### Verificacao

- `python utilitarios\validar_contratos_workspace.py --json` -> `0` erros estruturais
- `python -m unittest discover -s testes -v` -> `103/103` testes OK

## 2026-04-08

### Strong-total phase 1 of the XPZ-first universal program

- eleva `utilitarios/genexus_platform.py` para a primeira fase forte do programa universal `XPZ-first`, com roundtrip mais robusto, bundle auditavel e contratos mais claros entre snapshot, plano, mutacao e validacao
- fortalece o catalogo `XPZ` para `Procedure`, `Transaction`, `Data Provider`, `API`, `Web Panel`, `Web Master Panel`, `SDT`, `Domain` e `Menu/Pattern`, preservando `GAM`, `K2BTools` e `WorkWithPlus` como papeis de framework aditivos
- faz `snapshot_genexus_input.py` emitir `evidence_pack`, `candidate_targets`, `support_limits`, `compatibility_targets`, `source_coverage` e contexto de navegacao mais rico para entradas `KB`
- faz `planejar_mudanca_genexus.py` aceitar `intent.json`, `--request-text` e `--request-file`, com `resolved_intent`, `ambiguity_status`, `evidence_refs`, `reference_doc_ids`, `risk_summary` e schema version explicita
- faz `aplicar_mudanca_xpz.py` gerar o bundle padrao com `output.xpz`, `rollback.xpz`, `bundle-manifest.json`, `resolved-plan.json`, `diff.json`, `validation-report.json` e `certification-report.json`
- amplia `validar_mudanca_genexus.py` e `comparar_snapshots_genexus.py` para expor consistencia do pedido, invariantes locais, classe de prova estrutural, schema version e diff semantico por familia com delta de papeis de framework
- endurece a prova automatizada para manter `proof_class` consistente entre `apply` e `validate`, e faz o `apply` falhar com codigo de saida nao zero quando a validacao ou a prova estrutural falham
- adiciona harness local configuravel de certificacao real por import/build, consumido por `apply` e `validate` via `--real-cert-config` ou `CURSOR_GENEXUS_REAL_CERT_CONFIG`, promovendo a `proof_class` para `certified_real_import` ou `certified_real_build` quando a infraestrutura GeneXus real esta disponivel
- faz `apply` validar caminhos de `out`, `rollback` e `bundle` contra o workspace, mover o bundle padrao para `artefatos/exportacoes/` e bloquear colisao com o XPZ de entrada
- corrige `request_consistency` e a trilha de prova para falharem de forma honesta quando o alvo do plano nao resolve ou nao produz diff observavel
- fortalece os CLIs de `KB` com `--json` em stdout, erro amigavel sem traceback cru e payloads de navegacao mais uteis para handoff em `XPZ`
- expande o corpus oficial local com `knowledge_packs`, filtros por `framework_role` e `compatibility`, mantendo operacao offline e projecoes humanas validadas

### Verificacao

- na rodada de `2026-04-08`, `python -m unittest discover -s testes -v` -> `97/97` testes OK
- `python utilitarios\validar_contratos_workspace.py --json` -> `0` erros estruturais, com `21` documentos e `25` topicos no corpus oficial

### Workspace contract platform and skill retrofit

- introduz `utilitarios/workspace_contracts.py` como biblioteca interna para parser, validacao e exportacao de catalogos do workspace
- adiciona os CLIs `utilitarios/validar_contratos_workspace.py` e `utilitarios/exportar_catalogo_workspace.py`
- refatora `genexus_authoring_profiles.py` para consumir metadata normalizada de skills e portal, em vez de depender de metadata textual legada no corpo das skills
- migra as `18` skills para front matter YAML contratual com `id`, `titulo`, `stack_profile`, `skill_type`, `kb_scope`, `frameworks`, `fontes_principais`, `relacionados`, `maturidade` e `tags`
- padroniza as `18` skills com as secoes `Purpose`, `When to use`, `Primary references`, `Workflow`, `Guardrails`, `Outputs` e `Handoff`
- adiciona `stack_profile` nas paginas legadas do portal e fecha a coerencia de volume em `v01` ate `v09`
- cria o guia `documentacao/guias/plataforma-de-contratos-do-workspace.md` e o snapshot `documentacao/analises/2026-04-08-catalogo-workspace-contratual.md`

### Audit pass and documentation refresh (workspace)

- corrige a validacao de caminho em `utilitarios/genexus_authoring_profiles.py` para usar ancestralidade real de `Path`, bloqueando escapes como `artefatos/relatorios-escape/...`
- corrige a classificacao de objetos `*WW` em `utilitarios/genexus_kb_readonly.py`, fazendo `PessoaWW` e `SolicitacaoServicoWW` entrarem como `workwithplus` no catalogo `wwp`
- adiciona testes de regressao para os dois defeitos acima
- reduz a curadoria do catalogo `wwp` para exemplares ancora explicitamente priorizados, em vez de curingas largos de framework
- atualiza a documentacao principal para refletir o estado comprovado do repositorio, distinguindo documentos versionados de artefatos locais ignorados pelo Git
- registra a nova curadoria `wwp` da `ExternalProject` com `10` exemplares e rotas `2/5/3`

### Alias-aware KB tooling and privacy hardening

- faz `inspect_genexus_kb.py`, `search_nav_objects.py` e `catalogar_objetos_autoria.py` aceitarem `ExternalProject` e `ExternalProject` como aliases operacionais de KB
- move a resolucao desses aliases para `utilitarios/genexus_kb_readonly.py`, com suporte a `CURSOR_GENEXUS_AURORA_ERP_KB_DIR`, `CURSOR_GENEXUS_BOREAL_KB_DIR`, `GENEXUS_K2B_KB_DIR` e `GENEXUS_WWP_KB_DIR`
- remove nomes reais residuais de codigo versionado e fixtures de teste
- sanitiza `kb_directory` e caminhos derivados como `*.gxw` nas saidas publicas quando a entrada usa alias documental
- sanitiza `analyze_aurora_erp_xpz.py` para nunca propagar identidade confidencial em `xpz_path`, `xml_entry`, `KB/version`, descricoes e papeis derivados
- cobre os comandos publicos e o wrapper `analyze_externalproject_kb.py` com testes de CLI especificos para aliases

### Verificacao

- `python utilitarios\validar_contratos_workspace.py --json` -> `0` erros estruturais em skills e portal
- `python utilitarios\exportar_catalogo_workspace.py --stack all --json` -> catalogo normalizado com portal, skills e matrizes
- `python -m unittest discover -s testes -v` -> `43/43` testes OK
- `python utilitarios\verificar_perfis_genexus.py --json` -> perfis `k2b` e `wwp` prontos
- `python utilitarios\inspect_genexus_kb.py "C:\KBs\ExternalProject"` -> executou em modo read-only
- `python utilitarios\catalogar_objetos_autoria.py --kb-dir C:\KBs\ExternalProject --stack wwp ...` -> catalogo curado com `10` exemplares e `PessoaWW`/`SolicitacaoServicoWW` classificados como `workwithplus`

### Universal KB/XPZ platform foundation

- introduz `utilitarios/genexus_platform.py` como camada compartilhada de IR, snapshot, planner, mutacao, diff e validacao
- adiciona os CLIs `snapshot_genexus_input.py`, `catalogar_objetos_genexus.py`, `planejar_mudanca_genexus.py`, `aplicar_mudanca_xpz.py`, `validar_mudanca_genexus.py`, `comparar_snapshots_genexus.py` e `ingestar_docs_oficiais.py`
- cria snapshot unificado para `KB`, `XPZ` e diretorios mistos, com manifesto comum de entrada
- adiciona catalogo universal de objetos com reconhecimento de familia semantica, suporte de mutacao e base para analise forte em `XPZ`
- implementa planner deterministico `XPZ-first` e aplicacao com rollback para `Source`, `part source` e propriedade top-level
- adiciona diff estrutural entre snapshots com tags semanticas limitadas e validacao pos-mudanca por alvo, operacao e pos-condicoes controladas
- cria corpus local inicial de documentacao oficial indexada a partir das referencias versionadas
- documenta a nova plataforma em `documentacao/analises/2026-04-08-plataforma-universal-kb-xpz.md`
- endurece a politica operacional para manter `KB` como leitura e suporte, deixando `XPZ` como unica superficie canonica de criacao e mutacao

### Strong XPZ catalog contract

- separa no catalogo `XPZ` as camadas `classification`, `semantic_profile`, `framework_profile`, `structure_profile` e `selectors`
- introduz rastreabilidade por objeto com `declared_type_name`, `semantic_family`, `object_role`, `confidence` e `reference_topics`
- torna `GAM`, `K2BTools` e `WorkWithPlus` papeis de framework de primeira classe no catalogo, sem substituir a familia GeneXus base
- reforca a leitura honesta de `KB` como suporte estrutural/read-only, sem inflar semantica forte onde ela nao existe
- atualiza a documentacao de referencia para incluir `Transaction object`, `Procedure Source`, `API object`, `Business Component property`, `Web Panel`, `SDT`, `Domain`, `Data Provider`, `K2BTools patterns`, `GAM Applications` e fontes WorkWithPlus relacionadas

### Strong local official-docs corpus

- cria o manifest canonico `documentacao/referencias/corpus-docs-oficiais-manifest.json` como fonte de verdade machine-readable para docs oficiais
- adiciona `utilitarios/docs_official_corpus.py` para validacao, normalizacao, indices semanticos, `chunks`, cobertura e busca local
- faz `utilitarios/ingestar_docs_oficiais.py` gerar schema forte com `documents`, `topics`, `chunks`, `indexes`, `coverage` e `warnings`
- adiciona o CLI `utilitarios/buscar_docs_oficiais.py` para consulta local por texto livre, framework, familia e `reference_topic`
- integra o corpus ao catalogo forte de `XPZ`, que agora pode emitir `reference_doc_ids` junto de `reference_topics`
- expande `utilitarios/validar_contratos_workspace.py` para validar o manifest canonico, incluindo topicos inexistentes, duplicidades, inconsistencias e topicos sem documento
- atualiza o portal e as referencias humanas para explicar a diferenca entre manifest canonico, corpus JSON regeneravel, consulta local, projecoes humanas e fonte oficial externa

### Corpus projection hardening after review

- faz o loader do manifest aceitar JSON em `utf-8-sig`, incluindo arquivos salvos com BOM no PowerShell/Windows
- move `run_cli_entrypoint` para `utilitarios/cli_common.py` e desacopla `ingestar_docs_oficiais.py` e `buscar_docs_oficiais.py` do import de `genexus_platform.py`
- adiciona validacao de projecoes humanas do corpus para garantir que todo documento canonico apareca em `genexus-k2b-wwp-gam-fontes.md` e em `v06/01-catalogo-fontes.md`
- alinha o apendice humano do portal e as referencias narrativas com os papeis e classificacoes canonicas do manifest

### Verificacao

- `python -m unittest testes.test_genexus_platform -v` -> `15/15` testes OK
- `python -m unittest discover -s testes -v` -> `68/68` testes OK
- `python utilitarios\validar_contratos_workspace.py --json` -> `0` erros estruturais, incluindo `0` drift entre manifest canonico e projecoes humanas obrigatorias

### Review-driven hardening of the universal platform

- corrige a cobertura semantica de snapshots de `KB` para permanecer estrutural quando o objeto nao tem suporte semantico comprovado
- faz `validar_mudanca_genexus.py` rejeitar pos-condicoes nao verificaveis ou nao suportadas
- alinha a mutacao de `Description` ao atributo canonico do objeto em `XPZ`, em vez de gravar apenas uma property auxiliar
- adiciona tratamento de erro amigavel aos wrappers dos CLIs da plataforma universal
- limpa artefatos de encoding publicados em referencias e no portal

### Verificacao

- `python -m unittest testes.test_genexus_platform -v` -> `12/12` testes OK
- `python -m unittest discover -s testes -v` -> `55/55` testes OK
- `python utilitarios\validar_contratos_workspace.py --json` -> `0` erros estruturais

### Harden KB and XPZ tooling after review (`8a183ad`)

- fortalece a leitura de `model.ini` para associar `MODEL` e `DataStores` com prioridade para correspondencia numerica entre secoes
- melhora a leitura de XPZ para respeitar o encoding declarado no XML, com fallbacks seguros para inspecao e edicao
- substitui copias soltas dos utilitarios XPZ da skill por wrappers finos apontando para a implementacao canonica da raiz
- padroniza o front matter do portal `portal-genexus` com taxonomia controlada em `frameworks` e caminhos reais em `relacionados`
- adiciona testes de regressao para parser de KB, encoding de XPZ, wrappers da skill e contrato estrutural do portal

### Verificacao

- `python -m unittest discover -s testes -v` -> `17/17` testes OK na data do commit
- `python habilidades-em-preparacao\genexus-xpz-dadoscarga\utilitarios\inspect_xpz.py --help` -> OK
- `python utilitarios\inspect_genexus_kb.py "C:\KBs\ExternalProject"` -> executou sem escrita
- arquivos sentinela do KB (`model.ini`, `nav_objs.xml`, `kb.data`) permaneceram inalterados
