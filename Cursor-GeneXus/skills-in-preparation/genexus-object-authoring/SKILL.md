---
name: genexus-object-authoring
description: Guia consolidado para autoria de todos os tipos de objeto GeneXus - Transactions, Procedures, APIs, Data Providers, SDTs, Web Panels e Domains.
id: genexus-object-authoring
titulo: GeneXus Object Authoring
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
  - ../genexus-authoring-foundations/SKILL.md
  - ../genexus-xpz-workflow/SKILL.md
  - ../genexus-validation-and-gxtest/SKILL.md
maturidade: operational
tags:
  - genexus
  - generic
  - transaction
  - procedure
  - api
  - data-provider
  - sdt
  - web-panel
  - domain
---

# GeneXus Object Authoring

## Purpose

Fornecer guia consolidado para criacao e modificacao de todos os tipos de objeto GeneXus. Cada secao cobre um tipo de objeto com sua estrutura, partes, regras e padroes comuns.

## When to use

- Ao criar ou modificar qualquer objeto GeneXus (Transaction, Procedure, API, etc.)
- Ao decidir qual tipo de objeto usar para uma necessidade especifica
- Ao entender a estrutura interna de um objeto no XPZ

## Object Type Selection

| Necessidade | Tipo de Objeto |
|------------|----------------|
| CRUD de entidade com tabela | Transaction |
| Logica de negocio / processamento | Procedure |
| API REST | API Object |
| Gerar dados estruturados (JSON/XML) | Data Provider |
| Definir estrutura de dados sem tabela | SDT |
| Tela interativa | Web Panel |
| Enumerated values / tipo customizado | Domain |

## Transaction

Objeto que define uma entidade de banco de dados com CRUD automatico.

### Partes

- **Structure**: definicao de atributos (campos) e niveis (tabelas)
- **Rules**: regras de validacao e comportamento
- **Events**: eventos de interface (Start, Load, AfterInsert, etc.)
- **Layout**: layout visual do formulario

### Business Component (BC)

Quando a propriedade `Business Component = true`, a Transaction pode ser usada programaticamente:

```genexus
&cliente = new()
&cliente.ClienteNome = "Empresa X"
&cliente.ClienteCNPJ = "12345678000100"
&cliente.Save()
If &cliente.Fail()
    &mensagens = &cliente.GetMessages()
EndIf
```

Operacoes BC:
- `new()` -- criar nova instancia
- `.Load(&chave)` -- carregar registro existente
- `.Save()` -- salvar (insert ou update)
- `.Delete()` -- excluir
- `.Fail()` -- verificar se houve erro
- `.GetMessages()` -- obter mensagens de erro

### Rules comuns

```genexus
parm(in:&Chave);                  // parametros
Default(Atributo, valor);          // valor padrao
Error("msg") if condicao;          // validacao
Msg("msg") if condicao;            // aviso
noaccept(Atributo);                // campo somente leitura
serial(AtributoContador, Atributo, 1);  // auto-incremento
```

## Procedure

Objeto para logica de negocio sem interface visual.

### Partes

- **Source**: codigo principal
- **Rules**: regras (principalmente Parm)

### Estrutura tipica

```genexus
// Rules:
parm(in:&paramEntrada, out:&paramSaida);

// Source:
For Each Order Atributo
    Where AtributoFiltro = &paramEntrada
    &paramSaida = AtributoDado
When None
    &paramSaida = ""
EndFor
```

### Propriedade MainProgram

Quando `MainProgram = true`, o Procedure gera um executavel independente. Util para batch jobs e processos agendados.

## API Object

Objeto para expor servicos REST.

### Partes

- **Service Source**: mapeamento de endpoints para Procedures/Data Providers
- **Events**: logica de eventos

### Estrutura

```genexus
// Service Source:
ListaClientes(filters) => prListaClientes
CriarCliente(body) => prCriarCliente
ObterCliente(id) => prObterCliente
```

## Data Provider

Objeto declarativo para gerar saidas estruturadas (JSON, XML, SDTs).

### Partes

- **Source**: definicao declarativa da saida

### Estrutura

```genexus
// Source:
Clientes
{
    Cliente
    where ClienteStatus = DomStatus.Ativo
    {
        ClienteId = ClienteId
        ClienteNome = ClienteNome
        ClienteCNPJ = ClienteCNPJ
    }
}
```

Data Providers sao declarativos -- nao usam For Each explicitamente.

## Structured Data Type (SDT)

Define uma estrutura de dados em memoria (sem tabela no banco).

### Partes

- **Structure**: definicao de membros

### Uso

```genexus
// Definicao (no GeneXus IDE):
SDTCliente
  ClienteId   Numeric(8)
  ClienteNome Character(100)

// Uso em codigo:
&sdt = new()
&sdt.ClienteId = 1
&sdt.ClienteNome = "Teste"
```

SDT Collections:

```genexus
&lista = new()  // SDTCliente Collection
&item = new()
&item.ClienteId = 1
&lista.Add(&item)
```

## Web Panel

Objeto para telas interativas sem CRUD automatico.

### Partes

- **Events**: logica de eventos (Start, Load, Click, etc.)
- **Layout**: layout visual (HTML)
- **Variables**: variaveis locais

### Eventos comuns

```genexus
Event Start
    // inicializacao -- antes de renderizar
EndEvent

Event Load
    // apos carregar dados
EndEvent

Event 'btnSalvar'.Click
    // resposta a acao do usuario
EndEvent

Event Refresh
    // apos refresh da pagina
EndEvent
```

### Web Master Panel (MasterPage)

Tipo especial de Web Panel que serve como template para outros:
- Define header, sidebar, footer compartilhados
- Event Start executa em TODA pagina filha
- Security Level afeta todas as paginas filhas

## Domain

Define tipos customizados ou enumeracoes.

### Estrutura

```genexus
// Enumeracao:
DomStatus
  Ativo = 1
  Inativo = 2
  Bloqueado = 3
```

Uso: `If AtributoStatus = DomStatus.Ativo`

## Primary references

- Leia as referencias do front matter (`fontes_principais`) como ponto de entrada.
- Consulte o portal de documentacao para a estrutura interna de cada tipo de objeto.

## Workflow

1. Identifique a necessidade (CRUD, logica, API, dados estruturados, tela, dominio).
2. Selecione o tipo de objeto correto usando a tabela de selecao.
3. Defina a estrutura de partes (Structure, Source, Events, Rules) conforme o tipo.
4. Escreva o codigo seguindo os padroes documentados para cada parte.
5. Valide regras e Business Component antes de empacotar em XPZ.

## Guardrails

- Transactions criam tabelas -- usar com cuidado em ambientes produtivos
- Business Components requerem `Business Component = true` na Transaction
- Data Providers sao declarativos -- nao misturar com logica imperativa
- Web Panels com Security Level = Authentication requerem GAM
- APIs devem mapear para Procedures/Data Providers existentes

## Outputs

- Objetos GeneXus corretamente estruturados
- Codigo seguindo padroes de cada tipo

## Handoff

- Para detalhes de sintaxe, consulte `genexus-authoring-foundations`
- Para empacotar em XPZ, consulte `genexus-xpz-workflow`
- Para K2B patterns especificos, consulte `genexus-k2b-authoring`
- Para WWP panels, consulte `genexus-wwp-authoring`
