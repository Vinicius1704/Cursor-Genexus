---
name: genexus-multi-tenant
description: Padroes de multi-tenancy em GeneXus - EVENT_BEFORE_CONNECT, WebSession, DBConnection, cookie-based tenant resolution e database-per-tenant.
id: genexus-multi-tenant
titulo: GeneXus Multi-Tenant Patterns
stack_profile: generic
skill_type: authoring
kb_scope: generic
frameworks:
  - genexus
  - gam
fontes_principais:
  - ../../documentation/genexus-portal/v07-authoring-foundations/README.md
  - ../../documentation/guides/plataforma-de-contratos-do-workspace.md
relacionados:
  - ../genexus-gam-integration/SKILL.md
  - ../genexus-k2b-authoring/SKILL.md
  - ../genexus-authoring-foundations/SKILL.md
maturidade: operational
tags:
  - genexus
  - multi-tenant
  - database-per-tenant
  - event-before-connect
  - websession
  - dbconnection
---

# GeneXus Multi-Tenant Patterns

## Purpose

Documentar padroes comprovados para implementar multi-tenancy em aplicacoes GeneXus, usando database-per-tenant com conexao dinamica via EVENT_BEFORE_CONNECT.

## When to use

- Ao projetar ou modificar uma arquitetura multi-tenant em GeneXus
- Ao implementar troca dinamica de banco de dados por tenant
- Ao integrar resolucao de tenant com GAM
- Ao diagnosticar problemas de conexao dinamica

## Architecture: Database-per-Tenant

Cada tenant (cliente) tem seu proprio banco de dados. A aplicacao GeneXus troca dinamicamente a conexao com base no tenant autenticado.

```
                    +-------------------+
                    |   GAM Database    |  <- Centralizado, todos os tenants
                    |  (gam.gamuser,    |
                    |   gam.gamuseratt) |
                    +-------------------+
                             |
                    +-------------------+
                    |   Admin Database  |  <- Tabela de tenants (admCliente)
                    | (admCliente com   |
                    |  conexao por DB)  |
                    +-------------------+
                        /    |    \
              +--------+  +--------+  +--------+
              |Tenant A|  |Tenant B|  |Tenant C|  <- Um banco por tenant
              | DB_001 |  | DB_002 |  | DB_003 |
              +--------+  +--------+  +--------+
```

## Core Components

### 1. EVENT_BEFORE_CONNECT / Before Connect

Propriedade de Procedure que e chamada automaticamente pelo runtime GeneXus ANTES de cada conexao ao banco. O Procedure recebe um objeto `DBConnection` e pode alterar credenciais dinamicamente.

Procedure configurado como EVENT_BEFORE_CONNECT:

```genexus
// Rules:
parm(inout:&dbconn);

// Source:
Do Case
    Case &dbconn.DatastoreName = !"Default"
        &ClienteServidor      = &WebSession.Get(!"ClienteServidor")
        &ClienteBancoServidor = &WebSession.Get(!"ClienteBancoServidor")
        &ClienteUsuarioBanco  = &WebSession.Get(!"ClienteUsuarioBanco")
        &ClienteSenhaBanco    = &WebSession.Get(!"ClienteSenhaBanco")
        If not &ClienteServidor.IsEmpty()
            &dbconn.ConnectionData = !"DATABASE=" + &ClienteBancoServidor.Trim() + !";SERVER=" + &ClienteServidor.Trim()
            &dbconn.UserName       = &ClienteUsuarioBanco.Trim()
            &dbconn.UserPassword   = &ClienteSenhaBanco.Trim()
        EndIf
    Case &dbconn.DatastoreName = !"GAM"
        // Em GAM centralizado, nao alterar.
        // Em GAM por tenant, alterar somente a partir de WebSession ja resolvida.
    Case &dbconn.DatastoreName = !"Administracao"
        // NAO alterar -- Admin tambem e centralizado
EndCase
```

Pontos criticos:
- O `Do Case` DEVE tratar explicitamente os Data Stores GAM e Administracao
- Se WebSession esta vazia, a conexao padrao e usada (banco padrao)
- `&dbconn` e do tipo `DBConnection` (built-in do GeneXus)
- O parametro e `inout` -- a alteracao persiste para aquela conexao
- O Procedure de Before Connect deve ser leve: ler valores ja resolvidos em
  `WebSession` e ajustar `DBConnection`. Resolucao de tenant, consultas
  administrativas e chamadas GAM devem ocorrer antes do Before Connect.
- Se a arquitetura usa GAM centralizado, o Data Store GAM deve permanecer fixo.
  Se a arquitetura usa GAM por tenant, o Data Store GAM pode ser roteado, mas
  somente com contrato carregado antes do login e gravado em `WebSession`.

### 2. WebSession (Storage de Credenciais)

WebSession armazena as credenciais do tenant na sessao do usuario:

```genexus
// Popular WebSession com dados do tenant:
&WebSession.Set(!"ClienteGUID", &guid)
&WebSession.Set(!"ClienteServidor", &servidor)
&WebSession.Set(!"ClienteBancoServidor", &banco)
&WebSession.Set(!"ClienteUsuarioBanco", &usuario)
&WebSession.Set(!"ClienteSenhaBanco", &senha)

// Ler de volta:
&servidor = &WebSession.Get(!"ClienteServidor")
```

WebSession e por-sessao e desaparece apos logout/timeout.

### 3. Procedure de Setup (prSetDBInfo)

Procedure que consulta a tabela administrativa de tenants e popula a WebSession:

```genexus
// Rules:
parm(in:&ClienteGUID, out:&isOk);

// Source:
&isOk = false
For Each admCliente
    Where AdmClienteIdentificador.ToLower() = &ClienteGUID.ToLower()
    If AdmClienteStatus = DomAtivoUsuario.Ativo
        &WebSession.Set(!"ClienteServidor", AdmClienteSistemaBancoServidor)
        &WebSession.Set(!"ClienteBancoServidor", AdmClienteBancoServidor)
        &WebSession.Set(!"ClienteUsuarioBanco", AdmClienteUsuarioBanco)
        &WebSession.Set(!"ClienteSenhaBanco", AdmClienteSenhaBanco)
        &isOk = true
    Else
        &isOk = false
    EndIf
When None
    &WebSession.Set(!"ClienteGUID", !"")
    &isOk = false
EndFor
```

### 4. Resolucao de Tenant via GAM

Apos login, o tenant e resolvido a partir do atributo customizado do usuario GAM:

```genexus
// Verificar cookie primeiro
&ClienteGUID = GetCookie(!'TenantCookie')

If &ClienteGUID.IsEmpty()
    &GAMUser = GAMUser.Get()
    If not &GAMUser.GUID.IsEmpty()
        &GAMUserAttribute = &GAMUser.GetAttribute(!"TenantGUID", &GAMErrors)
        If &GAMErrors.Count = 0
            &ClienteGUID = &GAMUserAttribute.Value
            If not &ClienteGUID.IsEmpty()
                &ExpirationDate = ymdtod(3000, 12, 31)
                &ret = Setcookie(!'TenantCookie', &ClienteGUID, , &ExpirationDate, , 0)
            EndIf
        EndIf
    EndIf
EndIf

If not &ClienteGUID.IsEmpty()
    If &WebSession.Get(!"ClienteServidor").IsEmpty()
        prSetDBInfo.Call(&ClienteGUID, &isOk)
    Else
        &isOk = true
    EndIf
EndIf
```

### 5. MasterPage Integration

A resolucao de tenant deve ser chamada na MasterPage principal (Event Start), apos obter o usuario GAM:

```genexus
Event Start
    &User = GAMUser.Get()
    &UsuarioGUID = &User.GUID
    prSetupTenant.Call(&isOkTenant)
    // ... resto da logica da MasterPage
EndEvent
```

## Login Flow (Universal Link)

Fluxo para acesso sem GUID na URL (link universal):

```
1. Usuario acessa URL base (sem GUID)
2. WebMasterPageLogin.Event Start executa
3. Se nao tem cookie/GUID -> mostra login generico
4. Usuario faz login via GAM
5. GAM autentica e redireciona para pagina principal
6. K2BT_MasterPage.Event Start executa
7. prSetupTenant resolve tenant via GAM UserAtt
8. EVENT_BEFORE_CONNECT troca conexao para banco do tenant
9. Aplicacao funciona no banco correto
```

## Common Pitfalls

1. **ERR_TOO_MANY_REDIRECTS**: MasterPage de login redireciona incondicionalmente quando nao tem GUID. Solucao: mostrar login generico sem redirect.
2. **WebSession vazia apos re-login**: SESSION expirou. EVENT_BEFORE_CONNECT usa conexao padrao. Solucao: prSetupTenant verifica e re-popula.
3. **GAM Data Store trocado sem contrato**: EVENT_BEFORE_CONNECT alterou conexao do GAM a partir de consulta tardia ou estado vazio. Solucao: em GAM centralizado, manter `Case &dbconn.DatastoreName = !"GAM"` sem alteracao; em GAM por tenant, usar apenas valores ja resolvidos em `WebSession`.
4. **Cookie com GUID errado**: usuario mudou de tenant. Solucao: limpar cookie no logout.
5. **GAM clonado entre tenants**: `CREATE DATABASE ... TEMPLATE` copia tabelas
   GAM. GAM clonado e estado inseguro. Novo provisioning deve falhar fechado se
   o modelo for template com schema gam; use modelo sem GAM ou `template0` com
   restauracao controlada do schema publico e inicializacao GAM fresca.
6. **Rota de usuario ausente**: se a arquitetura usa `UsuarioTenant` para
   roteamento de login, o cadastro de usuario deve exigir tenant explicito e
   persistir a rota antes da validacao final que depende desse vinculo.

## PostgreSQL Tenant Provisioning Workflow

1. Fazer backup ou snapshot antes de qualquer mudanca.
2. Antes de `CREATE DATABASE ... TEMPLATE`, validar que o modelo nao possui
   schema/tabelas `gam`. Qualquer template com schema gam deve abortar a
   operacao antes da criacao do banco.
3. Criar o banco tenant a partir de modelo sem GAM ou `template0`, restaurando
   apenas o que for parte da aplicacao publica.
4. Inicializar GAM fresco por mecanismo oficial da plataforma usada pela KB:
   criar `schema gam`, aplicar o `ReorganizationScript.txt` da plataforma,
   executar `GAMDeployTool -initialize` para metadados base e importar o pacote
   da aplicacao com `GAMDeployTool -import -new_rep_create true -imp_users false`.
   O pacote deve conter aplicacao/roles/permissoes, nunca usuarios reais.
5. Criar o administrador inicial do tenant no proprio fluxo oficial de
   inicializacao/importacao do novo repositorio, usando senha provisoria nova.
   Nao chamar API de troca de repositorio contra o GAM central para criar esse
   usuario no banco tenant.
6. Para bancos legados ja clonados com GAM, executar reconciliacao em modo
   auditavel:
   - identificar exatamente um repositorio de aplicacao diferente de
     `GAM-Manager`;
   - gerar novo repository identity (`repguid`, `repname`, `repnamespace`);
   - gerar nova connection key (`repositoryconnection.repconkey` e
     `sysconnectionconfig.sysconncfgkey`);
   - usar PreserveUsers quando houver usuarios reais a manter;
   - remover apenas dados volateis quando preservando usuarios: `gam.session`,
     `gam.sessionlog`, `gam.sessionhistory`, `gam.oauthgrantuserapp`,
     `gam.appauthreq` e `gam.logintmp`;
   - falhar fechado quando houver ambiguidade.
7. Fazer dry-run/auditoria e guardar evidencias temporarias antes de aplicar
   scripts em bancos existentes.
8. Validar que o cadastro administrativo aponta para o GUID/namespace real do
   tenant.

## Primary references

- Leia as referencias do front matter (`fontes_principais`) como ponto de entrada.
- Consulte o portal de documentacao para padroes de EVENT_BEFORE_CONNECT e database-per-tenant.

## Workflow

1. Configure o Procedure EVENT_BEFORE_CONNECT protegendo Data Stores GAM e Administracao.
2. Implemente `prSetDBInfo` para consultar a tabela de tenants e popular WebSession.
3. Resolva o tenant apos login via GAM UserAtt ou cookie existente.
4. Integre a resolucao de tenant na MasterPage principal (Event Start).
5. Teste com multiplos tenants em paralelo para confirmar isolamento de dados.

## Guardrails

- NUNCA alterar conexao de Data Store dentro do EVENT_BEFORE_CONNECT a partir
  de consultas ou chamadas GAM; use apenas WebSession ja carregada
- Em GAM centralizado, NUNCA alterar a conexao do Data Store GAM; em GAM por
  tenant, altere-a somente a partir do contrato resolvido antes do login
- NUNCA consultar banco, For Each, Business Component ou GAM dentro do Before Connect
- NUNCA criar tenant com `CREATE DATABASE ... TEMPLATE` quando o modelo possui
  schema/tabelas `gam`
- Sempre verificar se WebSession esta vazia antes de confiar nela
- Cookies de tenant devem ter expiracao longa mas ser limpos no logout
- Seeds de GAM UserAtt sao por-ambiente, nunca versionar
- Testar com multiplos tenants em paralelo para verificar isolamento
- Scripts de reconciliacao devem iniciar em dry-run, preservar `GAM-Manager` e
  exigir decisao explicita entre PreserveUsers e purga legado

## Outputs

- Procedure EVENT_BEFORE_CONNECT configurado
- Procedure de setup de tenant (prSetDBInfo)
- Procedure de resolucao de tenant (prSetupTenant)
- Integracao com MasterPage

## Handoff

- Para detalhes da API GAM, consulte `genexus-gam-integration`
- Para MasterPages K2B, consulte `genexus-k2b-authoring`
- Para empacotar em XPZ, consulte `genexus-xpz-workflow`
