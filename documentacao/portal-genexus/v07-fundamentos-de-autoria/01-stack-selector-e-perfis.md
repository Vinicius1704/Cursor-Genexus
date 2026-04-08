---
id: v07-stack-selector-e-perfis
titulo: Stack selector e perfis de autoria
data_referencia: 2026-04-08
snapshot: ExternalProject + ExternalProject
escopo: decisao entre generic, k2b e wwp antes de qualquer receita
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
  - gam
  - k2btools
  - workwithplus
fontes_principais:
  - ../README.md
  - ../../analises/2026-04-07-externalproject-erp-kb-inspecao.md
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
confianca_maxima: confirmado
relacionados:
  - README.md
  - 02-transactions-e-bc.md
  - ../v08-trilha-k2btools/README.md
  - ../v09-trilha-workwithplus/README.md
tags:
  - stack-selector
  - generic-gx
  - k2b
  - wwp
---

# Stack selector e perfis

## Leitura executiva

Toda resposta operacional começa decidindo a trilha. O projeto assume tres perfis e recusa qualquer mistura entre `k2b` e `wwp`.

## Fatos observaveis

- `ExternalProject` aponta para `AriesCustom`, `K2BTools Active` e instalacao `Genexus U14 K2B Tools`.
- `ExternalProject` aponta para `WorkWithPlusDS`, superficie extensa `WWPBaseObjects`/`DynamicForms` e instalacao `GeneXus18`.
- Ambas as KBs usam `GAM`, mas isso nao autoriza misturar patterns.

## Inferencias e confianca

- `confirmado`: quando tema, instalacao e objetos de framework apontam para o mesmo stack.
- `sinal forte`: quando o tema ou a superficie de objetos ja bastam para orientar a trilha.
- `desconhecido`: quando a KB nao mostra sinais suficientes e a decisao precisa ficar em `generic`.

## Leitura cruzada com fontes externas

- GeneXus oficial define o objeto e a semantica neutra.
- K2BTools e WorkWithPlus entram apenas quando a KB e a instalacao real confirmam o pattern.
- Comunidade entra como apoio para edge cases, nao para decidir stack.

## Riscos e limites

- Misturar `K2BTools` e `WorkWithPlus` na mesma receita pode levar a customizacao quebrada, geracao inconsistente e interpretacao errada da KB.
- Conteudo `generic` nao substitui a validacao na trilha real.

## Uso pratico

1. Rode `python utilitarios/verificar_perfis_genexus.py --json`.
2. Rode `python utilitarios/catalogar_objetos_autoria.py --kb-dir "<kb_dir>" --stack <perfil>`.
3. Se a KB rejeitar o stack pedido, nao force: troque de trilha ou volte para `generic`.
