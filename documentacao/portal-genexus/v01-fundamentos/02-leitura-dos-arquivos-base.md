---
id: v01-leitura-arquivos-base
titulo: Leitura dos arquivos-base da KB
data_referencia: 2026-04-07
snapshot: ExternalProject
escopo: arquivos canonicos para leitura inicial de uma KB GeneXus
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
  - gam
  - k2btools
  - workwithplus
fontes_principais:
  - ../../analises/2026-04-07-external-project-kb-inspecao.md
  - ../../guias/genexus-kb-readonly-playbook.md
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
confianca_maxima: confirmado
relacionados:
  - README.md
  - 01-modelo-de-evidencia.md
tags:
  - model.ini
  - nav_objs
  - iar_objs
  - knowledgebase.connection
---

# Leitura dos arquivos-base

## Leitura executiva

O portal prioriza um pequeno conjunto de arquivos que normalmente dizem mais sobre a KB do que a superficie visual do workspace. Para o `ExternalProject`, a leitura ja mostrou GeneXus 18.0.187794 U14, `Theme=AriesCustom`, `K2BToolsStatus=Active`, data store `GAM` e `UserControls=data001`.

Esses sinais nao dizem tudo sobre o negocio, mas dizem bastante sobre a engenharia da KB e sobre como interpretar o resto do material.

## Arquivos canonicos

### `model.ini`

- Preferencias da KB
- Status de `K2BTools`
- Tema e master page
- Sinais de seguranca integrada
- Recursos e versoes de pacotes

### `knowledgebase.connection`

- Nome do banco
- Instancia de servidor
- Integracao de seguranca
- Caminho do ambiente

### `.gxw`

- Versao do GeneXus
- Nome amigavel do produto
- Versao do snapshot

### `nav_objs.xml`

- Nomes de objetos
- Caminhos de navegacao
- Familia provavel de cada objeto

### `iar_objs.xml`

- Complemento para leitura de objetos e tabelas
- Ajuda a entender relacionamento entre entidades e navegacao

### `UserControls` e `CSSLibraries`

- Indicam extensoes de interface
- Ajudam a mapear a camada visual sem abrir objetos um por um

## Sinais praticos no ExternalProject

- `K2BListAllMenusInitializations` e `K2BListAllStaticMenus` mostram que o menu possui camada de geracao central.
- `K2BFSG.FastStartGAMMenuLoader` reforca a intersecao entre menu, seguranca e K2B.
- `WWPedido`, `ExportWWPedido` e `ReportWWPedido` confirmam a convivencia com WorkWithPlus.
- `K2BTools.Comments.*` e `K2BTools.Notifications.*` indicam areas de colaboracao e notificacao da suite.

## Uso pratico

Ao abrir uma KB desconhecida, leia nessa ordem:

1. `model.ini`
2. `.gxw`
3. `nav_objs.xml`
4. `iar_objs.xml`
5. `knowledgebase.connection`
6. `UserControls` e `CSSLibraries`

Se algum desses itens faltar, registre a lacuna antes de continuar.

