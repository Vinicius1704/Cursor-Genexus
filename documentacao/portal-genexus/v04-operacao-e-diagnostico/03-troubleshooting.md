---
id: portal-genexus-v04-03
titulo: Troubleshooting e Sintomas
data_referencia: 2026-04-11
snapshot: ExternalProject
escopo: diagnostico por sintoma e leitura de risco
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
  - gam
  - k2btools
  - workwithplus
fontes_principais:
  - ../../analises/2026-04-07-external-project-kb-inspecao.md
  - ../../analises/2026-04-07-external-project-kb-readonly-dossie.md
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
confianca_maxima: confirmado
relacionados:
  - 01-ponto-de-partida.md
  - 02-matrizes-operacionais.md
tags:
  - troubleshooting
  - sintomas
  - risco
---

# Troubleshooting e Sintomas

## Leitura executiva

Este capitulo organiza sintomas comuns em uma linguagem curta de diagnostico. O objetivo nao e adivinhar a causa raiz, e sim reduzir hipoteses ruins e apontar a proxima verificacao com mais retorno.

## Menu e permissao

- Se o menu aparece misturado entre `custom`, `K2B` e `WWP`, nao conclua erro por si so.
- Primeiro verifique se a ponte `GAM` esta presente e se o menu foi carregado por orquestracao K2B.
- Depois busque o objeto especifico no `nav_objs.xml` e compare com o dossie.

## Gerado ou custom

- Se o objeto tem nome de framework, mas o comportamento ainda parece negocio, trate como hibrido ate prova em contrario.
- Se a navegacao mostra `K2BTools.Comments.*` ou `K2BTools.Notifications.*`, isso e um forte sinal de area de plataforma.
- Se o objeto aparece apenas em export ou nomenclatura, mas nao no index, a confianca cai.

## Quando uma conclusao esta fraca

- quando o sinal vem so de nome
- quando o sinal vem de uma unica pagina ou fonte
- quando o artefato local nao confirma o comportamento
- quando o documento externo fala do padrao, mas nao da instancia local

## Quando vale subir a profundidade

- menu/permissao quebrando
- duvida sobre onde customizar sem perder compatibilidade
- conflito entre XPZ e KB
- objeto de negocio com aparencia de framework

## Como ler sintomas reais

Os sintomas reais abaixo nasceram de casos observados no workspace.
Eles ajudam a orientar a depuracao, mas nao substituem confirmacao no objeto e no fluxo especifico que voce estiver analisando.

## Sintoma real: popup K2B com upload e FK de Arquivo

Quando uma manutencao `k2b` abre em popup e depende de `Arquivo`, um sintoma comum e a tela aceitar o upload visualmente, mas falhar no `Salvar` com erro de chave estrangeira para `Arquivo`.

Leitura segura:

- o problema pode nao estar no componente visual do upload
- o problema pode estar no fato de a tela ter sido aberta com um `ArquivoId` e o backend ter trocado esse `ArquivoId` por outro durante o fluxo

Hipotese prioritária:

- o popup carrega uma FK de `Arquivo`
- o upload apaga o registro pendente e cria um novo
- a `Transaction` continua validando a chave antiga

Proxima verificacao de alto retorno:

1. confirmar se o `Arquivo` e criado antes da abertura do popup
2. confirmar se o `ArquivoId` permanece o mesmo depois do upload
3. confirmar se a limpeza do arquivo ocorre apenas em cancelamento ou exclusao, e nao durante o caminho feliz

## Sintoma real: correcao tardia demais no ciclo da Transaction

Se a tentativa de corrigir o `ArquivoId` acontece tarde demais no ciclo de validacao, a tela pode continuar falhando mesmo que a procedure de upload retorne sucesso.

Sinal de alerta:

- a regra ou evento parece "ajustar" o `ArquivoId`, mas o erro de FK continua aparecendo no `Salvar`

Interpretacao:

- a validacao da FK pode estar ocorrendo antes do ponto onde a customizacao tenta acertar o dado
- em casos como este, a leitura mais forte e arquitetural: abrir a tela ja com o `ArquivoId` correto e estavel

## Saida padrao para um diagnostico bom

1. O que foi confirmado localmente.
2. O que foi inferido com boa confianca.
3. Qual fonte oficial reforca a leitura.
4. O que ainda precisa de verificacao manual.

## Uso pratico

- Use este capitulo quando a pergunta vier como sintoma, estranheza ou risco, e nao como um objeto claramente delimitado.
- Depois volte para as matrizes operacionais ou para o caso guiado que melhor encaixar o problema.

