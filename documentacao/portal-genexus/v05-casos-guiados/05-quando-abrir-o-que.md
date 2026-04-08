---
id: portal-genexus-v05-05
titulo: Quando Abrir KB, XPZ ou Docs Oficiais
data_referencia: 2026-04-07
snapshot: ExternalProject
escopo: jornada guiada de decisao de fonte
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
  - gam
  - k2btools
  - workwithplus
fontes_principais:
  - ../../guias/genexus-kb-readonly-playbook.md
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
  - ../../analises/2026-04-07-externalproject-erp-kb-inspecao.md
confianca_maxima: confirmado
relacionados:
  - 01-menu-permissoes.md
  - 04-apis-dadoscarga.md
  - ../v07-fundamentos-de-autoria/README.md
  - ../v08-trilha-k2btools/README.md
  - ../v09-trilha-workwithplus/README.md
tags:
  - fontes
  - decisao
  - leitura
---

# Quando Abrir KB, XPZ ou Docs Oficiais

## Leitura executiva

Este caso guiado encurta a decisao de fonte. Ele existe para evitar abrir camadas demais e para deixar claro quando a KB local, o XPZ ou a documentacao oficial tem prioridade.

## Regras objetivas

- Abra a KB quando a pergunta for sobre configuracao, navegacao, recursos e sinais da instancia local.
- Abra o XPZ quando a pergunta for sobre conteudo exportado ou detalhe de um objeto carregado no pacote.
- Abra a documentacao oficial quando a pergunta for sobre o comportamento esperado do framework.
- Abra o v07 quando a pergunta for sobre criar algo e o stack ainda nao estiver definido.
- Abra o v08 ou v09 quando a pergunta for de autoria e a KB ja tiver confirmado `k2b` ou `wwp`.

## Sinais de escolha

| Se a duvida e... | Comece por... |
| --- | --- |
| tema, security, data stores | KB |
| objeto de dominio dentro do export | XPZ |
| menu, permissao, padrao, geracao | docs oficiais |
| "o que eu posso alterar sem quebrar?" | docs oficiais + KB |
| "como encontrar esse objeto rapido?" | utilitario + KB |

## Regra de fechamento

Se a fonte local e a fonte oficial discordam, nao chute.
Registre o conflito, mostre a confianca e diga o que ainda falta verificar.

## Uso pratico

- Use este capitulo como arbitro de fonte antes de aprofundar uma investigacao longa.
- Quando houver conflito entre fontes, registre a divergencia e a proxima verificacao, nao a conclusao final.

