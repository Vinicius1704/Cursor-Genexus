# Auditoria Completa do Repositorio

## Escopo

Esta auditoria revisa o estado tecnico do workspace `Cursor-GeneXus` com foco em:

- utilitarios Python centrais
- wrappers e CLIs de apoio
- suites automatizadas em `testes/`
- documentacao principal e dossies mais recentes
- consistencia entre codigo, artefatos gerados e texto publicado

## Evidencia executada

- na rodada auditada de `2026-04-08`, `python -m unittest discover -s testes -v` -> `97/97` testes OK
- `python utilitarios\verificar_perfis_genexus.py --json` -> perfis `k2b` e `wwp` confirmados como prontos
- `python utilitarios\inspect_genexus_kb.py "C:\KBs\ExternalProject"` -> leitura read-only confirmada
- `python utilitarios\catalogar_objetos_autoria.py --kb-dir C:\KBs\ExternalProject --stack k2b ...` -> catalogo `k2b` regenerado
- `python utilitarios\catalogar_objetos_autoria.py --kb-dir C:\KBs\ExternalProject --stack wwp ...` -> catalogo `wwp` regenerado
- `python utilitarios\montar_matriz_confianca.py --stack generic|k2b|wwp ...` -> matrizes regeneradas
- `python utilitarios\exportar_corpus_treinamento.py --stack all ...` -> corpus local regenerado
- `python utilitarios\validar_contratos_workspace.py --json` -> contrato estrutural do workspace validado
- `python utilitarios\exportar_catalogo_workspace.py --stack all --json` -> catalogo unificado de portal, skills e matrizes gerado
- `python utilitarios\planejar_mudanca_genexus.py <xpz> --request-text "Troque o source de GenericLoadRoutine para msg('novo');" --json` -> planner NL com `resolved_intent`, `ambiguity_status` e `reference_doc_ids`
- `python utilitarios\aplicar_mudanca_xpz.py <xpz> --plan-file plan.json --bundle-dir bundle --real-cert-config real-cert.json --json` -> bundle completo com `output.xpz`, `rollback.xpz`, `bundle-manifest.json`, `validation-report.json`, `certification-report.json` e promocao de `proof_class` quando a certificacao real passa

## Correcoes aplicadas nesta rodada

### 1. Escape por prefixo textual na validacao de saida

Problema:

- `utilitarios/genexus_authoring_profiles.py` aceitava caminhos como `artefatos/relatorios-escape/...` porque comparava strings com `startswith(...)`, em vez de validar ancestralidade real de `Path`.

Impacto:

- alguns comandos de autoria podiam gravar fora das raizes previstas sem serem bloqueados.

Correcao:

- a validacao agora usa `path.relative_to(...)` por meio de `is_relative_to(...)`.

Cobertura:

- `test_validate_workspace_output_path_rejects_prefix_escape`

### 2. Classificacao incorreta de objetos `*WW` no stack `wwp`

Problema:

- a heuristica de `utilitarios/genexus_kb_readonly.py` reconhecia `WW*`, `WWPBaseObjects.*` e `WorkWithPlus.*`, mas nao nomes que terminam com `WW`.

Impacto:

- objetos reais como `PessoaWW` e `SolicitacaoServicoWW` apareciam como framework `genexus` no catalogo `wwp`.

Correcao:

- a classificacao `wwp` passou a considerar tambem nomes com sufixo `WW`.

Cobertura:

- `test_catalog_authoring_objects_marks_suffix_ww_entries_as_workwithplus`

### 3. Curadoria `wwp` excessivamente larga

Problema:

- o catalogo `wwp` usava curingas largos como `WWPBaseObjects.*` e `WorkWithPlus.DynamicForms.*`, o que fazia a `ExternalProject` explodir para `187` exemplares e uma rota `wwp-dynamic-forms` com `86` objetos.

Impacto:

- a saida automatica ficava correta como inventario bruto, mas ruim como trilha curta de estudo.

Correcao:

- a priorizacao `wwp` passou a usar exemplares ancora explicitos e a ordenacao agora respeita a prioridade declarada, nao a ordem acidental do `nav_objs.xml`.

Cobertura:

- `test_catalog_authoring_objects_keeps_wwp_catalog_curated`

### 4. Plataforma de contratos para skills, portal e catalogos

Problema:

- o workspace tinha um portal com front matter parcialmente padronizado, mas as skills ainda dependiam de metadata textual legada no corpo e nao havia uma camada unica para validar ou exportar o acervo como contrato consumivel por agentes.

Impacto:

- havia assimetria entre blocos antigos e novos, risco de drift editorial e necessidade de regras duplicadas entre testes, scripts e corpus.

Correcao:

- foi criada a biblioteca `utilitarios/workspace_contracts.py`, acompanhada dos CLIs `validar_contratos_workspace.py` e `exportar_catalogo_workspace.py`
- as `18` skills foram migradas para front matter YAML contratual e secoes obrigatorias
- as paginas legadas do portal receberam `stack_profile` coerente com o volume
- `genexus_authoring_profiles.py` passou a consumir o catalogo normalizado do workspace

Cobertura:

- `test_workspace_contract_validator_reports_no_errors`
- `test_workspace_catalog_export_includes_portal_skills_and_matrices`
- `test_all_skills_follow_contract_schema`
- `test_all_portal_documents_follow_contract_schema`

### 5. Fronteira global de anonimizacao

Problema:

- a anonimizacao estava forte na documentacao principal, mas ainda havia risco residual em codigo versionado, fixtures, stdout dos CLIs e JSONs derivados

Impacto:

- um utilitario ou artefato regenerado podia reintroduzir identidade confidencial mesmo quando o texto principal do repositorio parecia sanitizado

Correcao:

- `ExternalProject` e `ExternalProject` passaram a ser a fronteira publica obrigatoria do workspace
- os CLIs baseados em KB preservam aliases nas saidas publicas
- `analyze_aurora_erp_xpz.py` passou a sanitizar `xpz_path`, `xml_entry`, `KB/version`, descricoes e papeis derivados
- os guias e READMEs agora deixam explicito que mapeamentos para caminhos reais devem permanecer privados

Cobertura:

- `test_resolve_documented_kb_alias_prefers_stack_signals_without_real_names`
- `test_inspect_genexus_kb_cli_accepts_documented_alias_via_env_override`
- `test_search_nav_objects_cli_accepts_documented_alias_via_env_override`
- `test_catalogar_objetos_autoria_cli_accepts_documented_alias_via_env_override`
- `test_analyze_externalproject_kb_wrapper_hides_real_local_path`
- `test_analyze_aurora_erp_xpz_cli_redacts_confidential_identity_in_outputs`

### 6. Fundacao da plataforma universal de KB/XPZ

Problema:

- o workspace ja tinha leitura forte de KB e XPZ, mas ainda operava com scripts especializados separados para snapshot, catalogacao, mutacao e validacao

Impacto:

- ficava dificil evoluir para um fluxo universal, com a mesma linguagem intermediaria para entender entradas diferentes e planejar mudancas deterministicas

Correcao:

- foi criada a biblioteca `utilitarios/genexus_platform.py` com IR canonica para `KnowledgeBaseSnapshot`, `XpzSnapshot`, `GeneXusObject`, `ChangeIntent`, `ChangePlan`, `MutationResult` e `ValidationReport`
- os CLIs `snapshot_genexus_input.py`, `catalogar_objetos_genexus.py`, `planejar_mudanca_genexus.py`, `aplicar_mudanca_xpz.py`, `validar_mudanca_genexus.py`, `comparar_snapshots_genexus.py` e `ingestar_docs_oficiais.py` passaram a compartilhar a mesma base
- a mutacao inicial agora segue fluxo `XPZ-first`, com `KB` mantida apenas como leitura e suporte para orientar `XPZ`, snapshot de entrada, plano explicito, bundle auditavel, diff estrutural mais diff semantico por familia e validacao pos-mudanca com pos-condicoes controladas
- a camada nova tambem introduziu um corpus local forte de documentacao oficial, agora sustentado por manifest canônico, indices semanticos, `chunks` locais e busca offline

Cobertura:

- `test_snapshot_genexus_input_cli_detects_kb`
- `test_snapshot_genexus_input_cli_reports_kb_semantics_as_structural_only`
- `test_snapshot_genexus_input_cli_detects_xpz`
- `test_catalogar_objetos_genexus_cli_emits_semantic_catalog`
- `test_planejar_mudanca_genexus_cli_emits_supported_plan`
- `test_planejar_mudanca_genexus_cli_treats_kb_as_readonly_support`
- `test_planejar_mudanca_genexus_cli_reports_user_friendly_error_for_missing_intent`
- `test_aplicar_mudanca_xpz_cli_generates_output_and_rollback`
- `test_validar_mudanca_genexus_cli_reports_postconditions`
- `test_validar_mudanca_genexus_cli_rejects_unverifiable_postconditions`
- `test_comparar_snapshots_genexus_cli_reports_structural_diff`
- `test_ingestar_docs_oficiais_cli_builds_local_corpus`

### 7. Correcao dos findings da revisao minuciosa

Problema:

- a plataforma nova ainda inflava a cobertura semantica de `KB`, ignorava pos-condicoes declaradas no plano, aceitava mutacao ambigua de `Description` e devolvia traceback cru nos CLIs novos

Impacto:

- catalogos e snapshots podiam prometer suporte semantico maior do que o realmente comprovado
- o validador podia aprovar mudancas mesmo quando uma pos-condicao declarada era impossivel ou nao verificavel
- mutacoes de metadata em `XPZ` podiam escrever no lugar errado
- erros simples de uso geravam uma experiencia de CLI mais hostil e menos operacional

Correcao:

- `build_semantic_coverage(...)` passou a separar familias com suporte semantico real das familias apenas reconhecidas estruturalmente em `KB`
- `validate_change(...)` passou a exigir pos-condicoes controladas e a falhar fechado para pos-condicoes nao suportadas
- `edit_xpz.set_property(...)` agora trata `Description` no atributo canonico `description`
- os wrappers da plataforma universal passaram a capturar excecoes e devolver mensagens curtas de erro em `stderr`
- a documentacao central e as referencias publicadas tiveram limpeza de artefatos de encoding

Cobertura:

- `test_snapshot_genexus_input_cli_reports_kb_semantics_as_structural_only`
- `test_validar_mudanca_genexus_cli_rejects_unverifiable_postconditions`
- `test_aplicar_mudanca_xpz_cli_generates_output_and_rollback`
- `test_planejar_mudanca_genexus_cli_reports_user_friendly_error_for_missing_intent`

### 8. Fase forte do programa universal `XPZ-first`

Problema:

- a fundacao da plataforma universal ja unificava snapshot, catalogo, planner e mutacao, mas ainda faltava endurecer prova, bundle, schema version, `KB Evidence Pack` e CLIs read-only para considerar as areas principais realmente fortes

Impacto:

- o repositorio precisava subir de uma base promissora para uma base forte em leitura `KB`, planejamento por linguagem natural, mutacao auditavel de `XPZ`, diff semantico e integracao do corpus oficial com todo o ecossistema

Correcao:

- `snapshot_genexus_input.py` passou a emitir `evidence_pack`, `candidate_targets`, `support_limits`, `source_coverage`, `compatibility_targets` e contexto de navegacao mais rico para entradas `KB`
- `catalogar_objetos_genexus.py` reforcou a leitura de familias centrais em `XPZ`, incluindo `Menu/Pattern`, com evidencia, papeis de framework e `reference_doc_ids`
- `planejar_mudanca_genexus.py` agora aceita `intent.json`, `--request-text` e `--request-file`, com `resolved_intent`, `ambiguity_status`, `risk_summary` e bloqueio explicito de ambiguidade
- `aplicar_mudanca_xpz.py` passou a gerar bundle completo com `output.xpz`, `rollback.xpz`, `bundle-manifest.json`, `resolved-plan.json`, `diff.json`, `validation-report.json` e `certification-report.json`
- `validar_mudanca_genexus.py` e `comparar_snapshots_genexus.py` passaram a expor consistencia do pedido, invariantes locais, schema version, classe de prova estrutural e diff semantico por familia
- os CLIs de `KB` agora aceitam `--json` em stdout, devolvem erro amigavel sem traceback cru e publicam contexto de navegacao mais util para handoff em `XPZ`
- o corpus oficial ganhou `knowledge_packs`, filtros por `framework_role` e `compatibility`, mantendo o manifest canonico como fonte de verdade offline

Cobertura:

- `test_snapshot_genexus_input_cli_emits_strong_kb_evidence_pack`
- `test_snapshot_genexus_input_cli_keeps_kb_evidence_contract_consistent`
- `test_planejar_mudanca_genexus_cli_accepts_natural_language_request`
- `test_planejar_mudanca_genexus_cli_blocks_ambiguous_natural_language_request`
- `test_aplicar_mudanca_xpz_cli_generates_complete_bundle_with_certification`
- `test_aplicar_mudanca_xpz_cli_returns_nonzero_when_validation_fails`
- `test_plan_validate_and_compare_emit_schema_versions`
- `test_inspect_kb_cli_supports_json_stdout`
- `test_search_nav_objects_cli_reports_friendly_error_for_invalid_path`

## Observacoes operacionais

### 1. Artefatos em `artefatos/relatorios/` sao majoritariamente locais

Estado atual confirmado:

- `.gitignore` ignora praticamente todo `artefatos/relatorios/`
- apenas `artefatos/relatorios/external-project-kb-inspecao.json` e versionado como referencia

Impacto:

- documentacao nao deve tratar JSONs e JSONL dessa pasta como conteudo garantido de um checkout limpo.

Tratamento documental adotado:

- os textos agora distinguem documentos versionados em `documentacao/analises/` de saidas locais regeneraveis em `artefatos/relatorios/`.

### 2. Higiene local em `artefatos/temporarios/`

Estado atual observado:

- ha subdiretorios temporarios com `Permission denied` durante `rg` e `Get-ChildItem -Recurse`

Impacto:

- varreduras recursivas do workspace podem produzir ruido e mascarar resultados.

Leitura recomendada:

- tratar esses diretorios como residuos locais de execucoes anteriores, nao como parte confiavel do repositorio.

## Estado documental apos a revisao

Foi alinhado:

- nome do workspace em `README.md`
- comando principal de verificacao em `README.md`
- changelog com a rodada de auditoria e verificacao atualizada
- portal central com referencia explicita a auditoria
- dossies do programa dual e da `ExternalProject` com distincao entre documentos versionados e artefatos locais
- catalogo `wwp` regenerado com curadoria curta e ordenacao estavel
- guias e README alinhados com a regra de anonimizacao global do workspace
- README e analises centrais alinhados com a nova plataforma universal de KB/XPZ
- manifest canonico de docs oficiais e projecoes humanas agora alinhados e validados de forma cruzada
- portal, referencias e analises centrais atualizados para a fase forte do programa `XPZ-first`, com planner NL, evidence pack de `KB`, bundle auditavel e diff semantico por familia
- `apply` agora impede sobrescrever o XPZ de entrada, bloqueia escrita fora do workspace e move o bundle padrao para `artefatos/exportacoes/`
- `validate` agora separa melhor `target_resolved` de `operations_backed_by_diff` e evita ruido de idempotencia quando o alvo do plano nem existe

## Resumo tecnico

O nucleo do repositorio esta saudavel: a base de inspecao read-only, edicao `XPZ-first`, bundle auditavel, corpus oficial local e suites de teste passou integralmente na validacao atual. Os principais desvios encontrados nesta rodada foram corrigidos, inclusive o drift entre o manifest canonico do corpus oficial e suas projecoes humanas e a ausencia de um harness configuravel para certificacao real. O que resta em aberto hoje e mais sobre ampliacao de cobertura semantica e profundidade de matriz por familia/stack do que sobre quebra funcional imediata.

## Suplemento 2026-04-09

Mudancas realizadas apos esta auditoria:

- `workspace_contracts.py` passou a validar tambem links no corpo dos documentos Markdown, rejeitando caminhos absolutos locais e verificando existencia de caminhos relativos
- `genexus_platform.py` foi decomposto em fachada (1570 linhas) + `genexus_platform_planning.py` (370 linhas), `genexus_platform_mutation.py` (315 linhas) e `genexus_platform_validation.py` (810 linhas), alem dos ja existentes `genexus_platform_io.py` e `genexus_platform_docs.py`
- `detect_installation_profiles` passou a aceitar caminhos configuraveis, tornando o teste deterministico em CI
- `gerar_xpz_ficha_cadastral_parceiro.py` passou a validar caminhos de saida contra o workspace
- imports mortos removidos de `test_dual_authoring_tools.py` e `genexus_kb_readonly.py`
- 25 campos `snapshot` normalizados de caminhos Windows para aliases (`ExternalProject`, `ExternalProject`)
- suite atualizada para 114 testes
