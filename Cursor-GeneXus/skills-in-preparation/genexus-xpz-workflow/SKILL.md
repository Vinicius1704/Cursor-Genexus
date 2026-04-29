---
name: genexus-xpz-workflow
description: Workflow completo para criacao, inspecao, modificacao e validacao de arquivos XPZ GeneXus.
id: genexus-xpz-workflow
titulo: GeneXus XPZ Workflow
stack_profile: generic
skill_type: authoring
kb_scope: xpz
frameworks:
  - genexus
fontes_principais:
  - ../../documentation/genexus-portal/v07-authoring-foundations/README.md
  - ../../documentation/guides/plataforma-de-contratos-do-workspace.md
relacionados:
  - ../genexus-authoring-foundations/SKILL.md
  - ../genexus-validation-and-gxtest/SKILL.md
maturidade: operational
tags:
  - genexus
  - xpz
  - authoring
  - xml
---

# GeneXus XPZ Workflow

## Purpose

Fornecer o workflow completo e regras tecnicas para trabalhar com arquivos XPZ GeneXus -- desde inspecao ate criacao e modificacao programatica.

## When to use

- Ao precisar inspecionar o conteudo de um XPZ existente
- Ao precisar extrair ou substituir codigo fonte dentro de um XPZ
- Ao criar um novo XPZ do zero para importacao no GeneXus
- Ao modificar propriedades ou partes de objetos em um XPZ

## XPZ File Structure

Um XPZ e um arquivo ZIP contendo um XML principal. A estrutura do XML:

```xml
<?xml version="1.0" encoding="utf-8"?>
<ExportFile>
  <KMW>
    <MajorVersion>18</MajorVersion>
    <MinorVersion>0</MinorVersion>
    <Build>14</Build>
  </KMW>
  <Source kb="guid-da-kb" username="usuario" UNCPath="\\servidor\caminho">
    <Version guid="guid-da-versao" name="NomeDaVersao"/>
  </Source>
  <Dependencies>
    <Reference Package="..." Type="Object" Id="guid-tipo">
      <Properties Name="Procedure" PackageName="..."/>
    </Reference>
    <Reference Package="..." Type="Part" Id="guid-part-type">
      <Properties Name="Source" PackageName="..."/>
    </Reference>
  </Dependencies>
  <Objects>
    <Object name="NomeObjeto" type="guid-tipo" guid="guid-objeto" ...>
      <Properties>...</Properties>
      <Part type="guid-part-type">
        <Properties>...</Properties>
        <Variable Name="NomeVar">
          <Properties>
            <Property><Name>DataType</Name><Value>tipo</Value></Property>
          </Properties>
        </Variable>
        <Source><![CDATA[
          // codigo GeneXus aqui
        ]]></Source>
      </Part>
    </Object>
  </Objects>
  <ObjectsIdentityMapping>
    <ObjectIdentity Type="guid-tipo" Name="NomeObjeto">
      <Guid>guid-objeto</Guid>
    </ObjectIdentity>
  </ObjectsIdentityMapping>
</ExportFile>
```

### Header estrutural do XPZ

O header e OBRIGATORIO e deve corresponder a KB de destino. No minimo ele inclui `KMW` e `Source`, e pode trazer tambem `KnowledgeBase`, `Attributes` e `Dependencies`.

Campos e blocos relevantes:
- `MajorVersion`, `MinorVersion`, `Build`: versao do GeneXus
- `kb`: GUID da Knowledge Base
- `username`: usuario que exportou
- `UNCPath`: caminho UNC da KB
- `Version`: GUID e nome da versao
- `KnowledgeBase`: metadados adicionais da KB, quando presentes no export
- `Attributes`: atributos globais do pacote, quando presentes
- `Dependencies`: mapa de tipos de objeto e Part usados no pacote

**Regra critica**: sempre extrair o header estrutural de um XPZ existente da mesma KB. Nunca inventar GUIDs.

### Dependencies

Mapeia GUIDs para nomes legíveis:
- `Type="Object"`: tipos de objeto (Procedure, Web Master Panel, etc.)
- `Type="Part"`: tipos de parte (Source, Events, Layout, Rules, Structure)

### Object Structure

Cada objeto tem:
- Atributos: `name`, `type` (GUID do tipo), `guid`, `fullyQualifiedName`, `lastUpdate`, `user`
- `Properties`: propriedades do objeto (Description, MainProgram, etc.)
- `Part` (multiplas): partes do objeto, cada uma com tipo, variaveis e source

### Variables

Declaradas dentro de cada Part:

```xml
<Variable Name="ClienteGUID">
  <Properties>
    <Property><Name>DataType</Name><Value>Character</Value></Property>
    <Property><Name>Length</Name><Value>40</Value></Property>
  </Properties>
</Variable>
```

**Regra critica**: toda variavel usada no Source DEVE ser declarada no XML. Caso contrario, o GeneXus gera warning `spc0047` e assume `N(10.2)`.

### Source (CDATA)

O codigo fonte vai dentro de `<Source><![CDATA[...]]></Source>`. O CDATA e obrigatorio para preservar caracteres especiais.

## Common Part Type GUIDs

Estes GUIDs sao constantes no GeneXus (nao mudam entre KBs):
- Source: varia por tipo de objeto
- Events: parte de eventos em Web Panels/MasterPages
- Rules: regras de Transactions/Procedures
- Structure: estrutura de Transactions/SDTs
- Layout: layout visual de Web Panels

Os GUIDs exatos devem ser extraidos do `<Dependencies>` de um XPZ de referencia.

## Workflows

### 1. Inspecionar um XPZ

```bash
python utilities/inspect_xpz.py arquivo.xpz
python utilities/inspect_xpz.py arquivo.xpz --show-source --json
```

### 2. Extrair codigo fonte de um objeto

```bash
python utilities/edit_xpz.py extract-source arquivo.xpz NomeObjeto
python utilities/edit_xpz.py extract-source arquivo.xpz NomeObjeto --out fonte.txt
```

### 3. Substituir codigo fonte

```bash
python utilities/edit_xpz.py replace-source arquivo.xpz NomeObjeto --source-file novo_fonte.txt --out saida.xpz
```

### 4. Alterar propriedade

```bash
python utilities/edit_xpz.py set-property arquivo.xpz NomeObjeto Description "Nova descricao" --out saida.xpz
```

### 5. Criar XPZ do zero

```bash
python utilities/compose_xpz.py from-reference referencia.xpz --out novo.xpz
python utilities/compose_xpz.py add-object novo.xpz objeto.xml --out final.xpz
```

### 6. Pipeline completo (snapshot -> plan -> apply -> validate)

```bash
python utilities/genexus_platform.py snapshot entrada.xpz --out snapshot.json
python utilities/genexus_platform.py plan entrada.xpz --request "alterar X" --out plan.json
python utilities/genexus_platform.py apply entrada.xpz --plan-file plan.json --out saida.xpz
python utilities/genexus_platform.py validate entrada.xpz saida.xpz --plan-file plan.json
```

## Common Pitfalls

1. **Header invalido**: "Invalid format, MajorVersion not found" -- extraia o header estrutural completo de um XPZ valido da mesma KB
2. **Variavel nao declarada**: `spc0047` -- adicione `<Variable>` no XML da Part
3. **GUID inventado**: importacao falha silenciosamente -- use GUIDs reais
4. **CDATA ausente**: caracteres especiais no source corrompem o XML
5. **Dependencies incompletas**: GeneXus nao consegue resolver tipos de objeto/part

## Primary references

- Leia as referencias do front matter (`fontes_principais`) como ponto de entrada.
- Consulte o portal de documentacao para estrutura XML de XPZ e GUIDs de referencia.

## Workflow

1. Inspecione o XPZ existente com `inspect_xpz.py` para entender seu conteudo.
2. Extraia o header estrutural completo de um XPZ de referencia da mesma KB.
3. Modifique ou crie codigo fonte respeitando CDATA e declaracao de variaveis.
4. Empacote o XPZ final com os utilitarios de composicao.
5. Valide o XPZ gerado comparando antes/depois com `genexus_platform.py validate`.

## Guardrails

- Nunca inventar GUIDs de KB, versao, tipo de objeto ou tipo de parte
- Sempre usar CDATA para blocos de Source
- Sempre declarar todas as variaveis usadas no source
- Validar XPZ antes de importar usando inspect_xpz.py
- Manter backup do XPZ original antes de modificar

## Outputs

- XPZ valido para importacao no GeneXus
- Relatorio de inspecao de XPZ
- Codigo fonte extraido para edicao

## Handoff

- Se o codigo GeneXus precisar de revisao de sintaxe, consulte `genexus-authoring-foundations`
- Se houver erros de compilacao apos importacao, consulte `genexus-validation-and-gxtest`
- Qualquer XPZ derivado de uma KB de terceiros e efemero
