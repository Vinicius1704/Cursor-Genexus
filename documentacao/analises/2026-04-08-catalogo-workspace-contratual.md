# Catalogo do workspace: all

- Registros: `69`
- Portal: `48`
- Skills: `18`
- Matrizes: `3`

## Maturidade das skills

- `seed`: estrutura minima valida com metadata e secoes obrigatorias (`0` skills)
- `operational`: referencias, workflow, guardrails e outputs completos para uso recorrente (`11` skills)
- `audited`: coberta por validacao estrutural automatica e consumida pelos exportadores sem excecao (`7` skills)

## Stack `generic`

- `portal` | `portal-genexus-readonly` | Portal Enciclopedico Read-Only para GeneXus, GAM, K2BTools e WorkWithPlus
- `portal` | `v01-modelo-de-evidencia` | Modelo de evidencia para estudo read-only da KB
- `portal` | `v01-leitura-arquivos-base` | Leitura dos arquivos-base da KB
- `portal` | `v01-fundamentos-readonly` | Fundamentos de leitura read-only da KB GeneXus
- `portal` | `v02-perfil-geral-externalproject-erp` | Perfil geral do ExternalProject
- `portal` | `v02-menu-seguranca-gam` | Menu, seguranca e GAM no ExternalProject
- `portal` | `v02-hotspots-familias` | Hotspots e familias funcionais do ExternalProject
- `portal` | `v02-atlas-externalproject-erp` | Atlas do ExternalProject em modo read-only
- `portal` | `v03-genexus-gam` | GeneXus e GAM como base de leitura do portal
- `portal` | `v03-k2btools-aries` | K2BTools e Aries no ExternalProject
- `portal` | `v03-workwithplus` | WorkWithPlus no ExternalProject
- `portal` | `v03-gerado-vs-customizado` | Gerado vs customizado no ExternalProject
- `portal` | `v03-frameworks-e-padroes` | GeneXus, GAM, K2BTools e WorkWithPlus como padroes de leitura
- `portal` | `portal-genexus-v04-01` | Ponto de Partida para Leitura Operacional
- `portal` | `portal-genexus-v04-02` | Matrizes Operacionais
- `portal` | `portal-genexus-v04-03` | Troubleshooting e Sintomas
- `portal` | `portal-genexus-v04` | Operacao e Diagnostico
- `portal` | `portal-genexus-v05-01` | Menu e Permissoes
- `portal` | `portal-genexus-v05-02` | Classificacao de Objeto
- `portal` | `portal-genexus-v05-03` | Customizacao Sem Quebrar Pattern
- `portal` | `portal-genexus-v05-04` | APIs e GenericLoadRoutine
- `portal` | `portal-genexus-v05-05` | Quando Abrir KB, XPZ ou Docs Oficiais
- `portal` | `portal-genexus-v05` | Casos Guiados
- `portal` | `portal-genexus-v06-01` | Catalogo de Fontes
- `portal` | `portal-genexus-v06-02` | Glossario
- `portal` | `portal-genexus-v06-03` | FAQ
- `portal` | `portal-genexus-v06-04` | Heuristicas e Tabelas Rapidas
- `portal` | `portal-genexus-v06` | Referencias e Apendices
- `portal` | `v07-stack-selector-e-perfis` | Stack selector e perfis de autoria
- `portal` | `v07-transactions-e-bc` | Transactions e Business Components
- `portal` | `v07-procedures-e-apis` | Procedures e APIs
- `portal` | `v07-data-providers-sdts-e-telas` | Data Providers, SDTs e telas
- `portal` | `v07-validacao-build-e-gxtest` | Validacao, build e GXtest
- `portal` | `v07-laboratorios-generic-e-segregacao` | Laboratorios generic e segregacao
- `portal` | `v07-fundamentos-de-autoria` | Fundamentos de Autoria GeneXus
- `skill` | `genexus-authoring-foundations` | GeneXus Authoring Foundations
Handoff: genexus-stack-selector, genexus-transaction-and-bc, genexus-procedure-and-api, genexus-validation-and-gxtest
- `skill` | `genexus-data-provider-and-sdt` | GeneXus Data Provider and SDT
Handoff: genexus-authoring-foundations, genexus-screen-authoring, genexus-xpz-dadoscarga
- `skill` | `genexus-framework-triage` | GeneXus Framework Triage
Handoff: genexus-kb-readonly, genexus-menu-security, genexus-stack-selector
- `skill` | `genexus-kb-readonly` | GeneXus KB Read-Only Analysis
Handoff: genexus-framework-triage, genexus-menu-security, externalproject-erp-kb-adapter, externalproject-kb-adapter
- `skill` | `genexus-procedure-and-api` | GeneXus Procedure and API
Handoff: genexus-authoring-foundations, genexus-transaction-and-bc, genexus-validation-and-gxtest
- `skill` | `genexus-screen-authoring` | GeneXus Screen Authoring
Handoff: genexus-stack-selector, genexus-k2b-authoring, genexus-wwp-authoring
- `skill` | `genexus-stack-selector` | GeneXus Stack Selector
Handoff: genexus-authoring-foundations, genexus-k2b-authoring, genexus-wwp-authoring, externalproject-kb-adapter, externalproject-erp-kb-adapter
- `skill` | `genexus-transaction-and-bc` | GeneXus Transaction and BC
Handoff: genexus-authoring-foundations, genexus-procedure-and-api, genexus-validation-and-gxtest
- `skill` | `genexus-validation-and-gxtest` | GeneXus Validation and GXtest
Handoff: genexus-stack-selector, genexus-k2b-authoring, genexus-wwp-authoring
- `matrix` | `matriz-confianca-generic` | Matriz de confianca generic

## Stack `k2b`

- `portal` | `v08-k2b-authoring` | Autoria com K2BTools
- `portal` | `v08-k2b-menu-e-security` | Menu, seguranca e GAM com K2B
- `portal` | `v08-laboratorio-k2b-e-segregacao` | Laboratorio K2B e segregacao
- `portal` | `v08-trilha-k2btools` | Trilha K2BTools
- `skill` | `genexus-k2b-authoring` | GeneXus K2B Authoring
Handoff: genexus-stack-selector, externalproject-erp-kb-adapter, genexus-k2b-menu-and-security, genexus-validation-and-gxtest
- `skill` | `genexus-k2b-menu-and-security` | GeneXus K2B Menu and Security
Handoff: genexus-menu-security, externalproject-erp-kb-adapter, genexus-validation-and-gxtest
- `skill` | `genexus-menu-security` | GeneXus Menu and Security Analysis
Handoff: genexus-kb-readonly, genexus-framework-triage, externalproject-erp-kb-adapter, genexus-k2b-menu-and-security
- `skill` | `genexus-xpz-dadoscarga` | GeneXus XPZ and GenericLoadRoutine
Handoff: genexus-kb-readonly, genexus-menu-security, externalproject-erp-kb-adapter
- `skill` | `externalproject-erp-analise` | ExternalProject KB Analysis
Handoff: genexus-kb-readonly, externalproject-erp-kb-adapter, genexus-framework-triage, genexus-k2b-authoring
- `skill` | `externalproject-erp-kb-adapter` | ExternalProject KB Adapter
Handoff: genexus-kb-readonly, genexus-framework-triage, genexus-menu-security, externalproject-erp-analise
- `matrix` | `matriz-confianca-k2b` | Matriz de confianca k2b

## Stack `wwp`

- `portal` | `v09-wwp-authoring` | Autoria com WorkWithPlus
- `portal` | `v09-wwp-prompts-dynamic-forms` | Prompts, Dynamic Forms e menu GAM
- `portal` | `v09-wwp-workwiths-de-negocio-e-filtros` | Work Withs de negocio e filtros
- `portal` | `v09-wwp-menu-perfil-gam` | Menu, perfil e GAM no stack WWP
- `portal` | `v09-wwp-apis-rest-integracoes` | APIs REST e integracoes
- `portal` | `v09-wwp-dynamic-forms-cenario-real` | Dynamic Forms em cenario real
- `portal` | `v09-wwp-base-objects-notificacoes-colaboracao` | Base objects, notificacoes e colaboracao
- `portal` | `v09-wwp-laboratorio-e-segregacao` | Laboratorio WWP e segregacao
- `portal` | `v09-trilha-workwithplus` | Trilha WorkWithPlus
- `skill` | `genexus-wwp-authoring` | GeneXus WorkWithPlus Authoring
Handoff: genexus-stack-selector, externalproject-kb-adapter, genexus-wwp-prompts-and-dynamic-forms, genexus-validation-and-gxtest
- `skill` | `genexus-wwp-prompts-and-dynamic-forms` | GeneXus WWP Prompts and Dynamic Forms
Handoff: genexus-wwp-authoring, externalproject-kb-adapter, genexus-validation-and-gxtest
- `skill` | `externalproject-kb-adapter` | ExternalProject KB Adapter
Handoff: genexus-kb-readonly, genexus-wwp-authoring, genexus-wwp-prompts-and-dynamic-forms
- `matrix` | `matriz-confianca-wwp` | Matriz de confianca wwp
