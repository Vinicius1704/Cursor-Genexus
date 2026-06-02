---
name: genexus-validation-and-gxtest
description: Catalogo de erros de compilacao GeneXus, padroes de validacao pre-build e diagnostico de problemas comuns.
id: genexus-validation-and-gxtest
titulo: GeneXus Validation and GXtest
stack_profile: generic
skill_type: validation
kb_scope: generic
frameworks:
  - genexus
  - gam
fontes_principais:
  - ../../documentation/genexus-portal/v07-authoring-foundations/README.md
  - ../../documentation/guides/plataforma-de-contratos-do-workspace.md
relacionados:
  - ../genexus-authoring-foundations/SKILL.md
  - ../genexus-xpz-workflow/SKILL.md
maturidade: operational
tags:
  - genexus
  - validation
  - errors
  - compilation
  - gxtest
---

# GeneXus Validation and GXtest

## Purpose

Fornecer um catalogo de erros de compilacao GeneXus, padroes de validacao pre-build e workflows de diagnostico para resolver problemas comuns antes e apos importacao de XPZs.

## When to use

- Ao encontrar erros de compilacao (spc/src) no GeneXus
- Ao validar codigo GeneXus antes de empacotar em XPZ
- Ao diagnosticar falhas de importacao de XPZ
- Ao investigar erros de runtime (redirect loops, connection errors)

## Compilation Error Catalog

### Warnings (spc - Specification)

| Codigo | Mensagem | Causa | Solucao |
|--------|----------|-------|---------|
| spc0047 | Variable X not defined; N(10.2) assumed | Variavel usada no codigo sem declaracao | Declarar a variavel com tipo explicito |

### Errors (src - Source)

| Codigo | Mensagem | Causa | Solucao |
|--------|----------|-------|---------|
| src0246 | Call to non-defined object X | Objeto chamado nao existe na KB | Verificar nome exato (case-sensitive) |
| src0247 | Call to program X is not valid | Chamada a objeto invalida (tipo incompativel) | Verificar que o objeto existe e e chamavel |
| src0306 | Subroutine X is defined but never used | Sub declarada sem uso | Remover a sub ou adicionar chamada Do 'X' |

### Import Errors

| Erro | Causa | Solucao |
|------|-------|---------|
| Invalid format, MajorVersion not found | Header do XPZ malformado | Extrair header de XPZ valido da mesma KB |
| Validation of Object X failed | Objeto importado tem erros de compilacao | Corrigir o codigo fonte e reimportar |

### Runtime Errors

| Erro | Causa | Solucao |
|------|-------|---------|
| ERR_TOO_MANY_REDIRECTS | Loop de redirect em MasterPage | Verificar Event Start: nao redirecionar incondicionalmente |
| Connection refused (PostgreSQL) | Credenciais ou servidor errado | Verificar WebSession/DBConnection |

## Pre-Build Validation Checklist

Antes de importar um XPZ, verificar:

1. **Header valido**: MajorVersion, MinorVersion, Build presentes
2. **Escopo delta-only**: pacote contem somente objetos novos/alterados e dependencias minimas
3. **Metadata global ausente**: pacote de importacao nao traz `KnowledgeBase`, `Version`, `Environment` nem catalogo global `Attributes`
4. **Variaveis declaradas**: toda variavel usada no Source tem `<Variable>` correspondente
5. **Nomes de objetos**: chamadas `.Call()` referenciam objetos que existem na KB destino
6. **CDATA intacto**: Source blocks usam `<![CDATA[...]]>`
7. **Dependencies completas**: todos os GUIDs de tipo de objeto e parte usados no delta estao mapeados

## Diagnostic Workflow

### Para erros de compilacao

1. Ler a mensagem completa (codigo, linha, char)
2. Consultar o catalogo acima
3. Localizar o objeto e a parte (Source, Events, Rules)
4. Aplicar a correcao
5. Revalidar (rebuild no GeneXus)

### Para falhas de importacao

1. Verificar o log de importacao completo
2. Separar warnings de errors (warnings nao bloqueiam)
3. Se o erro e de validacao de um objeto, verificar se e pre-existente
4. Considerar importar sem o objeto problematico e fazer a alteracao manual

### Para redirect loops

1. Identificar qual MasterPage e usada pelo objeto
2. Examinar o Event Start da MasterPage
3. Verificar se ha redirect incondicional (Call a outra pagina sem condicao)
4. Verificar Security Level do WebPanel de destino

## Using Utilities for Validation

```bash
python utilities/inspect_xpz.py arquivo.xpz --show-source
python utilities/validate_genexus_source.py arquivo.xpz
python utilities/genexus_platform.py validate antes.xpz depois.xpz
```

## Primary references

- Leia as referencias do front matter (`fontes_principais`) como ponto de entrada.
- Consulte o catalogo de erros spc/src e o portal de documentacao para diagnosticos detalhados.

## Workflow

1. Leia a mensagem de erro completa (codigo, objeto, linha).
2. Consulte o catalogo de erros (spc/src) para identificar causa e solucao.
3. Localize o objeto e a parte afetada (Source, Events, Rules).
4. Aplique a correcao seguindo o padrao documentado.
5. Execute validacao pre-build no XPZ antes de importar.
6. Revalide apos importacao para confirmar resolucao.

## Guardrails

- Warnings (spc) nao bloqueiam build mas indicam problemas potenciais
- Errors (src) bloqueiam build e devem ser corrigidos
- Erros pre-existentes na KB podem ser disparados ao reimportar um objeto
- Nunca ignorar spc0047 -- pode causar truncamento de dados ou calculo errado
- Nunca importar XPZ amplo por comodidade; excesso de metadata ou atributos globais pode causar conflito de import/build

## Outputs

- Diagnostico de erros com causa e solucao
- Validacao pre-build de XPZ
- Relatorio de diferenca antes/depois

## Handoff

- Se o erro requer mudanca de codigo, encaminhe para `genexus-authoring-foundations`
- Se o erro e no XPZ, encaminhe para `genexus-xpz-workflow`
- Se o erro e de framework (K2B/WWP), encaminhe para a skill correspondente
