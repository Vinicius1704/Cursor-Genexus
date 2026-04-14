---
name: genexus-gam-integration
description: Integracao com GeneXus Access Manager (GAM) - API de usuarios, atributos customizados, aplicacoes, OAuth, roles e seeding de banco.
id: genexus-gam-integration
titulo: GeneXus GAM Integration
stack_profile: generic
skill_type: authoring
kb_scope: generic
frameworks:
  - genexus
  - gam
fontes_principais:
  - ../../documentation/genexus-portal/v07-authoring-foundations/README.md
  - ../../documentation/references/genexus-k2b-wwp-gam-fontes.md
  - ../../documentation/guides/plataforma-de-contratos-do-workspace.md
relacionados:
  - ../genexus-multi-tenant/SKILL.md
  - ../genexus-k2b-authoring/SKILL.md
  - ../genexus-wwp-authoring/SKILL.md
maturidade: operational
tags:
  - genexus
  - gam
  - authentication
  - oauth
  - security
  - user-attributes
---

# GeneXus GAM Integration

## Purpose

Fornecer guia completo para integrar com o GeneXus Access Manager (GAM), incluindo API de usuarios, atributos customizados (User Additional Data), aplicacoes, OAuth, roles/permissions e seeding de banco de dados.

## When to use

- Ao trabalhar com autenticacao e autorizacao em GeneXus
- Ao precisar armazenar dados customizados por usuario (UserAtt)
- Ao configurar aplicacoes GAM e OAuth
- Ao fazer seeding de tabelas GAM no banco de dados
- Ao integrar GAM com sistemas multi-tenant

## GAM Architecture

O GAM usa um Data Store dedicado (chamado `GAM`) separado do banco da aplicacao. Estrutura de tabelas principal:

- `gam.gamuseratt` -- atributos customizados de usuarios
- `gam.gamuser` -- usuarios
- `gam.gamrole` -- roles
- `gam.gampermission` -- permissions
- `gam.gamapplication` -- aplicacoes registradas
- `gam.gamoauthapplication` -- configuracoes OAuth

## GAM User API

### Obter usuario autenticado

```genexus
&GAMUser = GAMUser.Get()
If not &GAMUser.GUID.IsEmpty()
    // usuario autenticado
    &nomeUsuario = &GAMUser.Name
    &emailUsuario = &GAMUser.Email
    &guidUsuario = &GAMUser.GUID
EndIf
```

### User Additional Data (GetAttribute/SetAttribute)

O GAM permite armazenar dados customizados por usuario na tabela `gam.gamuseratt`.

**Ler atributo customizado:**

```genexus
&GAMUser = GAMUser.Get()
&GAMUserAttribute = &GAMUser.GetAttribute(!"TenantGUID", &GAMErrors)
If &GAMErrors.Count = 0
    &valor = &GAMUserAttribute.Value
EndIf
```

**Escrever atributo customizado:**

```genexus
&GAMUser = GAMUser.Get()
&GAMUserAttribute = new()
&GAMUserAttribute.Id = !"TenantGUID"
&GAMUserAttribute.Value = &novoValor
&GAMUser.SetAttribute(&GAMUserAttribute, &GAMErrors)
```

Variaveis necessarias:
- `&GAMUser` -- tipo `GAMUser`
- `&GAMUserAttribute` -- tipo `GAMUserAttribute`
- `&GAMErrors` -- tipo `GAMError Collection`

### Carregar usuario por GUID

```genexus
&GAMUser = GAMUser.Load(!"guid-do-usuario", &GAMErrors)
If &GAMErrors.Count = 0
    // usuario carregado
EndIf
```

## GAM Applications

Uma aplicacao GAM e a entidade que conecta usuarios, roles e permissoes.

### Obter aplicacao ativa

```genexus
&GAMApp = GAMApplication.Get()
&nomeApp = &GAMApp.Name
```

### Verificar permissao

```genexus
If GAMUser.CheckPermission(!"NomePermissao")
    // usuario tem permissao
EndIf
```

## OAuth Configuration

Para habilitar login OAuth (Google, Microsoft, etc.):

1. Registrar a aplicacao no provedor OAuth
2. Configurar na tabela `gam.gamoauthapplication`:
   - `GAMOAuthApplicationName`: nome do provedor
   - `GAMOAuthApplicationKey`: client ID
   - `GAMOAuthApplicationSecret`: client secret
   - `GAMOAuthApplicationCallbackURL`: URL de callback

## Database Seeding

### Seed de User Additional Data

Para pre-popular atributos de usuario via SQL direto:

```sql
INSERT INTO gam.gamuseratt (
    GAMUserAttId,
    GAMUserAttName, 
    GAMUserAttValue,
    GAMUserId
)
SELECT
    gen_random_uuid(),
    'TenantGUID',
    'valor-do-atributo',
    GAMUserId
FROM gam.gamuser
WHERE GAMUserName = 'usuario@email.com'
AND NOT EXISTS (
    SELECT 1 FROM gam.gamuseratt
    WHERE GAMUserId = gamuser.GAMUserId
    AND GAMUserAttName = 'TenantGUID'
);
```

### Seed de OAuth Application

```sql
INSERT INTO gam.gamoauthapplication (
    GAMOAuthApplicationId,
    GAMOAuthApplicationName,
    GAMOAuthApplicationKey,
    GAMOAuthApplicationSecret,
    GAMOAuthApplicationCallbackURL,
    GAMOAuthApplicationEnabled
) VALUES (
    gen_random_uuid(),
    'Google',
    'client-id-aqui',
    'client-secret-aqui',
    'https://app.exemplo.com/oauth/callback',
    true
);
```

## GAM Data Store Configuration

No `model.ini` da KB, o GAM deve ter um Data Store separado:

```
[DataStore:GAM]
DBMS=PostgreSQL
Server=localhost
Database=NomeBancoGAM
```

O Data Store GAM nao deve ser afetado por `EVENT_BEFORE_CONNECT` (que muda a conexao dinamicamente para multi-tenancy).

## Primary references

- Leia as referencias do front matter (`fontes_principais`) como ponto de entrada.
- Consulte as fontes de referencia K2B/WWP/GAM e o portal de documentacao para detalhes da API GAM.

## Workflow

1. Verifique que o Data Store GAM esta configurado no `model.ini`.
2. Use `GAMUser.Get()` para obter o usuario autenticado no contexto web.
3. Leia ou escreva atributos customizados via `GetAttribute`/`SetAttribute`, sempre verificando `GAMErrors`.
4. Configure aplicacoes e permissoes GAM conforme necessario.
5. Prepare scripts de seeding SQL para ambientes especificos (nunca versionar dados reais).

## Guardrails

- GAM User API so funciona em contexto web autenticado (nao em batch/procedures sem sessao)
- `GetAttribute` retorna erro se o atributo nao existe -- sempre verificar `&GAMErrors.Count`
- Seeds via SQL devem usar `gen_random_uuid()` para GUIDs (PostgreSQL)
- Nunca armazenar senhas em texto plano nas tabelas GAM
- O Data Store GAM deve ser protegido no `EVENT_BEFORE_CONNECT` (nao trocar sua conexao)
- Seeds sao especificos por ambiente -- nunca versionar dados reais no repositorio

## Outputs

- Codigo GeneXus para integracao GAM
- Scripts SQL para seeding (efemeros, nao versionados)
- Configuracao de OAuth

## Handoff

- Se precisar de multi-tenancy com GAM, encaminhe para `genexus-multi-tenant`
- Se precisar de menus K2B + GAM, encaminhe para `genexus-k2b-authoring`
- Se precisar de menus WWP + GAM, encaminhe para `genexus-wwp-authoring`
