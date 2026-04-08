# Auditoria Completa do Repositorio

## Escopo

Esta auditoria revisa o estado tecnico do workspace `Cursor-GeneXus` com foco em:

- utilitarios Python centrais
- wrappers e CLIs de apoio
- suites automatizadas em `testes/`
- documentacao principal e dossies mais recentes
- consistencia entre codigo, artefatos gerados e texto publicado

## Evidencia executada

- `python -m unittest discover -s testes -v` -> `43/43` testes OK
- `python utilitarios\verificar_perfis_genexus.py --json` -> perfis `k2b` e `wwp` confirmados como prontos
- `python utilitarios\inspect_genexus_kb.py "C:\KBs\ExternalProject"` -> leitura read-only confirmada
- `python utilitarios\catalogar_objetos_autoria.py --kb-dir C:\KBs\ExternalProject --stack k2b ...` -> catalogo `k2b` regenerado
- `python utilitarios\catalogar_objetos_autoria.py --kb-dir C:\KBs\ExternalProject --stack wwp ...` -> catalogo `wwp` regenerado
- `python utilitarios\montar_matriz_confianca.py --stack generic|k2b|wwp ...` -> matrizes regeneradas
- `python utilitarios\exportar_corpus_treinamento.py --stack all ...` -> corpus local regenerado
- `python utilitarios\validar_contratos_workspace.py --json` -> contrato estrutural do workspace validado
- `python utilitarios\exportar_catalogo_workspace.py --stack all --json` -> catalogo unificado de portal, skills e matrizes gerado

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

- o workspace tinha um portal com front matter parcialmente padronizado, mas as skills ainda dependiam de texto livre como `Stack target:` e nao havia uma camada unica para validar ou exportar o acervo como contrato consumivel por agentes.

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

### 5. Fronteira global de anonimização

Problema:

- a anonimização estava forte na documentacao principal, mas ainda havia risco residual em codigo versionado, fixtures, stdout dos CLIs e JSONs derivados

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
- guias e README alinhados com a regra de anonimização global do workspace

## Resumo tecnico

O nucleo do repositorio esta saudavel: a base de inspecao read-only, edicao de XPZ, wrappers e suites de teste passou integralmente na validacao atual. Os principais desvios encontrados nesta rodada foram corrigidos. O que resta em aberto hoje e mais sobre curadoria e operacao do que sobre quebra funcional imediata.
