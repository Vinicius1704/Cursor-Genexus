---
id: v09-wwp-base-objects-notificacoes-colaboracao
titulo: Base objects, notificacoes e colaboracao
data_referencia: 2026-04-08
snapshot: C:\\KBs\\ExternalProject
escopo: notificacoes, discussions, subscriptions, mail, sms e contexto WWP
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
  - 04-menu-perfil-e-gam-no-stack-wwp.md
  - 05-apis-rest-e-integracoes.md
  - 06-dynamic-forms-em-cenario-real.md
tags:
  - notifications
  - discussions
  - subscriptions
  - mail
  - collaboration
---

# Base objects, notificacoes e colaboracao

## Leitura executiva

A camada de colaboracao de `ExternalProject` e robusta. Ela mistura notificacao web, discussao encadeada, subscriptions, email, SMS e objetos de contexto de `WWPBaseObjects`, tudo com nomes muito explicitos.

Esse capitulo serve para ler o ecossistema como um sistema unico de colaboracao e alerta. O usuario nao recebe apenas mensagem; ele recebe contexto, visualizacao, opt-in e historico.

## Evidencias ExternalProject

- `WWPBaseObjects.Notifications.Common.WWP_NotificationDefinition`
- `WWPBaseObjects.Notifications.Common.WWP_NotificationDefinition_BC`
- `WWPBaseObjects.Notifications.Common.WWP_Notification`
- `WWPBaseObjects.Notifications.Common.WWP_Notification_BC`
- `WWPBaseObjects.Notifications.Web.WWP_WebNotification`
- `WWPBaseObjects.Notifications.Web.WWP_WebNotification_BC`
- `WWPBaseObjects.Notifications.Web.WWP_WebClient`
- `WWPBaseObjects.Notifications.Web.WWP_WebClient_BC`
- `WWPBaseObjects.Notifications.Common.WWP_SendPendingNotifications`
- `WWPBaseObjects.Notifications.Common.WWP_ChangeNotificationStatus`
- `WWPBaseObjects.Notifications.Common.WWP_VisualizeNotification`
- `WWPBaseObjects.Notifications.Common.WWP_VisualizeAllNotifications`
- `WWPBaseObjects.Notifications.Web.WWP_RegisterWebClient`
- `WWPBaseObjects.Notifications.Web.WWP_IsReceivedWebNotification`
- `WWPBaseObjects.Notifications.Web.WWP_SetWebNotificationReceived`
- `WWPBaseObjects.Notifications.Web.WWP_UpdateWebNotificationStatus`
- `WWPBaseObjects.Discussions.WWP_DiscussionsWC`
- `WWPBaseObjects.Discussions.WWP_DiscussionsOneThreadWC`
- `WWPBaseObjects.Discussions.WWP_DiscussionsOneThreadCollapsedWC`
- `WWPBaseObjects.Discussions.WWP_CreateAndNotifyDiscussionMessage`
- `WWPBaseObjects.Discussions.WWP_GetUsersForDiscussionMentions`
- `WWPBaseObjects.Discussions.WWP_SubscribeLoggedUserToDiscussion`
- `WWPBaseObjects.Discussions.WWP_SubscribeMentionedUsersToDiscussion`
- `WWPBaseObjects.Subscriptions.WWP_SubscriptionsSettings`
- `WWPBaseObjects.Subscriptions.WWP_SubscriptionsSettingsByRole`
- `WWPBaseObjects.Subscriptions.WWP_SubscriptionsSettingsByRoleWC`
- `WWPBaseObjects.Subscriptions.WWP_SubscriptionsSettingsWC`
- `WWPBaseObjects.Subscriptions.WWP_SubscriptionsPanel`
- `WWPBaseObjects.Subscriptions.WWP_Subscription`
- `WWPBaseObjects.Subscriptions.WWP_UserUpdateSubscription`
- `WWPBaseObjects.Subscriptions.WWP_UserSetSubscription`
- `WWPBaseObjects.Subscriptions.WWP_RoleUpdateSubscription`
- `WWPBaseObjects.Subscriptions.WWP_CheckUserIsNotUnsubscribed`
- `WWPBaseObjects.Mail.WWP_MailTemplate`
- `WWPBaseObjects.Mail.WWP_MailTemplate_BC`
- `WWPBaseObjects.Mail.WWP_Mail`
- `WWPBaseObjects.Mail.WWP_Mail_BC`
- `WWPBaseObjects.Mail.WWP_SendMail`
- `WWPBaseObjects.Mail.WWP_UpdateMailStatus`
- `WWPBaseObjects.SMS.WWP_SMS`
- `WWPBaseObjects.SMS.WWP_SMS_BC`
- `WWPBaseObjects.SMS.WWP_SendSMS`
- `WWPBaseObjects.LoadWWPContext`
- `WWPBaseObjects.SetWWPContext`
- `WWPBaseObjects.WWP_Logger`

Essa lista deixa claro que `ExternalProject` usa o pacote WWP como infraestrutura de colaboracao e nao como enfeite de tela.

## Como ler a stack

`WWP_NotificationDefinition` e o catalogo do que pode ser disparado. `WWP_WebClient` e a representacao do cliente web. `WWP_WebNotification` e o objeto efetivo da entrega.

`WWP_Discussions*` cobre as telas de discussao e o fluxo de mensagens com mencao. `WWP_Subscriptions*` controla opt-in e preferencia por role ou usuario.

`WWP_Mail*` e `WWP_SMS*` so fazem sentido como canais de entrega, nunca como regua principal de negocio. O negocio vive em outro lugar; aqui mora o transporte e a experiencia de notificacao.

`LoadWWPContext`, `SetWWPContext` e `WWP_Logger` fecham o ciclo operacional para que a colaboracao nao fique sem contexto nem sem trilha de diagnostico.

## Receita de autoria

1. Defina a notificacao ou a discussao como um evento de negocio.
2. Selecione o canal de entrega correto: web, email, SMS ou discussoes.
3. Modele a configuracao separadamente da emissao.
4. Respeite `subscriptions` para nao enviar mensagem a quem nao quer receber.
5. Registre contexto e log quando a entrega ou a visualizacao importarem para auditoria.

O ganho da trilha WWP e justamente esse: o desenvolvedor nao precisa reinventar colaboracao, so encaixar o evento no ecossistema certo.

## Leitura cruzada com fontes oficiais

- [WorkWithPlus for Web - Toc](https://docs.workwithplus.com/web)
- [WorkWithPlus Documentation Center](https://docs.workwithplus.com/servlet/com.wiki.wwpbaseobjects.home)
- [Single Sign On in applications using GAM](https://wiki.genexus.com/commwiki/wiki?25385,Single+Sign+On+in+applications+using+GAM=)

As fontes oficiais do WorkWithPlus mostram notificacoes e discussions como modulos de primeira classe. A doc de GAM reforca que o contexto de autenticacao e sessao continua sendo base para qualquer camada colaborativa.

## Riscos e limites

- Nao use notificacao como substituto de fluxo de negocio.
- Nao empurre discussao para objetos de menu ou de seguranca.
- Nao trate subscription como opcao cosmetica.
- Nao misture a colaboracao WWP com objetos de `k2b`.

## Uso pratico

Use este capitulo quando a tarefa falar de notificar usuario, registrar client web, acompanhar mensagem, mencionar alguem, disparar e-mail, SMS ou entender por que um alerta apareceu. Se a pergunta for "como a KB conversa com o usuario e com o time?", esta e a pagina de partida.
