# Cursor-GeneXus

Workspace para estudar, documentar e automatizar fluxos de GeneXus com foco em contratos, documentacao generica, validacao estrutural e ferramentas de apoio.

## Principios

- nenhuma KB ou XPZ de terceiros pode virar memoria fixa do repositorio
- entradas externas devem ser tratadas como efemeras
- documentacao versionada deve permanecer generica e reutilizavel
- validadores e testes devem bloquear regressao conceitual

## Estrutura

```
Cursor-GeneXus/
  utilities/              # 32 ferramentas Python (inspect, edit, compose, validate, platform)
  tests/                  # Testes unitarios com fixtures sinteticos
  documentation/          # Portal generico GeneXus (9 volumes) + guias + referencias
  skills-in-preparation/  # 10 skills com conhecimento de dominio real
  templates/              # Templates XML para objetos GeneXus
  artifacts/              # Exports, relatorios, saidas temporarias
  .cursor/rules/          # 4 Cursor Rules para guiar o AI
  .github/workflows/      # CI: validacao de contratos + testes
  AGENTS.md               # Guia para agentes AI
```

## Skills (skills-in-preparation/)

| Skill | Foco |
|-------|------|
| genexus-authoring-foundations | Sintaxe GeneXus, variaveis, controle, chamadas |
| genexus-kb-readonly | Inspecao de KB, metadados, indices |
| genexus-xpz-workflow | Criacao, modificacao e validacao de XPZ |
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
| `inspect_xpz.py` | Inspecionar conteudo de XPZ |
| `edit_xpz.py` | Extrair/substituir source, alterar propriedades |
| `compose_xpz.py` | Compor XPZ a partir de header + objetos XML |
| `validate_genexus_source.py` | Validar codigo GeneXus antes de empacotar |
| `inspect_genexus_kb.py` | Inspecionar arquivos de KB |
| `genexus_platform.py` | Pipeline completo: snapshot, catalog, plan, apply, validate |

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
- [Guias](documentation/guides/) -- regras do workspace
- [Referencias](documentation/references/) -- fontes oficiais + error database
- [Templates](templates/README.md) -- templates XML de objetos

## Politica de persistencia

Analises de KB ou XPZ externo podem acontecer sob demanda, mas seus derivados devem permanecer fora da superficie versionada. O destino permitido para saidas temporarias do workspace e `artifacts/temporary/`.
