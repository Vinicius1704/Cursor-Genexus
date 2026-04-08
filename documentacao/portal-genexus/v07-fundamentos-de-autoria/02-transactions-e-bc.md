---
id: v07-transactions-e-bc
titulo: Transactions e Business Components
data_referencia: 2026-04-08
snapshot: ExternalProject + ExternalProject
escopo: escolha e uso de Transaction e BC em GeneXus
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
fontes_principais:
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
confianca_maxima: confirmado
relacionados:
  - README.md
  - 03-procedures-e-apis.md
  - ../v08-trilha-k2btools/01-k2b-authoring.md
  - ../v09-trilha-workwithplus/01-wwp-authoring.md
tags:
  - transaction
  - business-component
  - generic-gx
---

# Transactions e Business Components

## Leitura executiva

Use `Transaction` quando a KB precisa definir estrutura persistente e regras ligadas ao dado. Use `Business Component` quando a mesma estrutura precisa ser manipulada por codigo com validacao consistente.

## Receita de criacao

1. Defina a entidade como `Transaction`.
2. Ative `Business Component=True` quando a entidade precisar ser manipulada por `Procedure`, `API` ou carga.
3. Mantenha a modelagem neutra aqui; a camada `k2b` ou `wwp` entra depois, na superficie de tela e pattern.

## Quando usar / quando nao usar

- Use `Transaction` para mestre-detalhe, regras, integridade e persistencia.
- Use `BC` para salvar, validar e expor a transacao por codigo.
- Nao use `BC` como desculpa para esconder regra de negocio em pattern.

## Exemplares reais do ExternalProject e ExternalProject

- `ExternalProject`: `Pessoa` + `Pessoa_BC`, `SolicitacaoServico` + `SolicitacaoServico_BC`.
- `ExternalProject`: superficies de negocio consumidas por `WWPedido` e APIs custom.

## Leitura cruzada com fontes externas

- GeneXus oficial sobre `Business Component variables methods` e `Update`.
- K2B/WWP nao mudam a semantica base do `BC`; mudam a camada de autoria e apresentacao.

## Riscos e limites

- Criar `BC` sem pensar na API de uso costuma espalhar salvamentos pouco previsiveis.
- Em trilhas com pattern, editar o objeto gerado e diferente de editar a transacao base.

## Uso pratico

- Se a pergunta for "entidade e fluxo persistente ou servico/orquestracao?", comece por aqui.
- Se a resposta envolver UI ou pattern, desca depois para v08 ou v09.
