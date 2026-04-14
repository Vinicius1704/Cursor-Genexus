---
name: genexus-authoring-foundations
description: Regras de sintaxe GeneXus, declaracao de variaveis, padroes de compilacao, estruturas de controle e chamadas entre objetos.
id: genexus-authoring-foundations
titulo: GeneXus Authoring Foundations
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
  - ../genexus-xpz-workflow/SKILL.md
  - ../genexus-validation-and-gxtest/SKILL.md
maturidade: operational
tags:
  - genexus
  - generic
  - syntax
  - authoring
---

# GeneXus Authoring Foundations

## Purpose

Fornecer regras concretas de sintaxe e padroes de autoria para gerar codigo GeneXus correto, evitando erros de compilacao comuns e seguindo convencoes da plataforma.

## When to use

- Ao gerar codigo fonte GeneXus (Procedures, Events, Rules, Conditions)
- Ao criar ou modificar variaveis em objetos GeneXus
- Ao diagnosticar erros de compilacao (spc/src)
- Ao escrever logica de negocio em qualquer tipo de objeto GeneXus

## Variable Declaration

Toda variavel usada no codigo deve ser declarada explicitamente com tipo. Variaveis nao declaradas geram warning `spc0047` e assumem tipo `N(10.2)`, o que pode causar erros silenciosos.

Tipos comuns:
- `Character(N)` ou `VarChar(N)` -- texto
- `Numeric(N.D)` -- numeros com N digitos e D decimais
- `Boolean` -- true/false
- `Date` -- data sem hora
- `DateTime` -- data com hora
- `GUID` -- identificador unico global
- `LongVarChar` -- texto longo (memo)

Convencao de nomes:
- Variaveis sempre com prefixo `&`: `&ClienteGUID`, `&isOk`, `&ret`
- Procedures com prefixo `pr`: `prSetDBInfo`, `prDebug`
- Transacoes sem prefixo especial: `admCliente`, `Produto`
- Web Panels com prefixo `wc` (web component) ou `wp`: `wcImplantacao`

## Control Structures

### For Each (database iteration)

```genexus
For Each Order AtributoOrdenacao
    Where AtributoFiltro = &variavel
    Where AtributoTexto.ToLower() = &texto.ToLower()
    // corpo
When None
    // executado se nenhum registro encontrado
EndFor
```

Regras criticas:
- `Where` NAO usa parenteses em volta da condicao
- `Where` NAO usa dois-pontos
- Cada `Where` e uma clausula separada (nao usar AND entre Wheres)
- `When None` e opcional, mas recomendado para tratamento de "nao encontrado"
- `Order` define a ordenacao e e opcional

### Do Case

```genexus
Do Case
    Case &variavel = valor1
        // acao 1
    Case &variavel = valor2
        // acao 2
    Otherwise
        // acao padrao
EndCase
```

### If / Else

```genexus
If &condicao
    // acao
Else
    // alternativa
EndIf
```

Negacao: `If not &condicao` ou `If &texto.IsEmpty()`

### Do While

```genexus
Do While &condicao
    // corpo
EndDo
```

## Event Handling

Eventos em Web Panels e MasterPages:

```genexus
Event Start
    // executado antes de renderizar -- ideal para inicializacao
EndEvent

Event Load
    // executado apos carregar dados
EndEvent

Event 'NomeBotao'.Click
    // resposta a clique de botao
EndEvent
```

Regras:
- `Event Start` e `Event Load` NAO usam parenteses
- Nomes de eventos de controles usam aspas simples: `Event 'btn'.Click`

## Object Calls

Chamada entre objetos GeneXus:

```genexus
NomeObjeto.Call(&param1, &param2)
```

NAO usar: `Call(NomeObjeto, &param1)` -- isso NAO e sintaxe GeneXus valida.

Para chamar e capturar retorno:

```genexus
NomeObjeto.Call(&paramEntrada, &paramSaida)
```

Para UDP (User Defined Procedure):

```genexus
&resultado = NomeProcedure.Udp(&param1)
```

## String Literals

GeneXus usa `!` antes de strings literais em certos contextos:

```genexus
&WebSession.Get(!"chave")
&WebSession.Set(!"chave", &valor)
GetCookie(!'TenantId')
Setcookie(!'nome', &valor, , &ExpirationDate, , 0)
```

O `!` indica string literal. Em `Setcookie`, as virgulas posicionais sao obrigatorias para parâmetros omitidos.

## Date Functions

```genexus
&data = ymdtod(&ano, &mes, &dia)    // ano, mes, dia -> Date
&agora = Now()                       // DateTime atual
&hoje = Today()                      // Date atual
&data = ctod('01/01/2030')           // string -> Date
```

## WebSession

Armazenamento de dados de sessao do usuario:

```genexus
&WebSession.Set(!"ClienteGUID", &guid)
&valor = &WebSession.Get(!"ClienteGUID")
```

Sempre usar `!` nas chaves. WebSession e por-sessao e nao persiste apos logout.

## Business Components

Para usar uma Transacao como BC (Business Component):

```genexus
&bc = new()
&bc.Atributo1 = &valor
&bc.Save()
If &bc.Fail()
    // tratar erro
EndIf
&bc.Load(&chave)
```

## Subroutines

```genexus
Sub 'NomeSub'
    // corpo
EndSub

// chamada:
Do 'NomeSub'
```

Warning `src0306` aparece se a sub e declarada mas nunca chamada.

## Primary references

- Leia as referencias do front matter (`fontes_principais`) como ponto de entrada.
- Consulte o portal de documentacao e o error database para detalhes adicionais.

## Workflow

1. Identifique o tipo de objeto a ser criado ou modificado.
2. Declare todas as variaveis com tipos explicitos.
3. Escreva o codigo seguindo as regras de sintaxe desta skill.
4. Valide a sintaxe antes de empacotar em XPZ.
5. Consulte o catalogo de erros se houver warnings ou errors.

## Guardrails

- Sempre declarar variaveis com tipo explicito antes de usar
- Nunca assumir tipos implicitos (N(10.2) assumed = bug potencial)
- Verificar case-sensitivity em nomes de objetos para evitar src0246
- Usar `When None` em `For Each` para tratar caso vazio
- Nao usar `Call()` como funcao -- usar `.Call()` como metodo

## Outputs

- Codigo GeneXus sintaticamente correto
- Declaracoes de variaveis completas
- Tratamento de erro explicito

## Handoff

- Se o codigo precisar ser empacotado em XPZ, encaminhe para `genexus-xpz-workflow`
- Se houver erros de compilacao, consulte `genexus-validation-and-gxtest`
