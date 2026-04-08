---
id: v09-wwp-apis-rest-integracoes
titulo: APIs REST e integracoes
data_referencia: 2026-04-08
snapshot: C:\\KBs\\ExternalProject
escopo: borda de integracao, API object, procedures de suporte e web services
tipo: capitulo
stack_profile: wwp
frameworks:
  - genexus
  - gam
  - workwithplus
fontes_principais:
  - ../../analises/2026-04-08-externalproject-autoria-wwp.md
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
confianca_maxima: confirmado
relacionados:
  - README.md
  - 03-workwiths-de-negocio-e-filtros.md
  - 04-menu-perfil-e-gam-no-stack-wwp.md
  - 06-dynamic-forms-em-cenario-real.md
  - 07-base-objects-notificacoes-e-colaboracao.md
tags:
  - api
  - rest
  - integracao
  - procedure
  - workwithplus
---

# APIs REST e integracoes

## Leitura executiva

`ExternalProject` nao trata integracao como detalhe escondido. A KB tem objetos explicitamente nomeados como `API`, como `FaleConoscoAPI` e `WhatsAppAPI`, alem de procedures e helpers de integracao que orbitam esse contorno.

O ponto de aprendizagem da trilha e separar interface de implementacao. Quando a integracao precisa falar com mundo externo, a borda certa e uma API GeneXus bem declarada, e nao uma tela WWP improvisada.

## Evidencias ExternalProject

- `FaleConoscoAPI` - classe `API`
- `WhatsAppAPI` - classe `API`
- `API_UniversoCondominio_Load` - classe `Procedure`
- `newProspectFaleConcoscoApi` - implementacao de `FaleConoscoAPI`
- `prRetornaPessoaPeloTelefone` - implementacao interna de `WhatsAppAPI`
- `prCriaNovaSolicitacao` - implementacao interna de `WhatsAppAPI`
- `prEnviarArquivos` - implementacao interna de `WhatsAppAPI`
- `prCriaSolicitacaoMensagemApi` - implementacao interna de `WhatsAppAPI`
- `BuscaViaCEP`
- `CheckEnvioEmailCorreio`
- `BoxPrEnviaEMail`
- `AtualizaArquivo`
- `AtualizaSolicitacaoMensagem`

Em `FaleConoscoAPI.xml` e `WhatsAppAPI.xml`, a KB mostra objetos do tipo `API` com procedures e data providers de apoio, o que confirma uma borda de integracao real e nao um apelido casual para qualquer procedure.

## Como ler REST em GeneXus

Um `API` object concentra servicos semanticamente relacionados e mapeia nome externo para implementacao interna. Isso e importante porque permite estabilizar o contrato sem congelar a evolucao do codigo interno.

Para integracoes simples, uma `Procedure` isolada pode ser suficiente. Quando o caso cresce em servicos relacionados, o `API` object passa a ser a embalagem correta, com anotacoes como `RestMethod` e `RestPath` quando necessario.

Em `ExternalProject`, o nome do objeto ja denuncia a intencao de integracao. `FaleConoscoAPI` e `WhatsAppAPI` nao sao telas; sao portas de entrada.

## Receita de autoria

1. Decida se a necessidade e leitura, escrita ou orquestracao.
2. Se houver multiplos servicos relacionados, modele um `API` object.
3. Se o caso for pontual, use `Procedure` e mantenha o contrato pequeno.
4. Separe transformacao de payload da regra de negocio central.
5. Se o endpoint conversa com sistema externo, documente o formato de entrada, saida e autenticacao desde o inicio.

Para a trilha `wwp`, o cuidado extra e nao misturar o papel de API com o de surface visual. API responde integracao; WWP responde experiencia do usuario.

## Leitura cruzada com fontes oficiais

- [API object](https://wiki.genexus.com/commwiki/wiki?46151,Category%3AAPI+object=)
- [API object Syntax](https://wiki.genexus.com/commwiki/wiki?50879,API+object+Syntax=)
- [API object - Update service definition and declaration](https://wiki.genexus.com/commwiki/wiki?49780,API+object+-+Update+service+definition+and+declaration=)
- [WorkWithPlus Documentation Center](https://docs.workwithplus.com/web)

As referencias oficiais reforcam a separacao entre interface da API e sua implementacao interna, exatamente o tipo de separacao que a KB de ExternalProject mostra nos objetos `API` e nas procedures de suporte.

## Riscos e limites

- Nao exponha uma tela WWP como se fosse uma API so para "funcionar".
- Nao transforme um endpoint em deposito de regra visual.
- Nao misture integracao externa com fluxo de filtro ou menu.
- Nao use esta trilha para replicar conceitos de `k2b`; o contorno de integracao aqui e GeneXus/WWP.

## Uso pratico

Use este capitulo quando a tarefa falar de REST, webhook, WhatsApp, email, CEP, arquivo, orquestracao ou endpoint customizado. Se a pergunta for "como a KB fala com fora?", esta e a trilha certa.
