---
id: v08-k2b-authoring
titulo: Autoria com K2BTools
data_referencia: 2026-04-11
snapshot: ExternalProject
escopo: patterns, extensao segura e estudos de caso K2B
tipo: capitulo
stack_profile: k2b
frameworks:
  - genexus
  - gam
  - k2btools
fontes_principais:
  - ../../analises/2026-04-07-external-project-kb-inspecao.md
  - ../../analises/2026-04-07-external-project-kb-readonly-dossie.md
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
confianca_maxima: confirmado
relacionados:
  - README.md
  - 02-k2b-menu-e-security.md
  - ../v07-fundamentos-de-autoria/02-transactions-e-bc.md
tags:
  - k2b
  - pattern
  - aries
  - external-project
---

# Autoria com K2BTools

## Leitura executiva

No stack `k2b`, a regra principal e preservar a fronteira entre objeto base, configuracao do pattern e customizacao segura. `ExternalProject` mostra um ambiente hibrido onde `K2BTools` orquestra menu, seguranca e parte da superficie, enquanto objetos de negocio e APIs continuam custom.

## Fatos observaveis

- Tema ativo `AriesCustom`.
- `K2BToolsStatus=Active`.
- Objetos relevantes: `K2BFSG.FastStartGAMMenu`, `K2BListAllMenusInitializations`, `K2BListAllStaticMenus`, `WWPedido`, `prAPIClienteEmpresaCRUD`.

## Inferencias e confianca

- `confirmado`: o stack do `ExternalProject` e `k2b`.
- `sinal forte`: `WWPedido` e correlatos mostram superficie de consulta/export acoplada ao ecossistema do projeto.

## Leitura cruzada com fontes externas

- K2BTools patterns: quando instanciar, regenerar e visualizar preview.
- Entity Services: quando usar como infraestrutura e nao como deposito de regra de negocio.

## Riscos e limites

- Editar artefato gerado como se fosse objeto autoral pode ser perdido na proxima regeneracao.
- Tentar portar recipe `k2b` para `wwp` quebra o contrato do projeto.

## Uso pratico

- Para telas e manutencao de entidade, comece pela transacao e depois verifique a camada de pattern.
- Para estudo de caso, use `WWPedido` como superficie e `prAPIClienteEmpresaCRUD` como contraponto de codigo custom.

## Estudo de caso contextual: popup K2B com upload e tabela Arquivo

O fluxo abaixo foi consolidado a partir de um caso especifico analisado no workspace. Ele e util como referencia, mas nao deve ser promovido automaticamente a regra universal para toda manutencao `k2b`.

No caso analisado em stack `k2b`, quando a manutencao abre em popup e a `Transaction` possui FK para `Arquivo`, o fluxo confirmado foi manter o mesmo `ArquivoId` desde a abertura da tela ate o `Salvar`.

- No caso estudado, `Insert/Update/Delete` nasceram do pattern de `Entity Services`, e nao de patch manual no `Web Layout`.
- Quando a tela dependia de `ArquivoId`, o registro pendente em `Arquivo` foi criado primeiro por `Procedure` e esse mesmo `ArquivoId` foi passado para a `Transaction`.
- No fluxo confirmado, o `FileUpload` completou os dados do mesmo registro pendente de `Arquivo`, sem trocar o `ArquivoId` no meio do processo.
- Nesse vinculo de `ProdutoImagem`, o `ArquivoId` ja existente foi preservado para evitar FK invalida no `Salvar`.
- A limpeza de cancelamento e exclusao permaneceu em `Procedure`, e nao como escrita direta em `Events` da `Transaction`.

## Armadilha real observada

Em `ProdutoImagem`, a validacao da FK de `Arquivo` acontece antes do momento em que varias customizacoes tentam corrigir o dado no ciclo de `Save`. Se o popup foi aberto com um `ArquivoId` e o upload apaga esse registro para criar outro, a `Transaction` pode chegar ao `Salvar` com uma chave que ja nao existe.

- Sintoma tipico: mensagem `Nao existe 'Arquivo'.`
- Causa tipica: o upload cria um novo `ArquivoId` e o popup continua com o `ArquivoId` antigo.
- Correcao confirmada neste caso: preservar o `ArquivoId` do popup e atualizar o mesmo registro de `Arquivo` com os metadados finais do upload.

## Exemplos uteis de leitura

- `wcImagensProdutos` + `prCrudArquivosProdutos`: upload primeiro grava em `Arquivo` e depois usa `ArquivoId` para o vinculo.
- `wcOportunidadeSubirArquivo`: exemplo de `FileUpload.UploadComplete` desacoplado da `Transaction`.
- `ProdutoImagem`: caso em que popup K2B, upload e FK exigem estabilidade do `ArquivoId`.
