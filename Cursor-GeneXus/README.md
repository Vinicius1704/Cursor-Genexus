# Cursor-GeneXus

Workspace para estudar, documentar e automatizar fluxos de GeneXus com foco em contratos, documentacao generica, validacao estrutural, inspecao somente leitura de KBs, manipulacao segura de XPZ, trilha local XPZ e uma camada de conhecimento para agentes.

## Principios

- nenhuma KB ou XPZ de terceiros pode virar memoria fixa do repositorio
- entradas externas devem ser tratadas como efemeras
- documentacao versionada deve permanecer generica e reutilizavel
- validadores e testes devem bloquear regressao conceitual

## Estrutura

```
Cursor-GeneXus/
  utilities/              # 33 ferramentas Python (inspect, search, compose, validate, platform, contracts, knowledge)
  tests/                  # Testes unitarios e contratuais com fixtures sinteticos
  documentation/          # Portal generico GeneXus (10 volumes) + knowledge layer + guias + referencias
  skills-in-preparation/  # 18 skills com conhecimento de dominio real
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
| genexus-xpz-msbuild-import-export | Import/export MSBuild experimental |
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
| `workspace_contracts.py` | Validar contratos de skills, portal, referencias e linguagem editorial |
| `genexus_knowledge.py` | Preflight e busca local de cards GeneXus/XPZ para agentes |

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
- [Referencias](documentation/references/README.md) -- fontes oficiais, manifestos e base de erros
- [Superpowers](documentation/superpowers/README.md) -- apoio interno de processo e organizacao
- [Trilha XPZ](documentation/genexus-portal/v10-xpz-platform-track/README.md) -- plataforma local XPZ baseada em skills
- [GeneXus Knowledge Layer](documentation/genexus-knowledge/README.md) -- cards e preflight agentico para tarefas GeneXus/XPZ
- [Templates](templates/README.md) -- templates XML de objetos e PowerShell XPZ sanitizado

## Preflight GeneXus para agentes

Antes de agir em tarefas GeneXus/XPZ, rode:

```bash
python utilities/genexus_knowledge.py preflight --task "descreva a tarefa" --json
```

O preflight retorna skills, cards, guardrails, riscos e validacoes esperadas. Ele orienta o agente, mas nao substitui importacao, especificacao ou build reais no GeneXus.

Na trilha XPZ atual, o preflight tambem cobre gates de SourceSanity, colisao de pacote `import_file`, revisao por blocos funcionais, drift de metadados e ordem de importacao WorkWithPlus controlada.

## Convencoes de saida

- `artifacts/exports/` guarda bundles de mutacao e validacao gerados por `genexus_platform.py apply`
- `artifacts/reports/` guarda reports derivados do workspace, como exportacoes de corpus
- `artifacts/temporary/` guarda scratchpads e derivados efemeros de KBs e XPZs externos
- apenas `.gitkeep` fica versionado nessas pastas; o restante e saida local ignorada

## Validacao recomendada

Execute a partir da raiz interna `Cursor-GeneXus/` quando alterar documentacao, skills ou contratos:

```bash
python utilities/workspace_contracts.py
python -m unittest discover -s tests -p test_genexus_knowledge.py
python -m unittest discover -s tests -p test_dual_authoring_tools.py
python -m unittest discover -s tests -p test_compose_and_validate_xpz.py
```

## Politica de persistencia

Analises de KB ou XPZ externo podem acontecer sob demanda, mas seus derivados devem permanecer fora da superficie versionada. O destino permitido para saidas temporarias do workspace e `artifacts/temporary/`; qualquer relatorio permanente precisa nascer como regra generica, nao como memoria de uma KB externa.
