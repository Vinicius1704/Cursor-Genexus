---
name: genexus-framework-triage
description: Arvore de decisao para identificar e selecionar frameworks GeneXus (K2B Tools, WorkWithPlus, GAM) e determinar a stack correta.
id: genexus-framework-triage
titulo: GeneXus Framework Triage
stack_profile: generic
skill_type: triage
kb_scope: generic
frameworks:
  - genexus
  - gam
  - k2btools
  - workwithplus
fontes_principais:
  - ../../documentation/genexus-portal/v02-generic-maps/README.md
  - ../../documentation/guides/plataforma-de-contratos-do-workspace.md
relacionados:
  - ../genexus-kb-readonly/SKILL.md
  - ../genexus-k2b-authoring/SKILL.md
  - ../genexus-wwp-authoring/SKILL.md
maturidade: operational
tags:
  - genexus
  - triage
  - k2b
  - wwp
  - gam
  - framework
---

# GeneXus Framework Triage

## Purpose

Fornecer uma arvore de decisao clara para identificar quais frameworks estao presentes numa KB ou XPZ GeneXus e determinar a stack correta para autoria e modificacao.

## When to use

- Ao receber uma KB ou XPZ desconhecidos e precisar identificar a stack
- Ao decidir qual skill de autoria usar (K2B vs WWP vs generico)
- Ao classificar objetos por framework para priorizar trabalho
- Ao avaliar compatibilidade entre frameworks

## Framework Detection Signals

### K2B Tools

Sinais de presenca:
- Diretorio `K2BTools-001/` na KB
- Objetos com prefixo `K2B` no nome (K2BEntityServices, K2BTrnForm, K2BMenu)
- Referencia a `Aries` (design system K2B)
- Patterns de Entity Services nos objetos
- MasterPage `K2BT_MasterPage`

### WorkWithPlus (WWP)

Sinais de presenca:
- Diretorio `WorkWithPlus*/` na KB
- Objetos com prefixo `WW` (WWMasterPage, WWSearchWC)
- Referencias a `DynamicForms`, `Prompt`, `Filter`
- Base Objects: `WWPBaseObjects`
- Menus: `LoadMenu_GAMMenu`

### GAM (GeneXus Access Manager)

Sinais de presenca:
- Data Store chamado `GAM` no model.ini
- Objetos com prefixo `GAM` (GAMApplication, GAMUser, GAMRole)
- Tabelas `gam.*` no banco de dados
- Configuracao de seguranca integrada nas propriedades dos objetos

## Decision Tree

```
1. A KB tem diretorio K2BTools-001/?
   SIM -> K2B Tools instalado
   NAO -> prossiga

2. A KB tem diretorio WorkWithPlus*/?
   SIM -> WorkWithPlus instalado
   NAO -> prossiga

3. O model.ini declara Data Store GAM?
   SIM -> GAM configurado
   NAO -> apenas GeneXus puro

4. Objetos no nav_objs.xml tem prefixo K2B?
   SIM -> K2B ativo (confirma #1 ou indica uso parcial)

5. Objetos no nav_objs.xml tem prefixo WW?
   SIM -> WWP ativo (confirma #2 ou indica uso parcial)
```

## Stack Combinations

Combinacoes comuns encontradas na pratica:

| Stack | Descricao |
|-------|-----------|
| GeneXus puro | Sem frameworks adicionais |
| GeneXus + GAM | Autenticacao centralizada |
| GeneXus + K2B + GAM | ERP tipico com menus K2B e seguranca GAM |
| GeneXus + WWP + GAM | Aplicacao web moderna com WWP e seguranca GAM |
| GeneXus + K2B + WWP + GAM | Raro, mas possivel em KBs grandes com ambos |

## Routing to Skills

Apos identificar a stack:
- **K2B detectado**: use `genexus-k2b-authoring` para autoria
- **WWP detectado**: use `genexus-wwp-authoring` para autoria
- **Apenas GeneXus/GAM**: use `genexus-authoring-foundations` + `genexus-gam-integration`
- **Ambos K2B e WWP**: identifique qual framework controla o objeto alvo antes de escolher

## Using the Utilities

```bash
python utilities/inspect_genexus_kb.py <caminho_kb> --json
```

O campo `k2b_signals`, `wwp_signals` e `gam_signals` no output indicam presenca de cada framework.

```bash
python utilities/genexus_platform.py snapshot <caminho> --json
```

O campo `frameworks_detected` lista todos os frameworks encontrados.

## Primary references

- Leia as referencias do front matter (`fontes_principais`) como ponto de entrada.
- Consulte os mapas genericos do portal para sinais de deteccao de cada framework.

## Workflow

1. Inspecione a KB ou XPZ com os utilitarios de snapshot.
2. Verifique presenca de diretorios K2B (`K2BTools-001/`) e WWP (`WorkWithPlus*/`).
3. Analise `model.ini` para detectar Data Store GAM.
4. Confirme sinais cruzando prefixos de objetos em `nav_objs.xml`.
5. Classifique a stack (K2B+GAM, WWP+GAM, puro, etc.) e roteie para a skill de autoria correta.

## Guardrails

- Nao assumir framework pela aparencia do nome de um unico objeto
- Confirmar com multiplos sinais antes de rotear para uma skill especifica
- K2B e WWP podem coexistir mas raramente controlam o mesmo objeto
- GAM e quase universal em aplicacoes web GeneXus modernas

## Outputs

- Identificacao da stack (lista de frameworks)
- Roteamento para skill de autoria correta
- Classificacao de objetos por framework

## Handoff

- Apos identificar K2B, encaminhe para `genexus-k2b-authoring`
- Apos identificar WWP, encaminhe para `genexus-wwp-authoring`
- Para GAM especificamente, encaminhe para `genexus-gam-integration`
