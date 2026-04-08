# Dossie de autoria WWP da ExternalProject

## Leitura executiva

`ExternalProject` e o estudo de caso principal da trilha `wwp` desta academia. A KB aponta de forma consistente para `WorkWithPlusDS`, ampla infraestrutura `WWPBaseObjects`, pacote robusto de `Dynamic Forms`, integração `GAM` via `GAMWW*` e um conjunto real de telas `WW` de negocio.

## Sinais confirmados

Na auditoria mais recente do workspace, `PessoaWW` e `SolicitacaoServicoWW` foram revalidados como exemplares `workwithplus` no catalogo automatizado. A curadoria `wwp` tambem foi reduzida para `10` exemplares ancora, com rotas `2/5/3` que separam melhor `dynamic forms`, `menu/GAM` e `work with custom`.

- tema `WorkWithPlusDS`
- instalacao `C:\Program Files (x86)\GeneXus\GeneXus18`
- datastore `GAM`
- objetos `GAMWWUsers`, `GAMWWRoles`, `GAMWWAppMenus`, `GAMWWAppMenuOptions`
- `WWPBaseObjects.LoadMenu_GAMMenu`
- `PessoaWW`
- `SolicitacaoServicoWW`
- `WorkWithPlus.DynamicForms.WWP_FormWW`
- `WorkWithPlus.DynamicForms.WWP_DF_Wizard_WC`
- APIs `FaleConoscoAPI` e `WhatsAppAPI`

## Casos de estudo prioritarios

### 1. Work Withs de negocio

- `PessoaWW`
- `PessoaWWGetFilterData`
- `PessoaWWExport`
- `PessoaWWExportReport`
- `SolicitacaoServicoWW`
- `SolicitacaoServicoWWGetFilterData`
- `SolicitacaoServicoWWExportReport`

### 2. Menu, perfil e seguranca

- `WWPBaseObjects.LoadMenu_GAMMenu`
- `WWPBaseObjects.MenuOptionsData`
- `WWPBaseObjects.SecGAMGetAdvancedSecurityWWPFunctionalities`
- `GAMWWUsers`
- `GAMWWRoles`
- `GAMWWAppMenus`
- `GAMWWAppMenuOptions`
- `wpPerfilMenu`
- `wcPerfilMenuPermissaoExtra`

### 3. APIs e integracoes

- `FaleConoscoAPI`
- `WhatsAppAPI`
- `Add_Pessoa`
- procedures de apoio ligadas aos endpoints

### 4. Dynamic Forms

- `DynamicFormExternalProject`
- `WorkWithPlus.DynamicForms.WWP_Form`
- `WorkWithPlus.DynamicForms.WWP_FormInstance`
- `WorkWithPlus.DynamicForms.WWP_FormWW`
- `WWP_DF_Report_ExternalProject`

### 5. Infraestrutura de colaboracao

- `WWPBaseObjects.Notifications.*`
- `WWPBaseObjects.Discussions.*`
- `WWPBaseObjects.Subscriptions.*`
- `WWPBaseObjects.Mail.*`
- `WWPBaseObjects.SMS.*`

## Como ler a KB sem misturar stack

- Tudo que envolver `WWPBaseObjects`, `DynamicForms`, `GAMWW*` ou `WorkWithPlusDS` deve ser interpretado como trilha `wwp`.
- Nao reutilize `K2BFSG`, `K2BListAll*`, `AriesCustom` nem a instalacao `Genexus U14 K2B Tools` nesta KB.
- Quando a pergunta for sobre semantica neutra de objeto, use o volume `generic`. Quando a pergunta virar receita, desca para a trilha `wwp`.

## Fontes de apoio imediato

- `documentacao/analises/2026-04-08-externalproject-autoria-wwp.md`
- `artefatos/relatorios/externalproject-autoria-wwp.json` (saida local regeneravel, ignorada pelo Git)
- `documentacao/analises/2026-04-08-matriz-confianca-wwp.md`
- `documentacao/portal-genexus/v09-trilha-workwithplus/README.md`
