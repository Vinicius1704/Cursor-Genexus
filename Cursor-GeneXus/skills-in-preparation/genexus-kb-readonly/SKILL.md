---
name: genexus-kb-readonly
description: Inspecao e analise de Knowledge Bases GeneXus no sistema de arquivos - estrutura, metadados, indices e evidencias.
id: genexus-kb-readonly
titulo: GeneXus KB Readonly
stack_profile: generic
skill_type: analysis
kb_scope: generic
frameworks:
  - genexus
  - gam
fontes_principais:
  - ../../documentation/genexus-portal/v01-foundations/README.md
  - ../../documentation/guides/genexus-kb-readonly-playbook.md
  - ../../documentation/guides/plataforma-de-contratos-do-workspace.md
relacionados:
  - ../genexus-xpz-workflow/SKILL.md
  - ../genexus-framework-triage/SKILL.md
maturidade: operational
tags:
  - genexus
  - generic
  - kb
  - readonly
  - analysis
---

# GeneXus KB Readonly

## Purpose

Fornecer workflows concretos para inspecionar Knowledge Bases GeneXus no sistema de arquivos sem modificar nada. Extrair metadados, identificar frameworks, mapear objetos e preparar contexto para trabalho com XPZ.

## When to use

- Ao receber um caminho para uma KB GeneXus e precisar entender seu conteudo
- Ao preparar contexto antes de exportar ou criar XPZs
- Ao identificar frameworks instalados (K2B, WWP, GAM)
- Ao mapear objetos candidatos para modificacao

## KB File Structure

Uma KB GeneXus no sistema de arquivos tem esta estrutura:

```
KB_ROOT/
  model.ini                    # Versao do GeneXus, DataStore config
  knowledgebase.connection     # Connection string do banco da KB
  *.gxw                        # Arquivo de workspace GeneXus
  kb.data                      # Dados internos da KB
  nav_objs.xml                 # Indice de navegacao de objetos
  iar_objs.xml                 # Indice de objetos IAR
  GXRESTSPC/                   # Especificacoes REST geradas
  UserControls/                # User Controls instalados
  CSSLibraries/                # Bibliotecas CSS
  K2BTools-001/                # Diretorio K2B Tools (se instalado)
  WorkWithPlus*/               # Diretorio WWP (se instalado)
```

### model.ini

Arquivo INI com configuracoes da KB:
- Versao do GeneXus (ex: `18.0.14`)
- Data Stores configurados (Default, GAM, outros)
- Propriedades de geracao

### knowledgebase.connection

XML com connection string para o banco de metadados da KB (nao o banco da aplicacao).

### nav_objs.xml

Indice XML com todos os objetos navegaveis. Cada entrada contem:
- Nome do objeto
- Caminho de navegacao (hierarquia de pastas)
- Tipo inferido pela posicao na arvore

### iar_objs.xml

Indice de objetos IAR (Import Artifact Repository). Util para mapear dependencias.

## Inspection Workflow

1. **Verificar existencia**: confirmar que `model.ini` existe no diretorio
2. **Ler model.ini**: extrair versao GeneXus e Data Stores
3. **Ler knowledgebase.connection**: identificar DBMS e banco
4. **Parsear nav_objs.xml**: listar todos os objetos e suas categorias
5. **Detectar frameworks**:
   - K2B Tools: presenca de `K2BTools-001/` ou objetos com prefixo `K2B`
   - WorkWithPlus: presenca de `WorkWithPlus*/` ou objetos com prefixo `WW`
   - GAM: Data Store chamado `GAM` no model.ini
6. **Gerar snapshot**: usar `python utilities/genexus_platform.py snapshot <caminho_kb>`

## Using the Utilities

### inspect_genexus_kb.py

```bash
python utilities/inspect_genexus_kb.py <caminho_kb>
python utilities/inspect_genexus_kb.py <caminho_kb> --json
```

Retorna: versao GeneXus, Data Stores, sinais de K2B/WWP/GAM, design system, seguranca.

### genexus_platform.py (snapshot)

```bash
python utilities/genexus_platform.py snapshot <caminho_kb> --json
```

Retorna: snapshot completo com objetos classificados, cobertura semantica, sinais de framework, candidatos a target.

## Evidence Pack

O snapshot gera um "evidence pack" com:
- `candidate_targets`: objetos rankeados por prioridade para modificacao
- `compatibility_targets`: versoes GeneXus compativeis detectadas
- `framework_signals`: sinais de K2B, WWP, GAM
- `source_coverage`: quais indices estao disponiveis

## Primary references

- Leia as referencias do front matter (`fontes_principais`) como ponto de entrada.
- Consulte o playbook de KB readonly e o portal de documentacao para workflows detalhados.

## Workflow

1. Receba o caminho da KB fornecido pelo usuario.
2. Verifique a existencia de `model.ini` para confirmar que e uma KB valida.
3. Extraia versao GeneXus e Data Stores do `model.ini`.
4. Parseie `nav_objs.xml` para listar objetos e categorias.
5. Detecte frameworks instalados (K2B, WWP, GAM) por sinais no filesystem.
6. Gere snapshot com `genexus_platform.py snapshot` para contexto completo.

## Guardrails

- KB e SEMPRE somente leitura -- nunca modificar arquivos dentro da KB
- Usar caminhos explicitos fornecidos pelo usuario (nunca hardcodar)
- Derivados de analise vao em `artifacts/temporary/`, nunca no repo
- Nao assumir que nav_objs.xml esta completo -- pode faltar objetos
- Qualquer operacao de escrita requer XPZ, nunca acesso direto a KB

## Outputs

- Relatorio de inspecao da KB (JSON ou texto)
- Snapshot normalizado com classificacao semantica
- Evidence pack com candidatos a target
- Contexto de frameworks para decisao de stack

## Handoff

- Se a tarefa evoluir para modificacao de objetos, encaminhe para `genexus-xpz-workflow`
- Se precisar identificar a stack (K2B vs WWP), encaminhe para `genexus-framework-triage`
- Qualquer dado derivado da KB e efemero e deve ser descartado apos o uso
