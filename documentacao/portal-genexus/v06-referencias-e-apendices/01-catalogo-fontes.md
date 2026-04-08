---
id: portal-genexus-v06-01
titulo: Catalogo de Fontes
data_referencia: 2026-04-07
snapshot: ExternalProject
escopo: catalogo padronizado de fontes e camada de confianca
tipo: apendice
stack_profile: generic
frameworks:
  - genexus
  - gam
  - k2btools
  - workwithplus
fontes_principais:
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
  - "https://wiki.genexus.com/commwiki/wiki?6775,Tools+-+Options+-+Knowledge+Base="
  - "https://wiki.genexus.com/commwiki/wiki?18685,Managing+GAM+Repositories+and+GAM+Applications+in+GX+development+time="
  - "https://wiki.k2btools.com/k2btools/wiki?21267,Creating+application+menus+using+the+GAM+integration+module="
confianca_maxima: confirmado
relacionados:
  - 02-glossario.md
  - 04-heuristicas.md
tags:
  - fontes
  - catalogo
  - oficial
  - comunidade
---

# Catalogo de Fontes

## Leitura executiva

Este catalogo consolida as fontes do portal com a mesma classificacao de camada, compatibilidade e data de consulta. Ele existe para separar base normativa, pratica validada e apoio comunitario sem misturar pesos.

## Camadas de fonte

- `oficial`: documentacao normativa do fornecedor.
- `pratica validada`: material oficial com orientacao de uso e exemplos mais aplicados.
- `comunidade`: casos reais, foruns e respostas pontuais para cenarios especificos.

## GeneXus

| Fonte | URL | Data de consulta | Camada | Compatibilidade | Uso |
| --- | --- | --- | --- | --- | --- |
| Preferences | `https://docs.genexus.com/en/wiki?7109,Category:Preferences` | 2026-04-07 | oficial | GeneXus docs atuais | contextualiza a familia de preferencias da KB, ambientes e geradores |
| Applying property changes | `https://docs.genexus.com/en/wiki?17719,Applying+property+changes` | 2026-04-07 | oficial | GeneXus docs atuais | ajuda a ler alteracoes de configuracao como reflexo de preferencia de design-time |
| Tools - Options - Knowledge Base | `https://wiki.genexus.com/commwiki/wiki?6775,Tools+-+Options+-+Knowledge+Base=` | 2026-04-07 | oficial | GeneXus 18 e anteriores listados | confirma propriedades da KB e alerta sobre objetos internos gerados |
| Enable Integrated Security property | `https://wiki.genexus.com/commwiki/wiki?14706,Enable+Integrated+Security+property=` | 2026-04-07 | oficial | GeneXus 18/17/16 conforme pagina | confirma a ativacao de seguranca integrada e a criacao do data store GAM |
| Integrated Security Level property | `https://docs.genexus.com/en/wiki?15214,Integrated+Security+Level+property` | 2026-04-07 | oficial | GeneXus docs atuais | explica o efeito do nivel de autenticacao/autorizacao na KB |
| Login Object for Web property | `https://wiki.genexus.com/commwiki/wiki?15590,Login+Object+for+Web+property=` | 2026-04-07 | oficial | GeneXus 18/17/16 conforme pagina | explica o objeto de login web chamado automaticamente quando a sessao expira ou nao existe |
| GAM - Getting Started | `https://wiki.genexus.com/commwiki/wiki?19946,GAM+-+Getting+Started=` | 2026-04-07 | pratica validada | GeneXus 18/17/16 conforme pagina | resume o fluxo automatico de autenticacao/autorizacao com GAM ativo |
| Managing GAM Repositories and GAM Applications in GX development time | `https://wiki.genexus.com/commwiki/wiki?18685,Managing+GAM+Repositories+and+GAM+Applications+in+GX+development+time=` | 2026-04-07 | oficial | GeneXus 18/17/16 conforme pagina | explica cenarios de repositorio e aplicacao GAM em desenvolvimento |
| GAM repository management in GeneXus | `https://wiki.genexus.com/commwiki/wiki?15769,GAM+repository+management+in+GeneXus=` | 2026-04-07 | oficial | GeneXus 18/17/16 conforme pagina | ajuda a separar repositorio, aplicacao e configuracao de ambiente |
| GAM - Repository Connections | `https://wiki.genexus.com/commwiki/wiki?16150,GAM+-+Repository+Connections=` | 2026-04-07 | oficial | GeneXus 18/17/16 conforme pagina | esclarece a conexao de repositorio usada pelo GAM |
| GAM - Initialize Metadata option | `https://wiki.genexus.com/commwiki/wiki?16287,GAM+-+Initialize+Metadata+option=` | 2026-04-07 | oficial | GeneXus 18/17/16 conforme pagina | mostra o papel da inicializacao de metadados no ciclo de build |
| GAM - Applications Registration option | `https://wiki.genexus.com/commwiki/wiki?16288,GAM+-+Applications+Registration+option=` | 2026-04-07 | oficial | GeneXus 18/17/16 conforme pagina | mostra que o registro de aplicacoes e uma etapa propria da integracao com GAM |
| GAM - Repository | `https://wiki.genexus.com/commwiki/wiki?17568,GAM+-+Repository=` | 2026-04-07 | oficial | GeneXus 18/17/16 conforme pagina | define a estrutura do repositorio GAM |

## K2BTools

| Fonte | URL | Data de consulta | Camada | Compatibilidade | Uso |
| --- | --- | --- | --- | --- | --- |
| K2BTools patterns | `https://wiki.k2btools.com/k2btools/wiki?21467%2CK2BTools+patterns=` | 2026-04-07 | oficial | K2BTools wiki | separa `K2BEntityServices`, `K2BPrompt` e `K2BMenu` como patterns distintos |
| K2BEntityServices Settings | `https://wiki.k2btools.com/k2btools/wiki?20441%2CK2BEntityServices+Settings=` | 2026-04-07 | oficial | K2BTools wiki | mostra que parte do comportamento de services depende de configuracao central da KB |
| Creating application menus using the GAM integration module | `https://wiki.k2btools.com/k2btools/wiki?21267,Creating+application+menus+using+the+GAM+integration+module=` | 2026-04-07 | pratica validada | K2BTools com integracao GAM | explica menu da aplicacao e a convivencia com GAM |
| How to show the menu in your application | `https://wiki.k2btools.com/k2btools/wiki?20750%2CHow+to+show+the+menu+in+your+application=` | 2026-04-07 | pratica validada | K2BTools wiki | explica a entrada do menu por `K2BGetUserMenu` |
| Creating an Entity Services instance | `https://wiki.k2btools.com/k2btools/wiki?22151%2CCreating+an+Entity+Services+instance=` | 2026-04-07 | pratica validada | K2BTools 16/15/14 conforme pagina | define o padrao de instancia e o aviso para nao editar o gerado a mao |
| Services builder basic concepts | `https://wiki.k2btools.com/k2btools/servlet/wiki?22802%2CServices+builder+basic+concepts=` | 2026-04-07 | pratica validada | K2BTools atual conforme pagina | descreve definicao de servicos e geracao de procedures/SDTs |
| Aries sample applications | `https://wiki.k2btools.com/k2btools/wiki?22496,Aries+sample+applications` | 2026-04-07 | pratica validada | Aries / Design System | referencia visual e de navegacao do design system |

## WorkWithPlus

| Fonte | URL | Data de consulta | Camada | Compatibilidade | Uso |
| --- | --- | --- | --- | --- | --- |
| WorkWithPlus for Web | `https://docs.workwithplus.com/web` | 2026-04-07 | oficial | WWP web atual | mapeia design system wizard, user zones, user code, services layer, security e prompt |
| GAM + WorkWithPlus | `https://docs.workwithplus.com/wiki?60%2CToc%3AGAM+%2B+WorkWithPlus%2C=` | 2026-04-07 | oficial | WWP + GAM | explica protecao de objetos, acoes, links, tabs e atributos via GAM |
| GAM Backend Packaged | `https://docs.workwithplus.com/wiki?4586%2CGAM+Backend+Packaged%2CArticle=` | 2026-04-07 | pratica validada | WorkWithPlus com GeneXus e GAM | explica backend empacotado, limite de customizacao e efeito na compilacao |
| Difference between versions | `https://docs.workwithplus.com/com.wiki.hshowversionsdifferences?2525%2C33%2C34%2C0%2C=` | 2026-04-07 | pratica validada | WorkWithPlus conforme pagina | ajuda a rastrear impacto de design system wizard, templates e customizacoes reaplicadas |

## Comunidade

| Fonte | URL | Data de consulta | Camada | Compatibilidade | Uso |
| --- | --- | --- | --- | --- | --- |
| Sublevel grid preload | `https://stackoverflow.com/questions/59850323/how-to-preload-with-data-a-sublevel-grid-in-genexus` | 2026-04-07 | comunidade | depende da versao e do padrao | serve como referencia contextual, nao como norma |

## Uso pratico

- Antes de citar uma fonte externa, confira neste catalogo em que camada ela entra.
- Se uma conclusao depender apenas de comunidade, marque a leitura como apoio contextual, nao como prova central.

