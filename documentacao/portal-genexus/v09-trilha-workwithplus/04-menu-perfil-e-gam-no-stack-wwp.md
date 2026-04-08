---
id: v09-wwp-menu-perfil-gam
titulo: Menu, perfil e GAM no stack WWP
data_referencia: 2026-04-08
snapshot: C:\\KBs\\ExternalProject
escopo: menu dinamico, perfil de usuario, roles e seguranca GAM em WWP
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
  - 01-wwp-authoring.md
  - 02-wwp-prompts-e-dynamic-forms.md
  - 03-workwiths-de-negocio-e-filtros.md
  - 07-base-objects-notificacoes-e-colaboracao.md
tags:
  - gam
  - menu
  - seguranca
  - perfil
  - workwithplus
---

# Menu, perfil e GAM no stack WWP

## Leitura executiva

Neste stack, menu nao e um bloco estatico. Em `ExternalProject`, a navegacao nasce do acoplamento entre `WorkWithPlusMasterPage`, `LoadMenu_GAMMenu` e os objetos `GAMWW*`, o que significa que a experiencia do usuario e montada a partir de roles, permissao e contexto.

O aprendizado principal e simples: em `wwp`, menu e seguranca fazem parte da mesma conversa. A master page consulta o contexto, o GAM filtra o que o usuario pode ver e o WorkWithPlus entrega a moldura visual e funcional.

## Evidencias ExternalProject

- `WWPBaseObjects.WorkWithPlusMasterPage`
- `WWPBaseObjects.WorkWithPlusMasterPageEmpty`
- `WWPBaseObjects.WorkWithPlusMasterPagePrompt`
- `WWPBaseObjects.LoadMenu_GAMMenu`
- `WWPBaseObjects.WWPGetRoleName`
- `WWPBaseObjects.WWP_GetLoggedUserRoles`
- `WWPBaseObjects.LoadWWPContext`
- `WWPBaseObjects.SetWWPContext`
- `GAMWWUsers`
- `GAMWWRoles`
- `GAMWWUserPermissions`
- `GAMWWRolePermissions`
- `GAMWWAppMenus`
- `GAMWWAppMenuOptions`
- `GAMWWAppPermissions`

Esses objetos aparecem no `nav_objs.xml` de `ExternalProject` e mostram uma superficie de seguranca muito mais rica do que um simples menu fixo.

## Como o fluxo funciona

`LoadWWPContext` e `SetWWPContext` ajudam a carregar o contexto do usuario, enquanto `WWP_GetLoggedUserRoles` e `WWPGetRoleName` permitem interpretar o perfil logado.

`LoadMenu_GAMMenu` pega o menu definido no GAM e monta a navegacao de acordo com as permissoes do usuario. O par `GAMWWAppMenus` e `GAMWWAppMenuOptions` mostra que o menu existe como estrutura administrativa propria, nao como uma lista hardcoded.

`WorkWithPlusMasterPage` e a moldura de renderizacao. Ela e quem encaixa prompt, topo, menu e areas auxiliares sem quebrar a semantica do stack.

## Receita de autoria

1. Defina primeiro a aplicacao GAM e os roles que realmente precisam existir.
2. Modele os menus e opcoes em `GAMWWAppMenus` e `GAMWWAppMenuOptions`.
3. Confirme que a master page WWP esta assumindo o fluxo de renderizacao.
4. Use `LoadMenu_GAMMenu` para montar a navegacao no runtime.
5. So depois valide se o usuario final precisa ver mais ou menos opcoes por perfil.

Essa ordem importa. Se a tarefa comecar pelo layout e deixar o perfil para depois, o resultado tende a ficar fragil e dificil de manter.

## Leitura cruzada com fontes oficiais

- [HowTo: Define a Menu using GAM](https://wiki.genexus.com/commwiki/wiki?29681,HowTo%3A+Define+a+Menu+using+GAM=)
- [GAM - Applications Registration option](https://wiki.genexus.com/commwiki/wiki?16288,GAM+-+Applications+Registration+option=)
- [Single Sign On in applications using GAM](https://wiki.genexus.com/commwiki/wiki?25385,Single+Sign+On+in+applications+using+GAM=)
- [WorkWithPlus Documentation Center](https://docs.workwithplus.com/web)

As fontes oficiais deixam explicito que o menu pode ser definido em runtime, que o registro de aplicacoes GAM pode ser forcado no rebuild e que SSO depende do uso consistente de GAM entre as aplicacoes.

## Riscos e limites

- Nao transforme menu em copia visual de receita `k2b`.
- Nao trate `GAMWWAppMenus` como se fosse um simples cadastro local sem impacto no runtime.
- Nao use a master page para esconder falhas de permissao.
- Nao misture esta trilha com estruturas `Aries` ou `K2BFSG`.

## Uso pratico

Use este capitulo quando a tarefa falar de perfil, permissao, menu dinamico, page shell, role ou autenticacao integrada. Se a duvida for "quem ve o que", esta e a pagina certa da trilha.
