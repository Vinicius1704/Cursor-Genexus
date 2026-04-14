---
name: genexus-k2b-authoring
description: Autoria com K2B Tools - Entity Services, patterns, menus, seguranca GAM, MasterPages e design system Aries.
id: genexus-k2b-authoring
titulo: GeneXus K2B Authoring
stack_profile: k2b
skill_type: authoring
kb_scope: k2b
frameworks:
  - genexus
  - k2btools
  - gam
fontes_principais:
  - ../../documentation/genexus-portal/v08-k2btools-track/README.md
  - ../../documentation/guides/plataforma-de-contratos-do-workspace.md
relacionados:
  - ../genexus-framework-triage/SKILL.md
  - ../genexus-gam-integration/SKILL.md
  - ../genexus-authoring-foundations/SKILL.md
maturidade: operational
tags:
  - genexus
  - k2b
  - k2btools
  - menus
  - security
  - aries
  - entity-services
---

# GeneXus K2B Authoring

## Purpose

Fornecer guia completo para autoria em KBs que usam K2B Tools, cobrindo Entity Services, patterns, menus, integracao com GAM, MasterPages e design system Aries. Consolida os topicos de menus e seguranca que antes eram skills separadas.

## When to use

- Ao trabalhar com objetos K2B (K2BEntityServices, K2BTrnForm, K2BMenu)
- Ao configurar menus K2B com integracao GAM
- Ao criar ou modificar MasterPages K2B (K2BT_MasterPage)
- Ao trabalhar com design system Aries
- Ao configurar seguranca integrada via K2B + GAM

## K2B Object Types

### K2BEntityServices

Pattern principal que gera CRUD automatico para Transactions:
- Liga-se a uma Transaction via propriedades de pattern
- Gera automaticamente: listagem (Grid), formulario (Form), filtros
- Configuravel via Pattern Settings no GeneXus IDE

### K2BTrnForm

Formulario gerado por K2B Entity Services:
- Herda layout do pattern
- Customizavel via Events e Rules da Transaction base
- Suporta tabs, grids embutidos, validacoes visuais

### K2BMenu

Sistema de menus hierarquico do K2B:
- `K2BListAllMenusInitializations` -- inicializa todos os menus
- `K2BListAllStaticMenus` -- menus estaticos
- `FastStartGAMMenuLoader` -- carrega menus do GAM
- `GAMApplicationMenuToK2BMultiLevelMenu` -- converte menu GAM para K2B multi-nivel

## MasterPage (K2BT_MasterPage)

A MasterPage principal em KBs K2B. Estrutura tipica do Event Start:

```genexus
Event Start
    &User = GAMUser.Get()
    &UsuarioGUID = &User.GUID
    // Resolucao de tenant (se multi-tenant)
    // Carregamento de menus
    // Configuracao de branding
EndEvent
```

Pontos criticos:
- Event Start executa em TODA pagina -- logica pesada impacta performance
- Nao fazer redirect incondicional (causa ERR_TOO_MANY_REDIRECTS)
- GAMUser.Get() retorna o usuario autenticado -- se nulo, nao autenticado
- Alteracoes na MasterPage afetam TODOS os Web Panels que a usam

## Menus e Seguranca GAM

### Fluxo de menu K2B + GAM

1. Usuario faz login via GAM
2. GAM resolve roles e permissions do usuario
3. K2B carrega menus com base nas permissions
4. `FastStartGAMMenuLoader` filtra itens de menu por permissao
5. Menu renderizado no sidebar da MasterPage

### GAM Applications

Para K2B funcionar com GAM:
- A aplicacao GAM deve estar configurada com `IntegratedSecurityLevel = true`
- Cada item de menu K2B mapeia para uma GAM Permission
- `GAMApplication.Get()` retorna a app GAM ativa

### Configuracao de seguranca

- `IntegratedSecurityPermissionPrefix`: prefixo de permissoes por objeto
- Security Level dos Web Panels: `Authentication` (requer login) ou `Public`
- Objetos com seguranca integrada sao filtrados automaticamente do menu

## Design System Aries

Aries e o design system visual do K2B:
- Temas e estilos aplicados via K2B Pattern Settings
- Componentes visuais padronizados (botoes, cards, grids, formularios)
- Responsivo por padrao
- Configuravel via propriedades de tema no GeneXus IDE

## Primary references

- Leia as referencias do front matter (`fontes_principais`) como ponto de entrada.
- Consulte o track K2B Tools do portal e a documentacao de Entity Services para padroes detalhados.

## Workflow

1. Confirme que a KB usa K2B Tools via framework triage.
2. Identifique o objeto K2B alvo (Entity Services, TrnForm, Menu).
3. Customize usando pontos de extensao (Events/Rules da Transaction base), nunca editando objetos gerados.
4. Configure menus K2B com permissoes GAM via `FastStartGAMMenuLoader`.
5. Teste a MasterPage K2BT verificando Event Start e ausencia de redirect loops.

## Guardrails

- Nao modificar objetos gerados por K2B patterns diretamente -- usar Events/Rules da Transaction
- Alteracoes na K2BT_MasterPage afetam toda a aplicacao
- Sempre testar menu apos alteracoes de permissao GAM
- K2B patterns re-geram codigo -- customizacoes fora de pontos de extensao podem ser perdidas
- Erros pre-existentes na MasterPage (src0247, src0246) podem ser disparados ao reimportar

## Outputs

- Objetos K2B configurados corretamente
- Menus integrados com GAM
- MasterPage com logica de seguranca

## Handoff

- Se precisar de detalhes sobre GAM API, encaminhe para `genexus-gam-integration`
- Se precisar de multi-tenancy, encaminhe para `genexus-multi-tenant`
- Se precisar empacotar em XPZ, encaminhe para `genexus-xpz-workflow`
