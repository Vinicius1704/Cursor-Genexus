---
name: genexus-wwp-authoring
description: Autoria com WorkWithPlus - WorkWith panels, prompts, filtros, dynamic forms, base objects e integracao GAM.
id: genexus-wwp-authoring
titulo: GeneXus WWP Authoring
stack_profile: wwp
skill_type: authoring
kb_scope: wwp
frameworks:
  - genexus
  - workwithplus
  - gam
fontes_principais:
  - ../../documentation/genexus-portal/v09-workwithplus-track/README.md
  - ../../documentation/guides/plataforma-de-contratos-do-workspace.md
relacionados:
  - ../genexus-framework-triage/SKILL.md
  - ../genexus-gam-integration/SKILL.md
  - ../genexus-authoring-foundations/SKILL.md
maturidade: operational
tags:
  - genexus
  - wwp
  - workwithplus
  - prompts
  - dynamic-forms
  - filters
---

# GeneXus WWP Authoring

## Purpose

Fornecer guia completo para autoria em KBs que usam WorkWithPlus, cobrindo WorkWith panels, prompts, filtros, dynamic forms, base objects e integracao com GAM. Consolida os topicos de prompts e dynamic forms que antes eram skills separadas.

## When to use

- Ao trabalhar com objetos WWP (WW panels, WWMasterPage)
- Ao configurar prompts, filtros e opcoes de busca
- Ao usar dynamic forms para formularios configuráveis
- Ao integrar WWP com menus GAM
- Ao configurar WWP Base Objects

## WWP Object Types

### WorkWith Panels (WW)

Paineis gerados pelo WorkWithPlus para CRUD:
- Nomeados com prefixo `WW` seguido do nome da Transaction
- Geram listagem com grid, filtros, acoes e navegacao
- Customizaveis via eventos e nodes do WorkWith

### WWMasterPage

MasterPage padrao do WorkWithPlus:
- Layout responsivo com sidebar, header, content area
- Integracao com sistema de menus GAM via `LoadMenu_GAMMenu`
- Suporta temas e branding customizados

### WWPBaseObjects

Infraestrutura base do WWP:
- Objetos fundamentais que todos os WW panels dependem
- Inclui web components compartilhados, estilos, scripts
- Nao deve ser modificado diretamente

## Prompts e Filtros

### Prompts

Janelas de selecao popup para campos:
- `SearchWC` -- web component de busca
- `ManageFilters` -- gerenciador de filtros salvos
- `SaveFilterAs` -- salvar filtro com nome
- `ExportOptions` -- opcoes de exportacao (Excel, PDF, etc.)

### Filtros

Sistema de filtragem avancada:
- Filtros por coluna no grid
- Filtros avancados com multiplos criterios
- Filtros salvos por usuario
- Filtros combinados (AND/OR)

Configuracao via propriedades do WorkWith node:
- `FilterType`: tipo de filtro (text, date range, combo, etc.)
- `FilterPosition`: posicao do filtro (header, sidebar, popup)
- `DefaultFilter`: filtro padrao aplicado ao abrir

## Dynamic Forms

Dynamic Forms permitem formularios configuraveis em runtime:
- Campos mostrados/ocultos com base em regras
- Layout ajustavel sem recompilacao
- Configuracao armazenada em tabelas de parametros

Objetos envolvidos:
- `WWP_DF_*` -- prefixo para objetos de Dynamic Forms
- `DynamicForm` / `DynamicForms` -- marcadores no source

## Integracao com GAM

### Menus GAM no WWP

```genexus
LoadMenu_GAMMenu  // carrega itens de menu do GAM
GAMWW*            // objetos de integracao GAM+WWP
```

Fluxo:
1. GAM autentica o usuario
2. WWP carrega menus com base nas permissoes GAM
3. Itens de menu sao filtrados por role/permission
4. Menu renderizado no sidebar da WWMasterPage

### Base Objects GAM

`WWPBaseObjects` inclui infraestrutura para:
- Login GAM integrado
- Redirecionamento pos-login
- Gerenciamento de sessao

## Primary references

- Leia as referencias do front matter (`fontes_principais`) como ponto de entrada.
- Consulte o track WorkWithPlus do portal para padroes de prompts, filtros e dynamic forms.

## Workflow

1. Confirme que a KB usa WorkWithPlus via framework triage.
2. Identifique o objeto WWP alvo (WW panel, prompt, filtro, dynamic form).
3. Customize usando nodes de extensao do WorkWith, nunca editando WWPBaseObjects.
4. Configure filtros e prompts via propriedades do WorkWith node.
5. Integre menus GAM com `LoadMenu_GAMMenu` na WWMasterPage.

## Guardrails

- Nao modificar WWPBaseObjects diretamente
- Customizacoes de WW panels devem usar pontos de extensao do WorkWith node
- Dynamic Forms dependem de tabelas de configuracao -- verificar seeding
- Temas WWP sao aplicados globalmente -- testar em multiplas resolucoes
- WorkWith re-gera codigo -- customizacoes fora de nodes de extensao podem ser perdidas

## Outputs

- WW panels configurados e customizados
- Filtros e prompts funcionais
- Dynamic forms com regras de visibilidade
- Menus GAM integrados

## Handoff

- Se precisar de detalhes sobre GAM API, encaminhe para `genexus-gam-integration`
- Se precisar de multi-tenancy, encaminhe para `genexus-multi-tenant`
- Se precisar empacotar em XPZ, encaminhe para `genexus-xpz-workflow`
