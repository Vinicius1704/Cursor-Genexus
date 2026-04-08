---
id: v07-laboratorios-generic-e-segregacao
titulo: Laboratorios generic e segregacao
data_referencia: 2026-04-08
snapshot: ExternalProject + ExternalProject
escopo: cenarios de laboratorio neutros para praticar autoria sem pattern
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
  - gam
fontes_principais:
  - README.md
  - 01-stack-selector-e-perfis.md
  - 05-validacao-build-e-gxtest.md
confianca_maxima: confirmado
relacionados:
  - README.md
  - 01-stack-selector-e-perfis.md
  - 02-transactions-e-bc.md
  - 03-procedures-e-apis.md
  - 04-data-providers-sdts-e-telas.md
tags:
  - laboratorio
  - generic-gx
  - segregacao
---

# Laboratorios generic e segregacao

## Leitura executiva

Este capitulo e o espaco neutro da academia. Ele serve para praticar autoria GeneXus sem instalar receitas de pattern nem misturar stacks, deixando a decisao final para os volumes especializados.

## Cenarios de laboratorio

1. Monte uma `Transaction` simples com uma `Business Component` e valide a persistencia apenas pela semantica do objeto.
2. Modele uma `Procedure` com `SDT` de entrada e saida e confirme que a orquestracao nao depende de tela ou wizard.
3. Use `Data Provider` para montar uma carga e confirme a separacao entre estrutura e interface.
4. Defina um `SDT` reutilizavel para contrato de entrada e saida.
5. Crie uma `API` simples sobre `Procedure` e documente o contrato antes da tela.
6. Modele uma tela custom sem base table apenas quando houver interacao humana real.
7. Separe explicitamente regra de validacao, persistencia e apresentacao.
8. Encerre o cenario com um checklist de validacao que ainda nao depende de pattern.

## Receita de segregacao

1. Declare o laboratorio como `generic` antes de escrever qualquer objeto.
2. Escolha o tipo de objeto pela necessidade funcional, nao pela camada visual.
3. Se aparecer uma exigencia de pattern, pare e migre a tarefa para v08 ou v09.
4. Mantenha este capitulo livre de caminhos de instalacao e de referencias a stack especifico.

## Riscos e limites

- O laboratorio generic nao autoriza copiar objetos gerados de outra trilha.
- Aprender aqui ajuda na modelagem, mas nao substitui a validacao no stack real.

## Uso pratico

- Use este capitulo quando o problema ainda estiver em aberto.
- Depois que o stack estiver confirmado, siga para a trilha especializada correta.
