# Dossie tecnico do XPZ ExternalProjectErp

- Workspace local atual: `c:\Users\Win11\Desktop\Cursor-GeneXus`
- Artefatos gerados no workspace: `artefatos/exportacoes/`, `artefatos/relatorios/`, `artefatos/temporarios/`
- Observacao: este dossie preserva os nomes internos do XPZ analisado.
- Arquivo analisado: `c:\Users\Win11\Desktop\ExternalProjectErp.xpz`
- XML interno: `ExternalProjectErp.xml`
- Objetos inventariados: `2149`
- KMW: `4.0` build `187794`
- KB/version: `ExternalProjectErp`

## Leitura executiva

O XPZ mostra uma base ERP grande e fortemente automatizada. A espinha dorsal de produtividade esta em K2BTools, com uso real de K2BEntityServices, K2BTrnForm e K2BMenu, enquanto WorkWithPlus aparece de forma cirurgica nos objetos `WW*`, exportacoes/relatorios e `WWPBaseObjects`. A seguranca e navegacao estao acopladas ao GAM, e as alteracoes mais recentes se concentram em permissao/menu (`GenericLoadRoutine`, `K2BListAllMenusInitializations`, `FastStartGAMMenu`) e integracoes de cliente/empresa.

## Mapa geral da KB

### Tipos de objeto mais presentes
- Procedure: 447
- Domain: 403
- Web Master Panel: 351
- Image: 234
- Folder: 108
- Structured Data Type: 106
- Table: 81
- Transaction: 76
- Entity Services: 52
- Trn Form: 50
- Data Provider: 48
- Category: 44
- Module: 40
- Theme Class: 37
- File: 22

### Origem provavel
- K2B: 1257
- custom: 691
- hibrido (K2B + WWP): 145
- GAM: 32
- WWP: 11
- GeneXus base: 9
- hibrido (K2B + WWP + GAM): 2
- hibrido (K2B + GAM): 2

### Sinais de framework
- K2B: 1408
- WWP: 177
- GAM: 70
- GeneXus base: 10

### Familias funcionais
- modelo de dados: 416
- ui web: 351
- ui e design system: 306
- procedimento: 221
- organizacao: 192
- api e integracao: 126
- contrato de dados: 106
- persistencia: 81
- cadastro transacional: 76
- pattern de servicos de entidade: 52
- pattern de formulario transacional: 50
- projecao declarativa de dados: 48
- notificacoes e subscriptions: 46
- menu e navegacao: 38
- colaboracao: 20

### Modulos/pais logicos mais densos
- <sem-modulo>: 1497
- K2BTools.Notifications: 120
- K2BFSG: 108
- K2BTools.UserPreferences: 54
- K2BTools.DesignSystems.Aries: 53
- K2BTools.DesignSystems.Common: 45
- K2BTools.Controls.DynamicForm: 40
- K2BTools.IntegrationProcedures: 34
- K2BTools: 33
- K2BTools.Meetings: 29
- K2BTools.Comments: 24
- K2BTools.ReportLayouts: 10
- WWPBaseObjects: 8
- General.Services: 7
- GAM: 7
- K2BTools.ControlTypes.SplitDatepicker: 5
- K2BTools.Controls.Calendar: 5
- K2BTools.Controls: 4
- General.UI: 3
- K2BTools.ControlTypes.ColorOptionPicker: 3

## Como esse projeto parece funcionar

### GeneXus base
A base usa o conjunto tradicional de objetos GeneXus para modelagem e geracao: `Table`, `Transaction`, `Procedure`, `Data Provider`, `Structured Data Type`, `Domain`, `Web Master Panel`, `Theme Class`, `Image`, `User Control` e `External Object`. O inventario mostra separacao clara entre modelagem persistente (`Table`/`Transaction`), contratos de dados (`SDT`), orquestracao (`Procedure`/`Data Provider`) e UI (`Web Master Panel`/themes).

### GAM e seguranca
A seguranca nao esta so em objetos `GAM*`; ela aparece espalhada em propriedades como `IntegratedSecurityPermissionPrefix`, em menus K2B com integracao GAM e em rotinas recentes de carga de permissoes. A combinacao entre `GenericLoadRoutine`, `FastStartGAMMenu`, `K2BListAllStaticMenus` e `K2BListAllMenusInitializations` sugere um bootstrap que sincroniza menu/permissoes para consumo da UI.

### K2BTools
A base eh majoritariamente K2B-driven. Isso aparece no volume de objetos `K2B*`, `K2BFSG*`, `Entity Services`, `Trn Form`, `Notifications`, `Comments`, `Meetings`, `ControlTypes` e `DesignSystems.Aries`. Nas transacoes de negocio, o objeto central costuma ser custom (`Pedido`, `Cliente`, `Produto`, `Usuario`, `Menu`), mas ele recebe geracao complementar por `K2BEntityServices`, formularios K2B e navegacao/menu automatizados.

### WorkWithPlus
WorkWithPlus nao domina a KB, mas esta presente de forma relevante. O inventario mostra `Pattern Settings` `WorkWith`, `WWPBaseObjects`, `WW*` (ex.: `WWPedido`) e pares `ExportWW*`/`ReportWW*`. A leitura mais segura eh que existe uma camada Work With/UX adicional convivendo com K2B, formando objetos hibridos em torno de entidades de negocio selecionadas.

### Dominio ERP e customizacoes recentes
As entidades de negocio e integracao indicam um ERP focado em cadastros, pedidos, clientes, produtos, usuario, menu e carga de configuracoes/permissoes. As alteracoes mais recentes reforcam duas frentes: 1) sincronizacao de menu/permissoes/GAM e 2) integracao de cliente-empresa por API/procedures.

## Objetos recentes e criticos

- GenericLoadRoutine [Data Provider] - ultimo update: 2026-04-06T07:56:23.0000000Z - origem: custom
- K2BListAllMenusInitializations [Procedure] - ultimo update: 2026-04-06T07:07:18.0000000Z - origem: K2B
- K2BListAllStaticMenus [Procedure] - ultimo update: 2026-04-06T07:07:18.0000000Z - origem: K2B
- K2BFSG.FastStartGAMMenuLoader [Procedure] - ultimo update: 2026-04-06T07:07:16.0000000Z - origem: K2B
- K2BFSG.FastStartGAMMenu [K2BMenu] - ultimo update: 2026-04-06T07:07:04.0000000Z - origem: K2B
- prCargaSistema [Procedure] - ultimo update: 2026-04-06T07:02:30.0000000Z - origem: custom
- PrSomenteNumeros [Procedure] - ultimo update: 2026-04-06T02:57:18.0000000Z - origem: custom
- prAPIClienteEmpresaCRUD [Procedure] - ultimo update: 2026-04-06T02:56:13.0000000Z - origem: custom
- APIAtulizaClienteEmpresas [API] - ultimo update: 2026-04-05T20:11:44.0000000Z - origem: custom
- Pedido [Transaction] - ultimo update: 2026-04-04T00:04:13.0000000Z - origem: custom
- ExportWWPedido [Procedure] - ultimo update: 2026-04-04T00:03:40.0000000Z - origem: hibrido (K2B + WWP)
- PedidoProduto [Table] - ultimo update: 2026-04-04T00:03:40.0000000Z - origem: custom
- EntityManagerPedido [Web Master Panel] - ultimo update: 2026-04-04T00:03:40.0000000Z - origem: K2B
- WWPedido [Web Master Panel] - ultimo update: 2026-04-04T00:03:40.0000000Z - origem: hibrido (K2B + WWP)
- K2BTrnFormPedido [Trn Form] - ultimo update: 2026-04-03T23:49:24.0000000Z - origem: K2B

## Objetos-chave com trechos reais

### GenericLoadRoutine [Data Provider]
- Origem provavel: custom
- Familia funcional: projecao declarativa de dados
- Papel provavel: Data Provider central para montar estrutura hierarquica de permissoes e grupos.
- Observacoes: perm-prefix=GenericLoadRoutine; output-sdt=SDTCargaPermissao; dp-rest=REST; expose-ws=True; parts-com-source=Source
- Trecho (Source):

```text
SDTCargaPermissao
{
	Permissoes
	{

		Item
		{
			PermissaoNome = !"Add Permission Children"
			PermissaoGAMName = !"addpermissionchildren_Execute"
			PermissaoResource = !"addpermissionchildren"
		}

...
```

### prCargaSistema [Procedure]
- Origem provavel: custom
- Familia funcional: procedimento
- Papel provavel: Procedimento de apoio para prCargaSistema.
- Observacoes: parts-com-source=Source
- Trecho (Source):

```text
For Each Sistema

	&SistemaCodigo = SistemaCodigo

EndFor

For each Empresa

	&EmpresaCodigo = EmpresaCodigo

EndFor

...
```

### K2BListAllMenusInitializations [Procedure]
- Origem provavel: K2B
- Familia funcional: menu e navegacao
- Papel provavel: Procedimento de carga, inicializacao ou adaptacao de menu.
- Observacoes: sinais-framework=K2B; generated=True; parts-com-source=Source, Rules
- Trecho (Source):

```text
&PersistedMenuOutputCollection = new()
&PersistedMenuOutput = new()
&PersistedMenuOutput.MenuCode = 'wwempresa'
&PersistedMenuOutputCollection.Add(&PersistedMenuOutput)
```

### K2BListAllStaticMenus [Procedure]
- Origem provavel: K2B
- Familia funcional: menu e navegacao
- Papel provavel: Procedimento de carga, inicializacao ou adaptacao de menu.
- Observacoes: sinais-framework=K2B; generated=True; parts-com-source=Source, Rules
- Trecho (Source):

```text
&MultiLevelMenuCollection = new()
&MultiLevelMenuCollectionItem = new()
&MultiLevelMenuCollectionItem.K2BMultiLevelMenu = K2BFSG.FastStartGAMMenuLoader()
&MultiLevelMenuCollection.Add(&MultiLevelMenuCollectionItem)
//prDebugGenerico(&Pgmname,&MultiLevelMenuCollection.ToJson().Replace('},','},'+newline()).Replace('",','",'+newline()))
```

### K2BFSG.FastStartGAMMenu [K2BMenu]
- Origem provavel: K2B
- Familia funcional: menu e navegacao
- Papel provavel: Definicao de menu K2B/GAM para FastStartGAMMenu.
- Observacoes: sinais-framework=K2B, GAM

### K2BFSG.FastStartGAMMenuLoader [Procedure]
- Origem provavel: K2B
- Familia funcional: menu e navegacao
- Papel provavel: Procedimento de carga, inicializacao ou adaptacao de menu.
- Observacoes: sinais-framework=K2B, GAM; pattern=K2BMultiLevelMenuLoader; generated=True

### prAPIClienteEmpresaCRUD [Procedure]
- Origem provavel: custom
- Familia funcional: api e integracao
- Papel provavel: Rotina interna de integracao/API para ClienteEmpresaCRUD.
- Observacoes: parts-com-source=Source, Rules
- Trecho (Source):

```text
For each CadGrupoEconomico

	Where GrupoEconomicoCodigo = &SDTEmpresaFilial.AdmGrupoEconomicoCodigo

	GrupoEconomicoNome = &SDTEmpresaFilial.GrupoEconomicoNome
	GrupoEconomicoEmailNF = &SDTEmpresaFilial.GrupoEconomicoEmailNF
	GrupoEconomicoAtivo = &SDTEmpresaFilial.GrupoEconomicoAtivo
	GrupoEconomicoEmiteNF = &SDTEmpresaFilial.GrupoEconomicoEmiteNF
	GrupoEconomicoTemplateBoasVindas = &SDTEmpresaFilial.GrupoEconomicoTemplateBoasVindas
	GrupoEconomicoTemplateOrcamentoVendas = &SDTEmpresaFilial.GrupoEconomicoTemplateOrcamentoVendas
	GrupoEconomicoTemplateOrcamentoDegust = &SDTEmpresaFilial.GrupoEconomicoTemplateOrcamentoDegust
	GrupoEconomicoFlagMostrarPagamentos = &SDTEmpresaFilial.GrupoEconomicoFlagMostrarPagamentos
...
```

### APIAtulizaClienteEmpresas [API]
- Origem provavel: custom
- Familia funcional: api e integracao
- Papel provavel: Fachada de API para AtulizaClienteEmpresas.
- Observacoes: parts-com-source=Service Source, Events
- Trecho (Service Source):

```text
ClienteEmpresa {

	[RestMethod(POST)]
	prAPIClienteEmpresaCRUD(in: &SDTEmpresaFilial, out: &Message) => prAPIClienteEmpresaCRUD(&SDTEmpresaFilial);

}
```

### Pedido [Transaction]
- Origem provavel: custom
- Familia funcional: cadastro transacional
- Papel provavel: Objeto transacional principal da entidade Pedido.
- Observacoes: perm-prefix=Pedido; web-comp=Yes; url-access=Yes; theme=AriesCustom; parts-com-source=Web Form, Rules, Events
- Trecho (Rules):

```text
//+ K2BES.Parameters
[web]
{
	parm(in:&Mode, in:&PedidoCodigo);
	PedidoCodigo = &PedidoCodigo if not &PedidoCodigo.IsEmpty();
}

//-
//+ K2BES.Key
noaccept(PedidoCodigo);

//-
...
```

### Cliente [Transaction]
- Origem provavel: custom
- Familia funcional: cadastro transacional
- Papel provavel: Objeto transacional principal da entidade Cliente.
- Observacoes: perm-prefix=Cliente; web-comp=Yes; url-access=Yes; theme=AriesCustom; parts-com-source=Web Form, Rules, Events
- Trecho (Rules):

```text
//+ K2BES.Parameters
[web]
{
	parm(in:&Mode, in:&ClienteCodigo);
	ClienteCodigo = &ClienteCodigo if not &ClienteCodigo.IsEmpty();
}

//-
//+ K2BES.Key
noaccept(ClienteCodigo) if not &ClienteCodigo.IsEmpty();

//-
...
```

### Produto [Transaction]
- Origem provavel: custom
- Familia funcional: cadastro transacional
- Papel provavel: Objeto transacional principal da entidade Produto.
- Observacoes: perm-prefix=Produto; web-comp=Yes; url-access=Yes; theme=AriesCustom; parts-com-source=Web Form, Rules, Events
- Trecho (Rules):

```text
//+ K2BES.Parameters
[web]
{
	parm(in:&Mode, in:&ProdutoCodigo);
	ProdutoCodigo = &ProdutoCodigo if not &ProdutoCodigo.IsEmpty();
}

//-
//+ K2BES.Key
noaccept(ProdutoCodigo);

//-
...
```

### Usuario [Transaction]
- Origem provavel: custom
- Familia funcional: cadastro transacional
- Papel provavel: Objeto transacional principal da entidade Usuario.
- Observacoes: perm-prefix=Usuario; web-comp=Yes; url-access=Yes; theme=AriesCustom; parts-com-source=Web Form, Rules, Events
- Trecho (Rules):

```text
//+ K2BES.Parameters
[web]
{
	parm(in:&Mode, in:&UsuarioCodigo);
	UsuarioCodigo = &UsuarioCodigo if not &UsuarioCodigo.IsEmpty();
}

//-
//+ K2BES.Key
noaccept(UsuarioCodigo);

//-
...
```

### Menu [Transaction]
- Origem provavel: custom
- Familia funcional: cadastro transacional
- Papel provavel: Objeto transacional principal da entidade Menu.
- Observacoes: perm-prefix=Menu; web-comp=Yes; url-access=Yes; theme=AriesCustom; parts-com-source=Web Form, Rules, Events
- Trecho (Rules):

```text
//+ K2BES.Parameters
[web]
{
	parm(in:&Mode, in:&MenuCodigo, in: &MenuPaiCodigo);
	MenuCodigo = &MenuCodigo if not &MenuCodigo.IsEmpty();
}

//-
//+ K2BES.Key
noaccept(MenuCodigo);

//-
...
```

### WWPedido [Web Master Panel]
- Origem provavel: hibrido (K2B + WWP)
- Familia funcional: ui web
- Papel provavel: Listagem/manutencao Work With da entidade Pedido.
- Observacoes: sinais-framework=K2B, WWP; pattern=WorkWith; perm-prefix=Pedido; generated=True; theme=AriesCustom

### WWProduto [Web Master Panel]
- Origem provavel: hibrido (K2B + WWP)
- Familia funcional: ui web
- Papel provavel: Listagem/manutencao Work With da entidade Produto.
- Observacoes: sinais-framework=K2B, WWP; pattern=WorkWith; perm-prefix=Produto; generated=True; theme=AriesCustom

### K2BEntityServicesPedido [Entity Services]
- Origem provavel: K2B
- Familia funcional: pattern de servicos de entidade
- Papel provavel: Metadados K2B Entity Services para a entidade Pedido.
- Observacoes: sinais-framework=K2B; kb-object=Pedido

## Como pensar esse projeto

- Pense primeiro nas entidades de negocio custom (`Transaction` + `Table` + `SDT` + `Procedure`/`API`).
- Depois valide quais patterns orbitam a entidade: `K2BEntityServices`, `Trn Form`, `WW*`, exportacao e relatorio.
- Para navegacao e seguranca, trate menu/permissao/GAM como um subsistema proprio.
- Para mudancas em UI, verifique o tema `AriesCustom`, `K2BTools.DesignSystems.Aries` e qualquer `WW*` relacionado.
- Para integracoes, priorize `API*`, `prAPI*`, `Data Provider` e SDTs de contrato antes de editar transacoes.
- Quando houver duvida entre K2B e WorkWithPlus, a base atual pende mais para K2B; WorkWithPlus parece complementar.

## Referencias oficiais consultadas

- GeneXus - Data Provider object: https://docs.genexus.com/en/wiki?5270%2CCategory%3AData+Provider+object=
- GeneXus - Data Providers as Rest Web Services in GeneXus: https://docs.genexus.com/en/wiki?28216%2CData+Providers+as+Rest+Web+Services+in+GeneXus%2C=&_escaped_fragment_=
- GeneXus - Output property: https://docs.genexus.com/en/wiki?41037%2COutput+property
- GeneXus Wiki - home: https://docs.genexus.com/en/wiki
- K2BTools overview: https://wiki.k2btools.com/k2btools/servlet/wiki?21439%2CToc%3AK2BTools+overview=
- K2BTools patterns: https://wiki.k2btools.com/k2btools/wiki?21467%2CK2BTools+patterns=
- K2B Entity Services - Transaction node: https://wiki.k2btools.com/k2btools/wiki?20435%2CTransaction+%28Entity+Services%29=
- K2BEntityServices Settings: https://wiki.k2btools.com/k2btools/wiki?20441%2CK2BEntityServices+Settings=
- K2BMenu - Generating the Access Level: https://wiki.k2btools.com/k2btools/wiki?21443%2CGenerating+the+Access+Level=
- K2BMenu - How to show the menu in your application: https://wiki.k2btools.com/k2btools/wiki?20750%2CHow+to+show+the+menu+in+your+application=
- WorkWithPlus documentation center: https://docs.workwithplus.com/wiki?4674%2CDocumentationCenterWelcomeText%2C=
- WorkWithPlus for Web: https://docs.workwithplus.com/web

## Cobertura objeto por objeto

### API (1)
- APIAtulizaClienteEmpresas - origem: custom; modulo: <sem-modulo>; familia: api e integracao; papel: Fachada de API para AtulizaClienteEmpresas.

### Category (44)
- BasicModuleObjects - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Basic Module Objects.
- BasicThemeObjects - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Basic Theme Objects.
- CollaborationModule - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Collaboration Module.
- GAM - origem: GAM; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para GAM.
- GAM_Frontend-web - origem: GAM; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para GAM_Frontend-web.
- GAM_Samples-sd - origem: GAM; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para GAM_Samples-sd.
- GAM_Samples-web - origem: GAM; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para GAM_Samples-web.
- K2BESGlobalProcedures - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BESGlobal Procedures.
- K2BFlat - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BFlat.
- K2BFlatBlue - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BFlat Blue.
- K2BFlatBordeaux - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BFlat Bordeaux.
- K2BFlatCompact - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BFlat Compact.
- K2BFlatCompactBlue - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BFlat Compact Blue.
- K2BFlatCompactBordeaux - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BFlat Compact Bordeaux.
- K2BFlatCompactGreen - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BFlat Compact Green.
- K2BFlatGreen - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BFlat Green.
- K2BMenuPattern - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BMenu Pattern.
- K2BOrion - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BOrion.
- K2BSettings - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BSettings.
- K2BTools10Upgrade2 - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BTools10 Upgrade2.
- K2BTools10Upgrade4 - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BTools10 Upgrade4.
- K2BTools11 - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BTools11.
- K2BTools12 - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BTools12.
- K2BTools12.1 - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BTools12.1.
- K2BTools12.2 - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BTools12.2.
- K2BTools12.3 - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BTools12.3.
- K2BTools12.4 - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BTools12.4.
- K2BTools13.0 - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BTools13.0.
- K2BTools13.1 - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BTools13.1.
- K2BTools13.2 - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BTools13.2.
- K2BTools80Upgrade - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BTools80 Upgrade.
- K2BToolsGXPreferences - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BTools GXPreferences.
- K2BToolsMsg - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BTools Msg.
- Main Programs - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Main Programs.
- MeetingsModule - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Meetings Module.
- SDDesignerBasicObjects - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para SDDesigner Basic Objects.
- ToBeDefined - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para To Be Defined.
- Version70U1 - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Version70 U1.
- WPD10Upgrade2 - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para WPD10 Upgrade2.
- WPD11 - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para WPD11.
- WPD11_1 - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para WPD11_1.
- WPDDynamicLayouts - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para WPDDynamic Layouts.
- WebPanelDesignerBasicObjects - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Web Panel Designer Basic Objects.
- WebPanelDesignerV11Upgrade - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Web Panel Designer V11 Upgrade.

### Data Provider (48)
- Cidade_DataProvider - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de Cidade_DataProvider.
- DPBairroCodigoNome - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de DPBairroCodigoNome.
- DPCadGrupoEconomicoNomeCod - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de DPCadGrupoEconomicoNomeCod.
- DPCepCodNome - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de DPCepCodNome.
- DPCidadeCodigoNome - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de DPCidadeCodigoNome.
- DPCliente - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de DPCliente.
- DPClienteSuperior - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de DPClienteSuperior.
- DPComposicaoCodNome - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de DPComposicaoCodNome.
- DPEstadoCodigoNome - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de DPEstadoCodigoNome.
- DPLogradouroCodNome - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de DPLogradouroCodNome.
- DPPaisCodigoNome - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de DPPaisCodigoNome.
- DPProdutoCodigoNome - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de DPProdutoCodigoNome.
- DPRamoAtividadeNomeCodigo - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de DPRamoAtividadeNomeCodigo.
- DPRegiaoCodigoNome - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de DPRegiaoCodigoNome.
- DPTipoLogCodNome - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de DPTipoLogCodNome.
- DPTipoProdutoCodNome - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de DPTipoProdutoCodNome.
- DPTituloLogCodNome - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de DPTituloLogCodNome.
- GenericLoadRoutine - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider central para montar estrutura hierarquica de permissoes e grupos.
- DpEmpresaSuperior - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de DpEmpresaSuperior.
- Estado_DataProvider - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de Estado_DataProvider.
- General.UI.SidebarItemsDP - origem: custom; modulo: General.UI; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de SidebarItemsDP.
- K2BFSG.GAMApplicationMenuToK2BMultiLevelMenu - origem: K2B; modulo: K2BFSG; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de GAMApplicationMenuToK2BMultiLevelMenu.
- K2BT_CalendarPeriodFutureDatetimeRangeProvider - origem: K2B; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de K2BT_CalendarPeriodFutureDatetimeRangeProvider.
- K2BT_CalendarPeriodPastDatetimeRangeProvider - origem: K2B; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de K2BT_CalendarPeriodPastDatetimeRangeProvider.
- K2BT_DaysPeriodsBackwardsDatetimeRangeProvider - origem: K2B; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de K2BT_DaysPeriodsBackwardsDatetimeRangeProvider.
- K2BT_DaysPeriodsForwardsDatetimeRangeProvider - origem: K2B; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de K2BT_DaysPeriodsForwardsDatetimeRangeProvider.
- K2BT_ImageRegionSelectorTheaterSample - origem: K2B; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de K2BT_ImageRegionSelectorTheaterSample.
- K2BT_Last5YearsDatetimeRangeProvider - origem: K2B; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de K2BT_Last5YearsDatetimeRangeProvider.
- K2BT_Next5YearsDatetimeRangeProvider - origem: K2B; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de K2BT_Next5YearsDatetimeRangeProvider.
- K2BTools.ControlTypes.ColorOptionPicker.Sample - origem: K2B; modulo: K2BTools.ControlTypes.ColorOptionPicker; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de Sample.
- K2BTools.IntegrationProcedures.GetAllNotificationsForCurrentUserDP - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de GetAllNotificationsForCurrentUserDP.
- K2BTools.IntegrationProcedures.GetLatestNotificationsForCurrentUser - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de GetLatestNotificationsForCurrentUser.
- K2BTools.Notifications.GetEventConfigurationForUser - origem: K2B; modulo: K2BTools.Notifications; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de GetEventConfigurationForUser.
- K2BTools.Notifications.GetUsersData - origem: K2B; modulo: K2BTools.Notifications; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de GetUsersData.
- K2BToolsNumericRangeProviderSample - origem: K2B; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de K2BToolsNumericRangeProviderSample.
- OrigemMercadoria_DataProvider - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de OrigemMercadoria_DataProvider.
- Pais_DataProvider - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de Pais_DataProvider.
- TipoLogradouro_DataProvider - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de TipoLogradouro_DataProvider.
- dpBancoDados - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de dpBancoDados.
- dpClienteCNAE - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de dpClienteCNAE.
- dpComboComposicao - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de dpComboComposicao.
- dpComboVendedor - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de dpComboVendedor.
- dpEmpresaCNAE - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de dpEmpresaCNAE.
- dpEmpresaMultiplaTags - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de dpEmpresaMultiplaTags.
- dpGrupoCodigoNome - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de dpGrupoCodigoNome.
- dpPermissaoCodNome - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de dpPermissaoCodNome.
- dpSistemaNome - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de dpSistemaNome.
- dpUsuarioCodigoNome - origem: custom; modulo: <sem-modulo>; familia: projecao declarativa de dados; papel: Data Provider usado para montar dados de dpUsuarioCodigoNome.

### Data Store (3)
- BancoImplantacao - origem: custom; modulo: <sem-modulo>; familia: configuracao de persistencia; papel: Objeto do projeto relacionado a Banco Implantacao.
- Default - origem: custom; modulo: <sem-modulo>; familia: configuracao de persistencia; papel: Objeto do projeto relacionado a Default.
- GAM - origem: GAM; modulo: <sem-modulo>; familia: configuracao de persistencia; papel: Objeto do projeto relacionado a GAM.

### Data View (1)
- dvBancos - origem: custom; modulo: <sem-modulo>; familia: infraestrutura; papel: Objeto do projeto relacionado a dv Bancos.

### Design System (3)
- AriesCustom - origem: custom; modulo: <sem-modulo>; familia: infraestrutura; papel: Objeto do projeto relacionado a Custom Aries.
- K2BTools.DesignSystems.Aries.Aries - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: infraestrutura; papel: Objeto do projeto relacionado a Aries.
- ExternalProjectErp - origem: custom; modulo: <sem-modulo>; familia: infraestrutura; papel: Objeto do projeto relacionado a ExternalProject Erp.

### Domain (403)
- DmGEAtivo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DmGEAtivo.
- DmGECodigo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DmGECodigo.
- DomAcaoCobranca - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomAcaoCobranca.
- DomApl - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomApl.
- DomArq - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomArq.
- DomArquivo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomArquivo.
- DomAss - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomAss.
- DomAtivo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomAtivo.
- DomAtivoUsuario - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomAtivoUsuario.
- DomAtv - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomAtv.
- DomAutorizacao - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomAutorizacao.
- DomBLOB - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomBLOB.
- DomBairro - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomBairro.
- DomBmp - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomBmp.
- DomBoletoCodigoOcorrenicaRemessa - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomBoletoCodigoOcorrenicaRemessa.
- DomBooelan - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomBooelan.
- DomCNPJCPF - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCNPJCPF.
- DomCPF - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCPF.
- DomCPFCNPJ - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCPFCNPJ.
- DomCambio - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCambio.
- DomCampanhaStatus - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCampanhaStatus.
- DomCanalAtendimento - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCanalAtendimento.
- DomCartaoNumero - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCartaoNumero.
- DomCartaoValidade - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCartaoValidade.
- DomCaseParceiro - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCaseParceiro.
- DomCep - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCep.
- DomChar1 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomChar1.
- DomCheckBox - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCheckBox.
- DomCheckBox_SN - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCheckBox_SN.
- DomChv - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomChv.
- DomCiaCodigo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCiaCodigo.
- DomCiaIRB - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCiaIRB.
- DomCiaIRBPadrao - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCiaIRBPadrao.
- DomCnaeCod - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCnaeCod.
- DomCnpj - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCnpj.
- DomCobrancaStatus - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCobrancaStatus.
- DomCod10 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCod10.
- DomCod4 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCod4.
- DomCod6 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCod6.
- DomCod8 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCod8.
- DomCod9 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCod9.
- DomCodigo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCodigo.
- DomCodigoIBGE - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCodigoIBGE.
- DomCodigoInscricao - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCodigoInscricao.
- DomCodigoSequencia - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCodigoSequencia.
- DomCodigo_10 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCodigo_10.
- DomCombo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCombo.
- DomComboGrupoSusep - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomComboGrupoSusep.
- DomComboSusepPrincipal - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomComboSusepPrincipal.
- DomComplemento - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomComplemento.
- DomContasPagSeguro - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomContasPagSeguro.
- DomCupomDescontoRecorrente - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCupomDescontoRecorrente.
- DomCupomDescontoTipo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCupomDescontoTipo.
- DomCupomRecorrenteTipo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCupomRecorrenteTipo.
- DomCupomStatus - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomCupomStatus.
- DomDDD - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomDDD.
- DomData - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomData.
- DomDataHora - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomDataHora.
- DomDescricao - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomDescricao.
- DomDiaSemana - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomDiaSemana.
- DomDirectory - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomDirectory.
- DomDsc - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomDsc.
- DomDscLower - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomDscLower.
- DomDta - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomDta.
- DomEditorHTML - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomEditorHTML.
- DomEmail - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomEmail.
- DomEmailAssunto - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomEmailAssunto.
- DomEmailTipo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomEmailTipo.
- DomEml - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomEml.
- DomEmlMop - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomEmlMop.
- DomEnd - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomEnd.
- DomErr - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomErr.
- DomErrorHandlerMensagem - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomErrorHandlerMensagem.
- DomEstado - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomEstado.
- DomEstadoCivil - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomEstadoCivil.
- DomEstornoForma - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomEstornoForma.
- DomFaixaConsulta - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomFaixaConsulta.
- DomFaixaFax - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomFaixaFax.
- DomFaixaFull - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomFaixaFull.
- DomFaixaWin - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomFaixaWin.
- DomFasesStatus - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomFasesStatus.
- DomFilroClientes - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomFilroClientes.
- DomFlag - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomFlag.
- DomFlag2 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomFlag2.
- DomFlagArquivo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomFlagArquivo.
- DomFlagCheck - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomFlagCheck.
- DomFlagContratado - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomFlagContratado.
- DomFlagProcessamento - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomFlagProcessamento.
- DomFormaPagamento - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomFormaPagamento.
- DomFormularioTipoSistema - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomFormularioTipoSistema.
- DomGerarExcel - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomGerarExcel.
- DomGravidade - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomGravidade.
- DomHor - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomHor.
- DomHtml - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomHtml.
- DomID - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomID.
- DomIE - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomIE.
- DomIM - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomIM.
- DomImg - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomImg.
- DomInscricao - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomInscricao.
- DomListaTipoProduto - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomListaTipoProduto.
- DomLnk - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomLnk.
- DomLog - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomLog.
- DomLogradouro - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomLogradouro.
- DomLoteConsulta - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomLoteConsulta.
- DomMapa - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomMapa.
- DomMeioPagamento - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomMeioPagamento.
- DomMeioPagamentoPagSeguro - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomMeioPagamentoPagSeguro.
- DomMeioPagtoPagSeguro - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomMeioPagtoPagSeguro.
- DomMelhorDia - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomMelhorDia.
- DomMenuAtendimento - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomMenuAtendimento.
- DomMenuGrupo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomMenuGrupo.
- DomMesAno - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomMesAno.
- DomMessages - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomMessages.
- DomMigracaoSistema - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomMigracaoSistema.
- DomMotivoCombo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomMotivoCombo.
- DomMunCodigo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomMunCodigo.
- DomNewsLetterTipo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomNewsLetterTipo.
- DomNom1 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomNom1.
- DomNom10 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomNom10.
- DomNom100 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomNom100.
- DomNom20 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomNom20.
- DomNom255 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomNom255.
- DomNom30 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomNom30.
- DomNom40 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomNom40.
- DomNom5 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomNom5.
- DomNom50 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomNom50.
- DomNom6 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomNom6.
- DomNom60 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomNom60.
- DomNome - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomNome.
- DomNomeEmpresa - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomNomeEmpresa.
- DomNomeHTML - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomNomeHTML.
- DomNum6 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomNum6.
- DomNumero - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomNumero.
- DomNumero18 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomNumero18.
- DomNumeroTelefone - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomNumeroTelefone.
- DomOpcoesCarga - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomOpcoesCarga.
- DomOperacao - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomOperacao.
- DomOperadora - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomOperadora.
- DomOrigemContato - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomOrigemContato.
- DomOrigemServicoBot - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomOrigemServicoBot.
- DomPct62 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomPct62.
- DomPedidoOrigem - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomPedidoOrigem.
- DomPedidoStatus - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomPedidoStatus.
- DomPercentual - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomPercentual.
- DomPerfil - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomPerfil.
- DomPht - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomPht.
- DomPlanoSMS - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomPlanoSMS.
- DomPosConfigurado - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomPosConfigurado.
- DomPosTreinamento - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomPosTreinamento.
- DomPrg - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomPrg.
- DomProdutoTipo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomProdutoTipo.
- DomRPSStatus - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomRPSStatus.
- DomRadio - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomRadio.
- DomRamalTelefone - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomRamalTelefone.
- DomReferencia - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomReferencia.
- DomRegimeTributario - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomRegimeTributario.
- DomRelatorioTipo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomRelatorioTipo.
- DomRelatorios - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomRelatorios.
- DomSMTPTipoAutenticacao - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomSMTPTipoAutenticacao.
- DomSN - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomSN.
- DomSegmento - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomSegmento.
- DomSelecionar - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomSelecionar.
- DomSessao - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomSessao.
- DomSexo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomSexo.
- DomSimNao - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomSimNao.
- DomSimNaoCombo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomSimNaoCombo.
- DomSistema - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomSistema.
- DomSituacaoAgendadorDados - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomSituacaoAgendadorDados.
- DomSituacaoCorretor - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomSituacaoCorretor.
- DomSituacaoFinanceiro - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomSituacaoFinanceiro.
- DomSituacaoListaPreco - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomSituacaoListaPreco.
- DomSituacaoPos - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomSituacaoPos.
- DomSnh - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomSnh.
- DomStatusArquivo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomStatusArquivo.
- DomStatusAtendimento - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomStatusAtendimento.
- DomStatusAtendimentoSC - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomStatusAtendimentoSC.
- DomStatusBoleto - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomStatusBoleto.
- DomStatusCargaPorto - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomStatusCargaPorto.
- DomStatusCliente - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomStatusCliente.
- DomStatusEmail - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomStatusEmail.
- DomStatusEventual - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomStatusEventual.
- DomStatusFaturamento - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomStatusFaturamento.
- DomStatusFechamento - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomStatusFechamento.
- DomStatusFinanceiro - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomStatusFinanceiro.
- DomStatusOrcamento - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomStatusOrcamento.
- DomStatusPagSeguro - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomStatusPagSeguro.
- DomStatusPagtoPagSeguro - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomStatusPagtoPagSeguro.
- DomStatusSMS - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomStatusSMS.
- DomStatusWin - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomStatusWin.
- DomSubProtuos - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomSubProtuos.
- DomSubsidioTipo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomSubsidioTipo.
- DomSusep - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomSusep.
- DomTamanho - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTamanho.
- DomTel - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTel.
- DomTelaSite - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTelaSite.
- DomTelefone - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTelefone.
- DomTexto254 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTexto254.
- DomTextoGrande - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTextoGrande.
- DomTextoLongo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTextoLongo.
- DomTextoSMS - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTextoSMS.
- DomTipoAbordagemSC - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoAbordagemSC.
- DomTipoAgendador - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoAgendador.
- DomTipoAgendador2 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoAgendador2.
- DomTipoAgendamento - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoAgendamento.
- DomTipoAssinatura - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoAssinatura.
- DomTipoAvisoPush - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoAvisoPush.
- DomTipoBadeira - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoBadeira.
- DomTipoCanalSC - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoCanalSC.
- DomTipoCancelamento - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoCancelamento.
- DomTipoCarga - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoCarga.
- DomTipoComissaoRamo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoComissaoRamo.
- DomTipoContas - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoContas.
- DomTipoContratacao - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoContratacao.
- DomTipoDadoCarga - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoDadoCarga.
- DomTipoDePesquisa - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoDePesquisa.
- DomTipoDesktop - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoDesktop.
- DomTipoDocumento - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoDocumento.
- DomTipoDocumentoPDF - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoDocumentoPDF.
- DomTipoEmail - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoEmail.
- DomTipoEndereco - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoEndereco.
- DomTipoEstabelecimento - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoEstabelecimento.
- DomTipoEventoPagSeguro - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoEventoPagSeguro.
- DomTipoFormaPagamento - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoFormaPagamento.
- DomTipoFormaPagto - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoFormaPagto.
- DomTipoFormulario - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoFormulario.
- DomTipoFuncao - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoFuncao.
- DomTipoLicenca - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoLicenca.
- DomTipoLogradouro - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoLogradouro.
- DomTipoMenu - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoMenu.
- DomTipoMigracao - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoMigracao.
- DomTipoMotivo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoMotivo.
- DomTipoPagamento - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoPagamento.
- DomTipoPagamentoAux - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoPagamentoAux.
- DomTipoPagtoPagSeguro - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoPagtoPagSeguro.
- DomTipoPagtoPrazoPagSeguro - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoPagtoPrazoPagSeguro.
- DomTipoPagtoPreposto - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoPagtoPreposto.
- DomTipoPagtoRecebe - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoPagtoRecebe.
- DomTipoPessoa - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoPessoa.
- DomTipoPgtoRamo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoPgtoRamo.
- DomTipoProduto - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoProduto.
- DomTipoRelatorio - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoRelatorio.
- DomTipoResposta - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoResposta.
- DomTipoSicsWin - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoSicsWin.
- DomTipoSistema - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoSistema.
- DomTipoSistemaAderir - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoSistemaAderir.
- DomTipoSistemaAux - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoSistemaAux.
- DomTipoTRNPagSeguro - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoTRNPagSeguro.
- DomTipoTarefa - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoTarefa.
- DomTipoTela - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoTela.
- DomTipoTelefone - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoTelefone.
- DomTipoUsuario - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTipoUsuario.
- DomTms - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTms.
- DomTpoUsr - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTpoUsr.
- DomTpoUsrWebSics - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTpoUsrWebSics.
- DomTransacao - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTransacao.
- DomTxt - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomTxt.
- DomUFCombox - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomUFCombox.
- DomURLSics - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomURLSics.
- DomUnidadeTempo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomUnidadeTempo.
- DomUsoFax - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomUsoFax.
- DomUsr - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomUsr.
- DomValor - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomValor.
- DomVersion - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomVersion.
- DomVlr - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomVlr.
- DomVlr2 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomVlr2.
- DomWindow - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DomWindow.
- Domdate - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para Domdate.
- K2BAfterTrnNavigation - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BAfterTrnNavigation.
- K2BBtnToolTip - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BBtnToolTip.
- K2BComponentType - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BComponentType.
- K2BDateTime - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BDateTime.
- K2BDescription - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BDescription.
- K2BEventDate - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BEventDate.
- K2BEventDescription - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BEventDescription.
- K2BFSG.RepositoryPassword - origem: K2B; modulo: K2BFSG; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para RepositoryPassword.
- K2BFSGCaptcha - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BFSGCaptcha.
- K2BFSGConstants - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BFSGConstants.
- K2BFilterType - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BFilterType.
- K2BGeolocation - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BGeolocation.
- K2BGridPages - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BGridPages.
- K2BHttpMethod - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BHttpMethod.
- K2BId - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BId.
- K2BImage - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BImage.
- K2BNumber - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BNumber.
- K2BNumberOne - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BNumberOne.
- K2BObservations - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BObservations.
- K2BPage - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BPage.
- K2BPort - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BPort.
- K2BPrice - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BPrice.
- K2BRating - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BRating.
- K2BSDMenuIcon - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BSDMenuIcon.
- K2BSDMenuPgmName - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BSDMenuPgmName.
- K2BSDMenuTitle - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BSDMenuTitle.
- K2BSearchCriteria - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BSearchCriteria.
- K2BSearchResultDescription - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BSearchResultDescription.
- K2BSesData - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BSesData.
- K2BSesItem - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BSesItem.
- K2BSesKey - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BSesKey.
- K2BStandardActivityType - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BStandardActivityType.
- K2BSubTitle - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BSubTitle.
- K2BSummary - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BSummary.
- K2BSymbols - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BSymbols.
- K2BT_AttributeName - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_AttributeName.
- K2BT_AttributeValue - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_AttributeValue.
- K2BT_BlueprintErrorCode - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_BlueprintErrorCode.
- K2BT_BlueprintRegionStatus - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_BlueprintRegionStatus.
- K2BT_OverflowActionPosition - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_OverflowActionPosition.
- K2BT_RegionStatus - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_RegionStatus.
- K2BTabCode - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BTabCode.
- K2BTenantCode - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BTenantCode.
- K2BThemeClasses - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BThemeClasses.
- K2BTools.AttributeValueType - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para AttributeValueType.
- K2BTools.Blob - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para Blob.
- K2BTools.Comments.K2BT_CommentEventTypes - origem: K2B; modulo: K2BTools.Comments; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_CommentEventTypes.
- K2BTools.Comments.K2BT_CommentThreadState - origem: K2B; modulo: K2BTools.Comments; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_CommentThreadState.
- K2BTools.Comments.K2BT_CommentWebNotificationIds - origem: K2B; modulo: K2BTools.Comments; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_CommentWebNotificationIds.
- K2BTools.Comments.K2BT_MessageText - origem: K2B; modulo: K2BTools.Comments; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_MessageText.
- K2BTools.ControlTypes.Datepicker.DayStatus - origem: K2B; modulo: K2BTools.ControlTypes.Datepicker; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DayStatus.
- K2BTools.ControlTypes.SplitDatepicker.DateFieldOrder - origem: K2B; modulo: K2BTools.ControlTypes.SplitDatepicker; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DateFieldOrder.
- K2BTools.ControlTypes.SplitDatepicker.ErrorCodes - origem: K2B; modulo: K2BTools.ControlTypes.SplitDatepicker; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para ErrorCodes.
- K2BTools.ControlTypes.SplitDatepicker.FieldControlType - origem: K2B; modulo: K2BTools.ControlTypes.SplitDatepicker; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para FieldControlType.
- K2BTools.ControlTypes.SplitDatepicker.HourFormat - origem: K2B; modulo: K2BTools.ControlTypes.SplitDatepicker; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para HourFormat.
- K2BTools.ControlTypes.SplitDatepicker.ShowMonthAs - origem: K2B; modulo: K2BTools.ControlTypes.SplitDatepicker; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para ShowMonthAs.
- K2BTools.ControlTypes.Suggest.ClientSideFilteringValues - origem: K2B; modulo: K2BTools.ControlTypes.Suggest; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para ClientSideFilteringValues.
- K2BTools.Controls.Calendar.ContentViewOption - origem: K2B; modulo: K2BTools.Controls.Calendar; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para ContentViewOption.
- K2BTools.Controls.Calendar.WeekStartDay - origem: K2B; modulo: K2BTools.Controls.Calendar; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para WeekStartDay.
- K2BTools.Controls.DynamicForm.ChildType - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para ChildType.
- K2BTools.Controls.DynamicForm.ExtFormType - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para ExtFormType.
- K2BTools.Controls.DynamicForm.FormStructureType - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para FormStructureType.
- K2BTools.Controls.DynamicForm.ItemType - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para ItemType.
- K2BTools.Controls.DynamicForm.StructType - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para StructType.
- K2BTools.Controls.Pill.ContentColumn - origem: K2B; modulo: K2BTools.Controls.Pill; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para ContentColumn.
- K2BTools.DesignSystemOptions - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DesignSystemOptions.
- K2BTools.DesignSystemOptionsDefaultValue - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para DesignSystemOptionsDefaultValue.
- K2BTools.FilePath - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para FilePath.
- K2BTools.GUID - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para GUID.
- K2BTools.GeneXusGenerator - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para GeneXusGenerator.
- K2BTools.K2BT_Boolean - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_Boolean.
- K2BTools.K2BT_Code - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_Code.
- K2BTools.K2BT_Datetime - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_Datetime.
- K2BTools.K2BT_DatetimeWithMilliseconds - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_DatetimeWithMilliseconds.
- K2BTools.K2BT_DesktopNotificationPermission - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_DesktopNotificationPermission.
- K2BTools.K2BT_EntityInstanceReference - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_EntityInstanceReference.
- K2BTools.K2BT_EntityName - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_EntityName.
- K2BTools.K2BT_GridName - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_GridName.
- K2BTools.K2BT_LanguageCode - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_LanguageCode.
- K2BTools.K2BT_LargeId - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_LargeId.
- K2BTools.K2BT_MediumId - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_MediumId.
- K2BTools.K2BT_Name - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_Name.
- K2BTools.K2BT_NotificationMessage - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_NotificationMessage.
- K2BTools.K2BT_WebNotificationIds - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_WebNotificationIds.
- K2BTools.Meetings.MeetingsConstants - origem: K2B; modulo: K2BTools.Meetings; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para MeetingsConstants.
- K2BTools.MenuLevelShowAs - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para MenuLevelShowAs.
- K2BTools.Notifications.K2BT_ActiveEventsPolicy - origem: K2B; modulo: K2BTools.Notifications; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_ActiveEventsPolicy.
- K2BTools.Notifications.K2BT_DeliveryStatus - origem: K2B; modulo: K2BTools.Notifications; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_DeliveryStatus.
- K2BTools.Notifications.K2BT_DesktopNotificationParameterNames - origem: K2B; modulo: K2BTools.Notifications; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_DesktopNotificationParameterNames.
- K2BTools.Notifications.K2BT_EmailMessageCodes - origem: K2B; modulo: K2BTools.Notifications; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_EmailMessageCodes.
- K2BTools.Notifications.K2BT_EmailParameterNames - origem: K2B; modulo: K2BTools.Notifications; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_EmailParameterNames.
- K2BTools.Notifications.K2BT_EventDistributionType - origem: K2B; modulo: K2BTools.Notifications; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_EventDistributionType.
- K2BTools.Notifications.K2BT_EventStatus - origem: K2B; modulo: K2BTools.Notifications; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_EventStatus.
- K2BTools.Notifications.K2BT_EventTypeUserRelation - origem: K2B; modulo: K2BTools.Notifications; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_EventTypeUserRelation.
- K2BTools.Notifications.K2BT_NotificationCause - origem: K2B; modulo: K2BTools.Notifications; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_NotificationCause.
- K2BTools.Notifications.K2BT_NotificationErrors - origem: K2B; modulo: K2BTools.Notifications; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_NotificationErrors.
- K2BTools.Notifications.K2BT_NotificationState - origem: K2B; modulo: K2BTools.Notifications; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_NotificationState.
- K2BTools.Notifications.K2BT_ParameterValue - origem: K2B; modulo: K2BTools.Notifications; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_ParameterValue.
- K2BTools.Notifications.K2BT_RelevantDataValue - origem: K2B; modulo: K2BTools.Notifications; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_RelevantDataValue.
- K2BTools.Notifications.K2BT_SMSNotificationMessageCodes - origem: K2B; modulo: K2BTools.Notifications; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_SMSNotificationMessageCodes.
- K2BTools.Notifications.K2BT_SMSParameterNames - origem: K2B; modulo: K2BTools.Notifications; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_SMSParameterNames.
- K2BTools.Notifications.K2BT_StandardDeliveryMediaCodes - origem: K2B; modulo: K2BTools.Notifications; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_StandardDeliveryMediaCodes.
- K2BTools.Notifications.K2BT_WebNotificationMessageCodes - origem: K2B; modulo: K2BTools.Notifications; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BT_WebNotificationMessageCodes.
- K2BTools.TextFilter - origem: K2B; modulo: K2BTools; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para TextFilter.
- K2BTools.TransactionUtils.AfterCancelEventName - origem: K2B; modulo: K2BTools.TransactionUtils; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para AfterCancelEventName.
- K2BTools.TransactionUtils.AfterConfirmEventName - origem: K2B; modulo: K2BTools.TransactionUtils; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para AfterConfirmEventName.
- K2BTools.UserPreferences.ProgramName_Filter - origem: K2B; modulo: K2BTools.UserPreferences; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para ProgramName_Filter.
- K2BTools.UserPreferences.RuleType - origem: K2B; modulo: K2BTools.UserPreferences; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para RuleType.
- K2BTools.UserPreferences.TenantCode_Filter - origem: K2B; modulo: K2BTools.UserPreferences; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para TenantCode_Filter.
- K2BTools.UserPreferences.UserCode_Filter - origem: K2B; modulo: K2BTools.UserPreferences; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para UserCode_Filter.
- K2BToolsMessageType - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BToolsMessageType.
- K2BTrnMode - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BTrnMode.
- K2BTrnReturnMode - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BTrnReturnMode.
- K2BTrnTitle - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BTrnTitle.
- K2BUserCode - origem: K2B; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para K2BUserCode.
- MensagemErro - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para MensagemErro.
- Nome - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para Nome.
- SecGAMFunctionalityKey - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para SecGAMFunctionalityKey.
- dmGECep - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para dmGECep.
- dmGECnpj - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para dmGECnpj.
- dmGEComplemento - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para dmGEComplemento.
- dmGEDDI - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para dmGEDDI.
- dmGEDescricao100 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para dmGEDescricao100.
- dmGEDescricao50 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para dmGEDescricao50.
- dmGEEndCompleto - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para dmGEEndCompleto.
- dmGEFlagLocal - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para dmGEFlagLocal.
- dmGEHoraMinuto - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para dmGEHoraMinuto.
- dmGEISO - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para dmGEISO.
- dmGENome - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para dmGENome.
- dmGENumero40 - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para dmGENumero40.
- dmGESexo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para dmGESexo.
- dmGESigla - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para dmGESigla.
- dmGETipoUsuario - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para dmGETipoUsuario.
- dmGEUFId - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para dmGEUFId.
- dmGEUf - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para dmGEUf.
- dmGEUsuarioStatus - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Padronizacao de tipo e validacao compartilhada para dmGEUsuarioStatus.

### Entity Services (52)
- K2BEntityServicesBairro - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Bairro.
- K2BEntityServicesCEP - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade CEP.
- K2BEntityServicesCNAE - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade CNAE.
- K2BEntityServicesCadGrupoEconomico - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade CadGrupoEconomico.
- K2BEntityServicesCidade - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Cidade.
- K2BEntityServicesCliente - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Cliente.
- K2BEntityServicesClienteConfig - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade ClienteConfig.
- K2BEntityServicesClienteContato - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade ClienteContato.
- K2BEntityServicesClienteEndereco - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade ClienteEndereco.
- K2BEntityServicesClienteLog - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade ClienteLog.
- K2BEntityServicesComposicao - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Composicao.
- K2BEntityServicesComposicaoProduto - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade ComposicaoProduto.
- K2BEntityServicesCriacaoBanco - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade CriacaoBanco.
- K2BEntityServicesCupom - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Cupom.
- K2BEntityServicesEmpresa - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Empresa.
- K2BEntityServicesEndereco - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Endereco.
- K2BEntityServicesEstado - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Estado.
- K2BEntityServicesFormaPagamento - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade FormaPagamento.
- K2BEntityServicesGrupo - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Grupo.
- K2BEntityServicesLicenca - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Licenca.
- K2BEntityServicesListaPreco - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade ListaPreco.
- K2BEntityServicesLogradouro - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Logradouro.
- K2BEntityServicesMenu - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Menu.
- K2BEntityServicesModulo - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Modulo.
- K2BEntityServicesMotivoPerda - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade MotivoPerda.
- K2BEntityServicesOrigemMercadoria - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade OrigemMercadoria.
- K2BEntityServicesPais - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Pais.
- K2BEntityServicesParametros - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Parametros.
- K2BEntityServicesPedido - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Pedido.
- K2BEntityServicesProduto - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Produto.
- K2BEntityServicesProdutoPreco - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade ProdutoPreco.
- K2BEntityServicesRamoAtividade - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade RamoAtividade.
- K2BEntityServicesRegiao - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Regiao.
- K2BEntityServicesSistema - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Sistema.
- K2BEntityServicesTipoLogradouro - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade TipoLogradouro.
- K2BEntityServicesTipoProduto - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade TipoProduto.
- K2BEntityServicesTituloLogradouro - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade TituloLogradouro.
- K2BEntityServicesUsuario - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Usuario.
- K2BEntityServicesVendedor - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Vendedor.
- K2BEntityServicesVendedorContato - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade VendedorContato.
- K2BEntityServicesVendedorEndereco - origem: K2B; modulo: <sem-modulo>; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade VendedorEndereco.
- K2BTools.Notifications.K2BEntityServicesApplicationEvent - origem: K2B; modulo: K2BTools.Notifications; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade ApplicationEvent.
- K2BTools.Notifications.K2BEntityServicesDeliveryMedia - origem: K2B; modulo: K2BTools.Notifications; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade DeliveryMedia.
- K2BTools.Notifications.K2BEntityServicesEventType - origem: K2B; modulo: K2BTools.Notifications; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade EventType.
- K2BTools.Notifications.K2BEntityServicesEventTypeDeliveryMedia - origem: K2B; modulo: K2BTools.Notifications; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade EventTypeDeliveryMedia.
- K2BTools.Notifications.K2BEntityServicesEventTypeMessageTemplate - origem: K2B; modulo: K2BTools.Notifications; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade EventTypeMessageTemplate.
- K2BTools.Notifications.K2BEntityServicesNotification - origem: K2B; modulo: K2BTools.Notifications; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Notification.
- K2BTools.Notifications.K2BEntityServicesSubscription - origem: K2B; modulo: K2BTools.Notifications; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade Subscription.
- K2BTools.UserPreferences.K2BEntityServicesGridConfiguration - origem: K2B; modulo: K2BTools.UserPreferences; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade GridConfiguration.
- K2BTools.UserPreferences.K2BEntityServicesGridView - origem: K2B; modulo: K2BTools.UserPreferences; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade GridView.
- K2BTools.UserPreferences.K2BEntityServicesRowsPerPage - origem: K2B; modulo: K2BTools.UserPreferences; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade RowsPerPage.
- K2BTools.UserPreferences.K2BEntityServicesVisibleColumnRule - origem: K2B; modulo: K2BTools.UserPreferences; familia: pattern de servicos de entidade; papel: Metadados K2B Entity Services para a entidade VisibleColumnRule.

### External Object (5)
- General.GlobalEvents - origem: custom; modulo: General; familia: biblioteca externa; papel: Objeto do projeto relacionado a External Object for defining and executing Events within Application.
- K2BT_JavascriptWindowObject - origem: K2B; modulo: <sem-modulo>; familia: biblioteca externa; papel: Objeto do projeto relacionado a K2 BT_Javascript Window Object.
- K2BToolsCaptchaProvider - origem: K2B; modulo: <sem-modulo>; familia: biblioteca externa; papel: Objeto do projeto relacionado a K2BToolsCaptchaProvider.
- K2BToolsEncoder - origem: K2B; modulo: <sem-modulo>; familia: biblioteca externa; papel: Objeto do projeto relacionado a K2BToolsEncoder.
- s3extension - origem: custom; modulo: <sem-modulo>; familia: biblioteca externa; papel: Objeto do projeto relacionado a s3extension.

### File (22)
- K2BToolsCaptchaNS - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools Captcha NS.
- K2BToolsCaptcha_jar - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools Captcha_jar.
- K2BToolsCommon_dll - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools Common_dll.
- K2BToolsCommon_jar - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools Common_jar.
- K2BTools_Captcha_dll - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools_Captcha_dll.
- Lato-Black - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Lato- Black.
- Lato-BlackItalic - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Lato- Black Italic.
- Lato-Bold - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Lato- Bold.
- Lato-BoldItalic - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Lato- Bold Italic.
- Lato-Italic - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Lato- Italic.
- Lato-Light - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Lato- Light.
- Lato-LightItalic - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Lato- Light Italic.
- Lato-Regular - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Lato- Regular.
- Lato-Thin - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Lato- Thin.
- Lato-ThinItalic - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Lato- Thin Italic.
- Origem_mercadoria_csv - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Origem_mercadoria_csv.
- criacao_banco_bat - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por criacao_banco_bat.
- criacao_banco_sql - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por criacao_banco_sql.
- encoder-1_2_jar - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por encoder-1_2_jar.
- index_htm - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por index_htm.
- meupsql - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por meupsql.
- s3extension_dll - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por s3extension_dll.

### Folder (108)
- API - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para API.
- Cadastros - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Cadastros.
- ComponentContext - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Component Context.
- Components - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Components.
- DataProvider - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Data Provider.
- DataView - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Data View.
- DatetimeRangeProviders - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Datetime Range Providers.
- DesignerLayouts - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Designer Layouts.
- ExternalObject - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para External Object.
- FileUploadUserControl - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para File Upload User Control.
- FilterSummary - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Filter Summary.
- GAM_Common - origem: GAM; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para GAM_Common.
- GAM_Examples - origem: GAM; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para GAM Components.
- GAM_Frontend - origem: GAM; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para GAM_Frontend.
- General.Services.Notifications - origem: custom; modulo: General.Services; familia: organizacao; papel: Agrupador logico para Notifications.
- General.Services.Synchronization - origem: custom; modulo: General.Services; familia: organizacao; papel: Agrupador logico para Synchronization.
- GridStateSaveAndRestore - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para GridStateSaveAndRestore.
- HTMLEncoder - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para HTMLEncoder.
- Implantacao - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Implantação.
- K2BCollectionHelper - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BCollection Helper.
- K2BDateFilters - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BDate Filters.
- K2BEntityServicesBasicObjects - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BEntity Services Basic Objects.
- K2BFSG.Application - origem: K2B; modulo: K2BFSG; familia: organizacao; papel: Agrupador logico para Application.
- K2BFSG.AuthenticationType - origem: K2B; modulo: K2BFSG; familia: organizacao; papel: Agrupador logico para Authentication Type.
- K2BFSG.ConfigurationBackend - origem: K2B; modulo: K2BFSG; familia: organizacao; papel: Agrupador logico para Configuration Backend.
- K2BFSG.EventSubscriptions - origem: K2B; modulo: K2BFSG; familia: organizacao; papel: Agrupador logico para Event Subscriptions.
- K2BFSG.Frontend - origem: K2B; modulo: K2BFSG; familia: organizacao; papel: Agrupador logico para Frontend.
- K2BFSG.GAMPropertyHelper - origem: K2B; modulo: K2BFSG; familia: organizacao; papel: Agrupador logico para GAMProperty Helper.
- K2BFSG.Helpers - origem: K2B; modulo: K2BFSG; familia: organizacao; papel: Agrupador logico para Helpers.
- K2BFSG.K2BMenu - origem: K2B; modulo: K2BFSG; familia: organizacao; papel: Agrupador logico para K2 BMenu.
- K2BFSG.K2BMenuPersistence - origem: K2B; modulo: K2BFSG; familia: organizacao; papel: Agrupador logico para K2 BMenu Persistence.
- K2BFSG.Login - origem: K2B; modulo: K2BFSG; familia: organizacao; papel: Agrupador logico para Login.
- K2BFSG.ModuleCustomization - origem: K2B; modulo: K2BFSG; familia: organizacao; papel: Agrupador logico para Module Customization.
- K2BFSG.Repository - origem: K2B; modulo: K2BFSG; familia: organizacao; papel: Agrupador logico para Repository.
- K2BFSG.RepositoryConnections - origem: K2B; modulo: K2BFSG; familia: organizacao; papel: Agrupador logico para Repository Connections.
- K2BFSG.Role - origem: K2B; modulo: K2BFSG; familia: organizacao; papel: Agrupador logico para Role.
- K2BFSG.SecurityPolicy - origem: K2B; modulo: K2BFSG; familia: organizacao; papel: Agrupador logico para Security Policy.
- K2BFSG.User - origem: K2B; modulo: K2BFSG; familia: organizacao; papel: Agrupador logico para User.
- K2BGridConfiguration - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BGrid Configuration.
- K2BMenuBasicObjects - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BMenu Basic Objects.
- K2BPromptBasicObjects - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BPrompt Basic Objects.
- K2BRowsPerPage - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BRows Per Page.
- K2BTools - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2BTools.
- K2BTools.Comments.API - origem: K2B; modulo: K2BTools.Comments; familia: organizacao; papel: Agrupador logico para API.
- K2BTools.Comments.Notifications - origem: K2B; modulo: K2BTools.Comments; familia: organizacao; papel: Agrupador logico para Notifications.
- K2BTools.Comments.WebSocketHandling - origem: K2B; modulo: K2BTools.Comments; familia: organizacao; papel: Agrupador logico para Web Socket Handling.
- K2BTools.Controls.DynamicForm.Conditions - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: organizacao; papel: Agrupador logico para Conditions.
- K2BTools.Controls.DynamicForm.StructureMutations - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: organizacao; papel: Agrupador logico para Structure Mutations.
- K2BTools.Controls.DynamicForm.Validation - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: organizacao; papel: Agrupador logico para Validation.
- K2BTools.Controls.DynamicForm.ValuesHandling - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: organizacao; papel: Agrupador logico para Values Handling.
- K2BTools.DesignSystems.Aries.BasicLayouts - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: organizacao; papel: Agrupador logico para Basic Layouts.
- K2BTools.DesignSystems.Aries.MasterPages - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: organizacao; papel: Agrupador logico para Master Pages.
- K2BTools.DesignSystems.Aries.Search - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: organizacao; papel: Agrupador logico para Search.
- K2BTools.DesignSystems.Common.Dashboard - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: organizacao; papel: Agrupador logico para Dashboard.
- K2BTools.DesignSystems.Common.DateFormatters - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: organizacao; papel: Agrupador logico para Date Formatters.
- K2BTools.DesignSystems.Common.DesignerLayouts - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: organizacao; papel: Agrupador logico para Designer Layouts.
- K2BTools.DesignSystems.Common.Detail - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: organizacao; papel: Agrupador logico para Detail.
- K2BTools.DesignSystems.Common.GenericGrids - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: organizacao; papel: Agrupador logico para Generic Grids.
- K2BTools.IntegrationProcedures.ExtensibilityForms - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: organizacao; papel: Agrupador logico para Extensibility Forms.
- K2BTools.IntegrationProcedures.GridViews - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: organizacao; papel: Agrupador logico para Grid Views.
- K2BTools.IntegrationProcedures.Modules - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: organizacao; papel: Agrupador logico para Modules.
- K2BTools.IntegrationProcedures.Notifications - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: organizacao; papel: Agrupador logico para Notifications.
- K2BTools.IntegrationProcedures.SMS - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: organizacao; papel: Agrupador logico para SMS.
- K2BTools.IntegrationProcedures.Security - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: organizacao; papel: Agrupador logico para Security.
- K2BTools.IntegrationProcedures.ServerSocket - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: organizacao; papel: Agrupador logico para Server Socket.
- K2BTools.IntegrationProcedures.UsersData - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: organizacao; papel: Agrupador logico para Users Data.
- K2BTools.Meetings.API - origem: K2B; modulo: K2BTools.Meetings; familia: organizacao; papel: Agrupador logico para API.
- K2BTools.Meetings.Configuration - origem: K2B; modulo: K2BTools.Meetings; familia: organizacao; papel: Agrupador logico para Configuration.
- K2BTools.Meetings.Jitsi - origem: K2B; modulo: K2BTools.Meetings; familia: organizacao; papel: Agrupador logico para Jitsi.
- K2BTools.Meetings.Model - origem: K2B; modulo: K2BTools.Meetings; familia: organizacao; papel: Agrupador logico para Model.
- K2BTools.Meetings.Twilio - origem: K2B; modulo: K2BTools.Meetings; familia: organizacao; papel: Agrupador logico para Twilio.
- K2BTools.Meetings.Utils - origem: K2B; modulo: K2BTools.Meetings; familia: organizacao; papel: Agrupador logico para Utils.
- K2BTools.Notifications.API - origem: K2B; modulo: K2BTools.Notifications; familia: organizacao; papel: Agrupador logico para API.
- K2BTools.Notifications.Configuration - origem: K2B; modulo: K2BTools.Notifications; familia: organizacao; papel: Agrupador logico para Configuration.
- K2BTools.Notifications.DataInitialization - origem: K2B; modulo: K2BTools.Notifications; familia: organizacao; papel: Agrupador logico para Data Initialization.
- K2BTools.Notifications.DeliveryMediaLogic - origem: K2B; modulo: K2BTools.Notifications; familia: organizacao; papel: Agrupador logico para Delivery Media Logic.
- K2BTools.Notifications.DesktopNotification - origem: K2B; modulo: K2BTools.Notifications; familia: organizacao; papel: Agrupador logico para Desktop Notification.
- K2BTools.Notifications.Email - origem: K2B; modulo: K2BTools.Notifications; familia: organizacao; papel: Agrupador logico para Email.
- K2BTools.Notifications.EndUserUI - origem: K2B; modulo: K2BTools.Notifications; familia: organizacao; papel: Agrupador logico para End User UI.
- K2BTools.Notifications.EventHandling - origem: K2B; modulo: K2BTools.Notifications; familia: organizacao; papel: Agrupador logico para Event Handling.
- K2BTools.Notifications.EventsModel - origem: K2B; modulo: K2BTools.Notifications; familia: organizacao; papel: Agrupador logico para Events Model.
- K2BTools.Notifications.SMS - origem: K2B; modulo: K2BTools.Notifications; familia: organizacao; papel: Agrupador logico para SMS.
- K2BTools.Notifications.ServerSocket - origem: K2B; modulo: K2BTools.Notifications; familia: organizacao; papel: Agrupador logico para Server Socket.
- K2BTools.Notifications.SubscriptionHandling - origem: K2B; modulo: K2BTools.Notifications; familia: organizacao; papel: Agrupador logico para Subscription Handling.
- K2BTools.Notifications.Web - origem: K2B; modulo: K2BTools.Notifications; familia: organizacao; papel: Agrupador logico para Web.
- K2BTools.UserPreferences.GridColumnsPersistence - origem: K2B; modulo: K2BTools.UserPreferences; familia: organizacao; papel: Agrupador logico para Grid Columns Persistence.
- K2BTools.UserPreferences.GridRowsPerPagePersistence - origem: K2B; modulo: K2BTools.UserPreferences; familia: organizacao; papel: Agrupador logico para Grid Rows Per Page Persistence.
- K2BTools.UserPreferences.GridViews - origem: K2B; modulo: K2BTools.UserPreferences; familia: organizacao; papel: Agrupador logico para Grid Views.
- K2BToolsMenu - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BTools Menu.
- K2BToolsMessageQueue - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BTools Message Queue.
- K2BToolsSearch - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BTools Search.
- K2BWizard - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BWizard.
- Paging - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Paging.
- Procedures - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Procedures.
- SDT - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para SDT.
- Security - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Security.
- Session - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Session Management.
- Stack - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Stack Management.
- SubTipo - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Sub Tipo.
- TabbedView - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Tabbed View.
- TrnContext - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para TrnContext.
- User - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para User.
- Usercontrols - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Usercontrols.
- WWPBaseObjects.Auditing - origem: WWP; modulo: WWPBaseObjects; familia: organizacao; papel: Agrupador logico para Auditing.
- WWPBaseObjects.ContextManagement - origem: WWP; modulo: WWPBaseObjects; familia: organizacao; papel: Agrupador logico para Context Management.
- WWPBaseObjects.DVB_DropDownOptions - origem: WWP; modulo: WWPBaseObjects; familia: organizacao; papel: Agrupador logico para DVB_Drop Down Options.
- WebComponents - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Web Components.
- WebPanels - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Web Panels.

### Generator (1)
- Default - origem: custom; modulo: <sem-modulo>; familia: infraestrutura; papel: Objeto do projeto relacionado a Default.

### Image (234)
- CardPhotoActions_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Card Photo Actions_Preview.
- CardPhotoCompact_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Card Photo Compact_Preview.
- DashboardKPIComponent1_Color1_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Dashboard KPIComponent1_Color1_Preview.
- DashboardKPIComponent1_Color2_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Dashboard KPIComponent1_Color2_Preview.
- DashboardKPIComponent1_Color3_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Dashboard KPIComponent1_Color3_Preview.
- DashboardKPIComponent1_Color4_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Dashboard KPIComponent1_Color4_Preview.
- DashboardKPIComponent1_Color5_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Dashboard KPIComponent1_Color5_Preview.
- DashboardKPIComponent2_Color1_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Dashboard KPIComponent2_Color1_Preview.
- DashboardKPIComponent2_Color2_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Dashboard KPIComponent2_Color2_Preview.
- DashboardKPIComponent2_Color3_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Dashboard KPIComponent2_Color3_Preview.
- DashboardKPIComponent2_Color4_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Dashboard KPIComponent2_Color4_Preview.
- DashboardKPIComponent2_Color5_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Dashboard KPIComponent2_Color5_Preview.
- DashboardKPIComponent3_Color1_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Dashboard KPIComponent3_Color1_Preview.
- DashboardKPIComponent3_Color2_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Dashboard KPIComponent3_Color2_Preview.
- DashboardKPIComponent3_Color3_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Dashboard KPIComponent3_Color3_Preview.
- DashboardKPIComponent3_Color4_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Dashboard KPIComponent3_Color4_Preview.
- DashboardKPIComponent3_Color5_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Dashboard KPIComponent3_Color5_Preview.
- DashboardKPIComponent4_Color1_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Dashboard KPIComponent4_Color1_Preview.
- DashboardKPIComponent4_Color2_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Dashboard KPIComponent4_Color2_Preview.
- DashboardKPIComponent4_Color3_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Dashboard KPIComponent4_Color3_Preview.
- DashboardKPIComponent4_Color4_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Dashboard KPIComponent4_Color4_Preview.
- DashboardKPIComponent4_Color5_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Dashboard KPIComponent4_Color5_Preview.
- DetailWithPhoto_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Detail With Photo_Preview.
- Empty_Image - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Empty_Image.
- ErrorIcon - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Error Icon.
- GAM.GAMButtonFacebook - origem: GAM; modulo: GAM; familia: ui e design system; papel: Recurso visual/UX usado por Button Facebook.
- GAM.GAMButtonGAMRemote - origem: GAM; modulo: GAM; familia: ui e design system; papel: Recurso visual/UX usado por GAMButton GAMRemote.
- GAM.GAMButtonGAMRemoteSmall - origem: GAM; modulo: GAM; familia: ui e design system; papel: Recurso visual/UX usado por Button GAM Authentication Remote small.
- GAM.GAMButtonGoogle - origem: GAM; modulo: GAM; familia: ui e design system; papel: Recurso visual/UX usado por Button Google.
- GAM.GAMButtonGoogleSmall - origem: GAM; modulo: GAM; familia: ui e design system; papel: Recurso visual/UX usado por Button Google small.
- GAM.GAMButtonTwitter - origem: GAM; modulo: GAM; familia: ui e design system; papel: Recurso visual/UX usado por Button Twitter.
- GAM.GAMButtonTwitterSmall - origem: GAM; modulo: GAM; familia: ui e design system; papel: Recurso visual/UX usado por Button Twitter small.
- GenerateFile - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Generate File.
- GenericEntityList_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Generic Entity List_Preview.
- GenericEntityWithImage_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Generic Entity With Image_Preview.
- K2BActionAdd - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2B Action Add Arrow.
- K2BActionAddAll - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2B Action Add All.
- K2BActionDelete - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BAction Delete.
- K2BActionDisplay - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2B Action Display.
- K2BActionDownload - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BAction Download.
- K2BActionInsert - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BAction Insert.
- K2BActionRefresh - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2B Action Refresh.
- K2BActionRemove - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2B actionremovearrow.
- K2BActionReport - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2B Action Report.
- K2BActionSettings - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BAction Settings.
- K2BActionTagRemove - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BAction Tag Remove.
- K2BActionUpdate - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2B Action Update.
- K2BBusinessAnalysisView - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BBusiness Analysis View.
- K2BCheckBox - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BCheck Box.
- K2BContextHelp - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BContext Help.
- K2BGAMButtonFacebookSmall - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BGAMButton Facebook Small.
- K2BGAMButtonTwitterSmall - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BGAMButton Twitter Small.
- K2BGamButtonGoogleSmall - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BGam Button Google Small.
- K2BGridView - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BGrid View.
- K2BImageActivities - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BImage Activities.
- K2BImageEntity - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BImage Entity.
- K2BImageRoles - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BImage Roles.
- K2BImageRolesSmall - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BImage Roles Small.
- K2BImageUsers - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BImage Users.
- K2BLayoutContentView - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BLayout Content View.
- K2BLogotipo - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Company logo.
- K2BLogout - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BLogout.
- K2BMenuIcon - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BMenu Icon.
- K2BMsgError - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BMsg Error.
- K2BMsgInfo - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BMsg Info.
- K2BMsgSuccess - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BMsg Success.
- K2BMsgWarning - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BMsg Warning.
- K2BMultimediaClear - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Multimedia Clear.
- K2BMultimediaEdit - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Multimedia Edit.
- K2BNotAuthorizedIcon - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BNot Authorized Icon.
- K2BNotificationMarkRead - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BNotification Mark Read.
- K2BNotificationsActive - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BNotifications Active.
- K2BNotificationsInactive - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BNotifications Inactive.
- K2BPageFirst - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BPage First.
- K2BPageFirstDisabled - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2B Page First Disabled.
- K2BPageLast - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2B Page Last.
- K2BPageLastDisabled - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2B Page Last Disabled.
- K2BPageNext - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BPage Next.
- K2BPageNextDisabled - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2B Page Next Disabled.
- K2BPagePrevious - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2B Page Previous.
- K2BPagePreviousDisabled - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2B Page Previous Disabled.
- K2BPlaceHolderAudio - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Place Holder Audio.
- K2BPlaceHolderImage - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Place Holder Image.
- K2BPlaceHolderVideo - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Place Holder Video.
- K2BT_AddFormItem - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Add Form Item.
- K2BT_AddSubstructure - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Add Substructure.
- K2BT_AssistantLogo - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Assistant Logo.
- K2BT_AssistantLogoWhite - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Assistant Logo White.
- K2BT_BaseColorPickerSelected - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Base Color Picker Selected.
- K2BT_Calendar_White - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Calendar_White.
- K2BT_CardWithSummaryVariant1 - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Card With Summary Variant1.
- K2BT_CardWithSummary_Preview - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Card With Summary_Preview.
- K2BT_ChatActiveBubbleAnswer - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Chat Active Bubble Answer.
- K2BT_ChatActiveBubbleBottom - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Chat Active Bubble Bottom.
- K2BT_ChatActiveBubbleQuestion - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Chat Active Bubble Question.
- K2BT_ChatActiveBubbleTop - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Chat Active Bubble Top.
- K2BT_ChatInactiveBubbleAnswer - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Chat Inactive Bubble Answer.
- K2BT_ChatInactiveBubbleBottom - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Chat Inactive Bubble Bottom.
- K2BT_ChatInactiveBubbleQuestion - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Chat Inactive Bubble Question.
- K2BT_ChatInactiveBubbleTop - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Chat Inactive Bubble Top.
- K2BT_CheckallChecked - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Checkall Checked.
- K2BT_CheckallNotChecked - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Checkall Not Checked.
- K2BT_CheckboxChecked - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Checkbox Checked.
- K2BT_CheckboxNotChecked - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Checkbox Not Checked.
- K2BT_ColumnFilter - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Column Filter.
- K2BT_ColumnFilterActive - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Column Filter Active.
- K2BT_CommentMoreActions - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Comment More Actions.
- K2BT_CommentReply - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Comment Reply.
- K2BT_CommentResolve - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Comment Resolve.
- K2BT_DeleteRow - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Delete Row.
- K2BT_DetailPopOver_Preview - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Detail Pop Over_Preview.
- K2BT_DetailVariant1_Preview - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Detail Variant1_Preview.
- K2BT_DetailVariant2_Preview - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Detail Variant2_Preview.
- K2BT_DontLikeActive - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Dont Like Active.
- K2BT_DontLikeInactive - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Dont Like Inactive.
- K2BT_EmptyPerson - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Empty Person.
- K2BT_EmptyPhoto - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Empty Photo.
- K2BT_EmptyStateImage - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Image4.
- K2BT_EmptyUser - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Empty User.
- K2BT_English_Flag - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_English_Flag.
- K2BT_EnhancedComboPlaceholder - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Enhanced Combo Placeholder.
- K2BT_Filters - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Filters.
- K2BT_Forecast_Color4 - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Forecast_Color4.
- K2BT_Forecast_White - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Forecast_White.
- K2BT_GridSettings - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Grid Settings.
- K2BT_ImagePlaceholder - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Image Placeholder.
- K2BT_IncludeMeetingOff - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Include Meeting Off.
- K2BT_IncludeMeetingOn - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Include Meeting On.
- K2BT_JoinMeeting - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Join Meeting.
- K2BT_KanbanViewEmptyState - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Kanban View Empty State.
- K2BT_KanbanViewSelector - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Kanban View Selector.
- K2BT_LikeActive - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Like Active.
- K2BT_LikeInactive - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Like Inactive.
- K2BT_Loading - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Loading IA.
- K2BT_Location - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Location.
- K2BT_LoginBackground - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Login Background.
- K2BT_MasterPage2_MenuSelectedOptionAfter - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Master Page2_Menu Selected Option After.
- K2BT_MasterPage2_MenuSelectedOptionBefore - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Master Page2_Menu Selected Option Before.
- K2BT_MenuToggleButton - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Image4.
- K2BT_MoveDown - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Move Down.
- K2BT_MoveUp - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Move Up.
- K2BT_NewItem_Color3 - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_New Item_Color3.
- K2BT_NewItem_White - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_New Item_White.
- K2BT_NextPage - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Next Page.
- K2BT_NextPageOverAccent - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Next Page Over Accent.
- K2BT_NotificationList_Preview - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Notification List_Preview.
- K2BT_NotificationsBell_OverContent - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Notifications Bell_dark.
- K2BT_OrderAscending - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Order Ascending.
- K2BT_OrderDescending - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Order Descending.
- K2BT_Password - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Password.
- K2BT_Phone - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Phone.
- K2BT_PillError - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Pill Error.
- K2BT_PillInfo - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Pill Info.
- K2BT_PillSuccess - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Pill Success.
- K2BT_PillWarning - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Pill Warning.
- K2BT_PlaceHolderImage - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Place Holder Image.
- K2BT_Portuguese_Flag - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Portuguese_Flag.
- K2BT_PreviewImageSample - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Preview Image Sample.
- K2BT_PreviousPage - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Previous Page.
- K2BT_PreviousPageOverAccent - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Previous Page Over Accent.
- K2BT_Search_OverContent - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Search_Over Content.
- K2BT_SeatAvailable - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Seat Available.
- K2BT_SeatSelected - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Seat Selected.
- K2BT_SeatUnavailable - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Seat Unavailable.
- K2BT_Send - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Send.
- K2BT_SimplePriceList_Preview - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Simple Price List_Preview.
- K2BT_Spanish_Flag - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Spanish_Flag.
- K2BT_StructureList_Preview - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Structure List_Preview.
- K2BT_StructurePeopleList_Preview - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Structure People List_Preview.
- K2BT_Tick_Color2 - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Tick_Black.
- K2BT_Tick_White - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Tick_White.
- K2BT_UIConfiguration - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_UIConfiguration.
- K2BT_UIConfigurationOverContent - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_UIConfiguration Dark.
- K2BT_UndeleteRow - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Undelete Row.
- K2BT_User - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_User.
- K2BT_UserMenuOpen - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_User Menu Open.
- K2BT_UserMenuOpenDark - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_User Menu Open Dark.
- K2BT_User_Color5 - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Image4.
- K2BT_User_White - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_User_White.
- K2BT_WizardCompletedStepSeparator - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Wizard Completed Step Separator.
- K2BT_WizardPendingStepSeparator - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Image4.
- K2BTabGroupNext - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTab Group Next.
- K2BTabGroupPrevious - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTab Group Previous.
- K2BTools.ReportLayouts.AfterGridExample - origem: K2B; modulo: K2BTools.ReportLayouts; familia: ui e design system; papel: Recurso visual/UX usado por After Grid Example.
- K2BTools.ReportLayouts.LineBetweenRows - origem: K2B; modulo: K2BTools.ReportLayouts; familia: ui e design system; papel: Recurso visual/UX usado por Lines Between Rows.
- K2BTools.ReportLayouts.OddEvenRows - origem: K2B; modulo: K2BTools.ReportLayouts; familia: ui e design system; papel: Recurso visual/UX usado por Odd Even Rows.
- K2BTools.ReportLayouts.OddEvenRows2 - origem: K2B; modulo: K2BTools.ReportLayouts; familia: ui e design system; papel: Recurso visual/UX usado por Odd Even Rows - 2.
- K2BTools.ReportLayouts.Simple - origem: K2B; modulo: K2BTools.ReportLayouts; familia: ui e design system; papel: Recurso visual/UX usado por Simple.
- K2BTools.Telephone - origem: K2B; modulo: K2BTools; familia: ui e design system; papel: Recurso visual/UX usado por Telephone.
- K2BTools.ToggleLightDark - origem: K2B; modulo: K2BTools; familia: ui e design system; papel: Recurso visual/UX usado por Toggle Light Dark.
- K2BTools.eMail - origem: K2B; modulo: K2BTools; familia: ui e design system; papel: Recurso visual/UX usado por e Mail.
- K2BToolsComponentCollapse - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools Component Collapse.
- K2BToolsComponentOpen - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools Component Open.
- K2BToolsDeleteSelectedItem - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools Delete Selected Item.
- K2BToolsFilterClose - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools Filter Close.
- K2BToolsFilterCollapse - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools Filter Collapse.
- K2BToolsFilterOpen - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools Filter Open.
- K2BToolsMLTransp - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools MLTransp.
- K2BToolsMainLogo - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Company logo - Reports.
- K2BToolsNoResultsFound - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools No Results Found.
- K2BTools_Comment_Notification - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools_Comment_Notification.
- K2BTools_Comments - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools_Comments.
- K2BTools_CommentsOn - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools_Comments On.
- K2BTools_NoSelection - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools_No Selection.
- K2BTools_SubscriptionOff - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools_Subscription Off.
- K2BTools_SubscriptionOn - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools_Subscription On.
- K2BUniversalSearch - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Select.
- K2BUserRegion - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BUser Region.
- K2BWizardFinished - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BWizard Finished.
- K2BWizardIcon - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BWizard Icon.
- K2B_Colapse_LineSeparator - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 B_Colapse_Line Separator.
- K2B_Open_LineSeparator - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 B_Open_Line Separator.
- LoginERPADM - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Login ERPADM.
- LoginImageTeoComErp - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Login Image Teo Com Erp.
- LogoFooter - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Logo Footer.
- LogoInterno - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Logo Interno.
- OrderBy - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Order By.
- PageFirst - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Page First.
- PageLast - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Page Last.
- PageNext - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Page Next.
- PagePrevious - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Page Previous.
- PhotoWithTitle_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Photo With Title_Preview.
- PlaceHolderImage - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Place Holder Image.
- PlaceHolderVideo - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Place Holder Video.
- SelectedItemTag_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Selected Item Tag_Preview.
- SelectedItem_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Selected Item_Preview.
- Timeline_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Timeline_Preview.
- WPDLayoutOrion_SelectionBottom_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por WPDLayout Orion_Selection Bottom_Preview.
- WPDLayoutOrion_SelectionRight_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por WPDLayout Orion_Selection Right_Preview.
- WPDLayoutOrion_SelectionTab_Preview - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por WPDLayout Orion_Selection Tab_Preview.
- WarningIcon - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Warning Icon.
- calendar - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por calendar.
- prompt - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por prompt.
- selectRow - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por select Row.

### K2BMenu (3)
- K2BFSG.FastStartGAMMenu - origem: K2B; modulo: K2BFSG; familia: menu e navegacao; papel: Definicao de menu K2B/GAM para FastStartGAMMenu.
- K2BTools.Notifications.NotificationsModuleMenu - origem: K2B; modulo: K2BTools.Notifications; familia: menu e navegacao; papel: Definicao de menu K2B/GAM para NotificationsModuleMenu.
- K2BTools.UserPreferences.UserPreferencesMainMenu - origem: K2B; modulo: K2BTools.UserPreferences; familia: menu e navegacao; papel: Definicao de menu K2B/GAM para UserPreferencesMainMenu.

### Language (1)
- Portuguese - origem: custom; modulo: <sem-modulo>; familia: infraestrutura; papel: Objeto do projeto relacionado a Portuguese.

### Module (40)
- Extensions - origem: GeneXus base; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Extensions.
- GAM - origem: GAM; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para GAM.
- GeneXus - origem: GeneXus base; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para GeneXus Core Modules.
- GeneXusCryptography - origem: GeneXus base; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para GeneXus Cryptography.
- GeneXusJWT - origem: GeneXus base; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para GeneXus JWT.
- GeneXusSecurity - origem: GeneXus base; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para GeneXus Security module is a set of interfaces used to access GAM API. This module is installed in the KB when integrated security property (GAM) is activated.  .
- GeneXusSecurityCommon - origem: GeneXus base; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para GeneXus Security Common module contains all GAM public domains. This module is installed in the KB when integrated security property (GAM) is activated..
- GeneXusUnanimo - origem: GeneXus base; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para GeneXus Unanimo.
- General - origem: custom; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para General.
- General.Services - origem: custom; modulo: General; familia: organizacao; papel: Agrupador logico para Services.
- General.UI - origem: custom; modulo: General; familia: organizacao; papel: Agrupador logico para UI.
- K2BFSG - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BFSG.
- K2BTools - origem: K2B; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para K2 BTools.
- K2BTools.Comments - origem: K2B; modulo: K2BTools; familia: organizacao; papel: Agrupador logico para Comments.
- K2BTools.ControlTypes - origem: K2B; modulo: K2BTools; familia: organizacao; papel: Agrupador logico para Control Types.
- K2BTools.ControlTypes.ColorOptionPicker - origem: K2B; modulo: K2BTools.ControlTypes; familia: organizacao; papel: Agrupador logico para Color Option Picker.
- K2BTools.ControlTypes.Datepicker - origem: K2B; modulo: K2BTools.ControlTypes; familia: organizacao; papel: Agrupador logico para Datepicker.
- K2BTools.ControlTypes.SplitDatepicker - origem: K2B; modulo: K2BTools.ControlTypes; familia: organizacao; papel: Agrupador logico para Split Datepicker.
- K2BTools.ControlTypes.Suggest - origem: K2B; modulo: K2BTools.ControlTypes; familia: organizacao; papel: Agrupador logico para Suggest.
- K2BTools.Controls - origem: K2B; modulo: K2BTools; familia: organizacao; papel: Agrupador logico para Controls.
- K2BTools.Controls.Calendar - origem: K2B; modulo: K2BTools.Controls; familia: organizacao; papel: Agrupador logico para Calendar.
- K2BTools.Controls.DynamicForm - origem: K2B; modulo: K2BTools.Controls; familia: organizacao; papel: Agrupador logico para Dynamic Form.
- K2BTools.Controls.Kanban - origem: K2B; modulo: K2BTools.Controls; familia: organizacao; papel: Agrupador logico para Kanban.
- K2BTools.Controls.Pill - origem: K2B; modulo: K2BTools.Controls; familia: organizacao; papel: Agrupador logico para Pill.
- K2BTools.Controls.Treeview - origem: K2B; modulo: K2BTools.Controls; familia: organizacao; papel: Agrupador logico para Treeview.
- K2BTools.DesignSystems - origem: K2B; modulo: K2BTools; familia: organizacao; papel: Agrupador logico para Design Systems.
- K2BTools.DesignSystems.Aries - origem: K2B; modulo: K2BTools.DesignSystems; familia: organizacao; papel: Agrupador logico para Aries.
- K2BTools.DesignSystems.Common - origem: K2B; modulo: K2BTools.DesignSystems; familia: organizacao; papel: Agrupador logico para Common.
- K2BTools.IntegrationProcedures - origem: K2B; modulo: K2BTools; familia: organizacao; papel: Agrupador logico para Integration Procedures.
- K2BTools.Meetings - origem: K2B; modulo: K2BTools; familia: organizacao; papel: Agrupador logico para Meetings.
- K2BTools.Notifications - origem: K2B; modulo: K2BTools; familia: organizacao; papel: Agrupador logico para Notifications.
- K2BTools.ReportLayouts - origem: K2B; modulo: K2BTools; familia: organizacao; papel: Agrupador logico para Report Layouts.
- K2BTools.TabbedView - origem: K2B; modulo: K2BTools; familia: organizacao; papel: Agrupador logico para Tabbed View.
- K2BTools.TransactionUtils - origem: K2B; modulo: K2BTools; familia: organizacao; papel: Agrupador logico para Transaction Utils.
- K2BTools.UserPreferences - origem: K2B; modulo: K2BTools; familia: organizacao; papel: Agrupador logico para User Preferences.
- K2BTools.Utils - origem: K2B; modulo: K2BTools; familia: organizacao; papel: Agrupador logico para Utils.
- K2BTools.Utils.Date - origem: K2B; modulo: K2BTools.Utils; familia: organizacao; papel: Agrupador logico para Date.
- SecurityAPICommons - origem: GeneXus base; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Security APICommons.
- SignaturePad - origem: GeneXus base; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para Signature Pad.
- WWPBaseObjects - origem: WWP; modulo: <sem-modulo>; familia: organizacao; papel: Agrupador logico para WWPBase Objects.

### Pattern Settings (4)
- K2BEntityServices - origem: K2B; modulo: <sem-modulo>; familia: configuracao de patterns; papel: Configuracao global do pattern K2BEntityServices.
- K2BMenu - origem: K2B; modulo: <sem-modulo>; familia: configuracao de patterns; papel: Configuracao global do pattern K2BMenu.
- K2BTrnForm - origem: K2B; modulo: <sem-modulo>; familia: configuracao de patterns; papel: Configuracao global do pattern K2BTrnForm.
- WorkWith - origem: WWP; modulo: <sem-modulo>; familia: configuracao de patterns; papel: Configuracao global do pattern WorkWith.

### Procedure (447)
- BoxPrRetornaDiretorioSistema - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para BoxPrRetornaDiretorioSistema.
- ExportClienteClienteContatoWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento de apoio para ExportClienteClienteContatoWC.
- ExportClienteClienteEnderecoWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento de apoio para ExportClienteClienteEnderecoWC.
- ExportClienteClienteLogWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento de apoio para ExportClienteClienteLogWC.
- ExportComposicaoComposicaoProdutoWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento de apoio para ExportComposicaoComposicaoProdutoWC.
- ExportEmpresaEmpresaWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento de apoio para ExportEmpresaEmpresaWC.
- ExportProdutoProdutoPrecoWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento de apoio para ExportProdutoProdutoPrecoWC.
- ExportVendedorVendedorContatoWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento de apoio para ExportVendedorVendedorContatoWC.
- ExportVendedorVendedorEnderecoWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento de apoio para ExportVendedorVendedorEnderecoWC.
- ExportWWBairro - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade Bairro.
- ExportWWCEP - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade CEP.
- ExportWWCNAE - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade CNAE.
- ExportWWCadGrupoEconomico - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade CadGrupoEconomico.
- ExportWWCidade - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade Cidade.
- ExportWWCliente - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade Cliente.
- ExportWWClienteConfig - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade ClienteConfig.
- ExportWWClienteContato - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade ClienteContato.
- ExportWWClienteEndereco - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade ClienteEndereco.
- ExportWWClienteLog - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade ClienteLog.
- ExportWWComposicao - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade Composicao.
- ExportWWComposicaoProduto - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade ComposicaoProduto.
- ExportWWCriacaoBanco - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade CriacaoBanco.
- ExportWWCupom - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade Cupom.
- ExportWWEmpresa - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade Empresa.
- ExportWWEndereco - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade Endereco.
- ExportWWEstado - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade Estado.
- ExportWWFormaPagamento - origem: hibrido (K2B + WWP + GAM); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade FormaPagamento.
- ExportWWGrupo - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade Grupo.
- ExportWWLicenca - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade Licenca.
- ExportWWListaPreco - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade ListaPreco.
- ExportWWLogradouro - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade Logradouro.
- ExportWWMenu - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: menu e navegacao; papel: Exportacao gerada do Work With da entidade Menu.
- ExportWWModulo - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade Modulo.
- ExportWWMotivoPerda - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade MotivoPerda.
- ExportWWOrigemMercadoria - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade OrigemMercadoria.
- ExportWWPais - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade Pais.
- ExportWWParametros - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade Parametros.
- ExportWWPedido - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade Pedido.
- ExportWWProduto - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade Produto.
- ExportWWProdutoPreco - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade ProdutoPreco.
- ExportWWRamoAtividade - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade RamoAtividade.
- ExportWWRegiao - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade Regiao.
- ExportWWSistema - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade Sistema.
- ExportWWTipoLogradouro - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade TipoLogradouro.
- ExportWWTipoProduto - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade TipoProduto.
- ExportWWTituloLogradouro - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade TituloLogradouro.
- ExportWWUsuario - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade Usuario.
- ExportWWVendedor - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade Vendedor.
- ExportWWVendedorContato - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade VendedorContato.
- ExportWWVendedorEndereco - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Exportacao gerada do Work With da entidade VendedorEndereco.
- GAM_BuildAppURL - origem: GAM; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para GAM_BuildAppURL.
- GAM_CheckUserActivationMethod - origem: GAM; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para GAM_CheckUserActivationMethod.
- GAM_ConvertErrorsToMessages - origem: GAM; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para GAM_ConvertErrorsToMessages.
- GAM_GetTextPasswordRequirement - origem: GAM; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para GAM_GetTextPasswordRequirement.
- General.Services.DirectionsServiceRequest - origem: custom; modulo: General.Services; familia: api e integracao; papel: Procedimento de apoio para DirectionsServiceRequest.
- General.Services.GxAfterEventReplicator - origem: custom; modulo: General.Services; familia: api e integracao; papel: Procedimento de apoio para GxAfterEventReplicator.
- General.Services.GxBeforeEventReplicator - origem: custom; modulo: General.Services; familia: api e integracao; papel: Procedimento de apoio para GxBeforeEventReplicator.
- General.Services.GxOnPendingEventFailed - origem: custom; modulo: General.Services; familia: api e integracao; papel: Procedimento de apoio para GxOnPendingEventFailed.
- General.Services.NotificationsRegistrationHandler - origem: custom; modulo: General.Services; familia: notificacoes e subscriptions; papel: Procedimento de apoio para NotificationsRegistrationHandler.
- Implementacao_Logout - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para Implementacao_Logout.
- K2BFSG.AddAndGetPermissionResource - origem: K2B; modulo: K2BFSG; familia: menu e navegacao; papel: Procedimento de apoio para AddAndGetPermissionResource.
- K2BFSG.AddGAMPropertyValue - origem: K2B; modulo: K2BFSG; familia: procedimento; papel: Procedimento de apoio para AddGAMPropertyValue.
- K2BFSG.AddMenuOptions - origem: K2B; modulo: K2BFSG; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BFSG.AddOrUpdateMenuOption - origem: K2B; modulo: K2BFSG; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BFSG.CaptchaShouldBeRequired - origem: K2B; modulo: K2BFSG; familia: procedimento; papel: Procedimento de apoio para CaptchaShouldBeRequired.
- K2BFSG.CheckUserActivationMethod - origem: K2B; modulo: K2BFSG; familia: procedimento; papel: Procedimento de apoio para CheckUserActivationMethod.
- K2BFSG.ConvertErrorsToMessages - origem: K2B; modulo: K2BFSG; familia: procedimento; papel: Procedimento de apoio para ConvertErrorsToMessages.
- K2BFSG.ConvertGAMMessagesToMessages - origem: K2B; modulo: K2BFSG; familia: menu e navegacao; papel: Procedimento de apoio para ConvertGAMMessagesToMessages.
- K2BFSG.CreateOrUpdateMenuStructure - origem: K2B; modulo: K2BFSG; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BFSG.EvaluateCaptchaCorrectness - origem: K2B; modulo: K2BFSG; familia: procedimento; papel: Procedimento de apoio para EvaluateCaptchaCorrectness.
- K2BFSG.FastStartGAMMenuLoader - origem: K2B; modulo: K2BFSG; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BFSG.FindGAMProperty - origem: K2B; modulo: K2BFSG; familia: procedimento; papel: Procedimento de apoio para FindGAMProperty.
- K2BFSG.GetExtendedMenuOptionsValues - origem: K2B; modulo: K2BFSG; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BFSG.GetGAMPermissionNameForActivity - origem: K2B; modulo: K2BFSG; familia: procedimento; papel: Procedimento de apoio para GetGAMPermissionNameForActivity.
- K2BFSG.GetMenuByName - origem: K2B; modulo: K2BFSG; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BFSG.GetMenuOptionByName - origem: K2B; modulo: K2BFSG; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BFSG.IsApplicationMainMenu - origem: K2B; modulo: K2BFSG; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BFSG.LoadApplicationPermissions - origem: K2B; modulo: K2BFSG; familia: procedimento; papel: Procedimento de apoio para LoadApplicationPermissions.
- K2BFSG.LoadLoginParameters - origem: K2B; modulo: K2BFSG; familia: procedimento; papel: Procedimento de apoio para LoadLoginParameters.
- K2BFSG.LoadMessageParameters - origem: K2B; modulo: K2BFSG; familia: procedimento; papel: Procedimento de apoio para LoadMessageParameters.
- K2BFSG.LoadRecoverPasswordEmailParameters - origem: K2B; modulo: K2BFSG; familia: procedimento; papel: Procedimento de apoio para LoadRecoverPasswordEmailParameters.
- K2BFSG.LoadRecoverPasswordRequirementsParameters - origem: K2B; modulo: K2BFSG; familia: procedimento; papel: Procedimento de apoio para LoadRecoverPasswordRequirementsParameters.
- K2BFSG.Logout_Implementation - origem: K2B; modulo: K2BFSG; familia: procedimento; papel: Procedimento de apoio para Logout_Implementation.
- K2BFSG.MenuHasParent - origem: K2B; modulo: K2BFSG; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BFSG.PersistMenusInGAM - origem: K2B; modulo: K2BFSG; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BFSG.SaveCorrectLogin - origem: K2B; modulo: K2BFSG; familia: procedimento; papel: Procedimento de apoio para SaveCorrectLogin.
- K2BFSG.SaveIncorrectLogin - origem: K2B; modulo: K2BFSG; familia: procedimento; papel: Procedimento de apoio para SaveIncorrectLogin.
- K2BFSG.SendRecoveryEmail - origem: K2B; modulo: K2BFSG; familia: procedimento; papel: Procedimento de apoio para SendRecoveryEmail.
- K2BFSG.SetExtendedMenuOptionsValues - origem: K2B; modulo: K2BFSG; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BFSG.SetOrAddGAMPropertyValue - origem: K2B; modulo: K2BFSG; familia: procedimento; papel: Procedimento de apoio para SetOrAddGAMPropertyValue.
- K2BFSG.SleepAfterIncorrectLogin - origem: K2B; modulo: K2BFSG; familia: procedimento; papel: Procedimento de apoio para SleepAfterIncorrectLogin.
- K2BGetButtonCaption - origem: K2B; modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento de apoio para K2BGetButtonCaption.
- K2BGetCallerUrl - origem: K2B; modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento de apoio para K2BGetCallerUrl.
- K2BGetComponentContext - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetComponentContext.
- K2BGetContext - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetContext.
- K2BGetCurrentDate - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetCurrentDate.
- K2BGetCurrentDateTime - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetCurrentDateTime.
- K2BGetCurrentTabItem - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetCurrentTabItem.
- K2BGetDateRangeFilterValueSummary - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetDateRangeFilterValueSummary.
- K2BGetDateTimeRangeFilterValueSummary - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetDateTimeRangeFilterValueSummary.
- K2BGetEndOfDay - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetEndOfDay.
- K2BGetFiltersSummary - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetFiltersSummary.
- K2BGetGridConfigurationSessionKey - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetGridConfigurationSessionKey.
- K2BGetLocalizedPageCountCaption - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetLocalizedPageCountCaption.
- K2BGetMultipleFilterValueSummary - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetMultipleFilterValueSummary.
- K2BGetNextComponentCode - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetNextComponentCode.
- K2BGetNextTabItem - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetNextTabItem.
- K2BGetNumericRangeFilterValueSummary - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetNumericRangeFilterValueSummary.
- K2BGetPageCountCaption - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetPageCountCaption.
- K2BGetPromptDA - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetPromptDA.
- K2BGetSearchDataCustomImplementation - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetSearchDataCustomImplementation.
- K2BGetSearchResultFromData - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetSearchResultFromData.
- K2BGetSearchableEntities - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetSearchableEntities.
- K2BGetSearchableEntitiesCustomImplementation - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetSearchableEntitiesCustomImplementation.
- K2BGetStandardFilterValueSummary - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetStandardFilterValueSummary.
- K2BGetTagCollectionForFilterValues - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetTagCollectionForFilterValues.
- K2BGetTenantCode - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetTenantCode.
- K2BGetTransactionPK - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetTransactionPK.
- K2BGetTrnContextByName - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetTrnContextByName.
- K2BGetUserAvatar - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetUserAvatar.
- K2BGetUserCaption - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetUserCaption.
- K2BGetUserCode - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetUserCode.
- K2BGetUserEmail - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGetUserEmail.
- K2BGetUserMenu - origem: K2B; modulo: <sem-modulo>; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BGroupSecurityProgramsFromList - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BGroupSecurityProgramsFromList.
- K2BIsAuthenticated - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BIsAuthenticated.
- K2BIsAuthorizedActivity - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BIsAuthorizedActivity.
- K2BIsAuthorizedActivityList - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BIsAuthorizedActivityList.
- K2BIsAuthorizedActivityName - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BIsAuthorizedActivityName.
- K2BJoinFilterValues - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BJoinFilterValues.
- K2BListAllMenusInitializations - origem: K2B; modulo: <sem-modulo>; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BListAllStaticMenus - origem: K2B; modulo: <sem-modulo>; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BListPrograms - origem: K2B; modulo: <sem-modulo>; familia: menu e navegacao; papel: Procedimento de apoio para K2BListPrograms.
- K2BListProgramsToMultiLevelMenuSDT - origem: K2B; modulo: <sem-modulo>; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BLoadActivityList - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BLoadActivityList.
- K2BLoadGridConfiguration - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BLoadGridConfiguration.
- K2BLoadGridState - origem: K2B; modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento de apoio para K2BLoadGridState.
- K2BLoadRowsPerPage - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BLoadRowsPerPage.
- K2BLogoutImplementation - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BLogoutImplementation.
- K2BMenuAddProgram - origem: K2B; modulo: <sem-modulo>; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BMenuAddProgramWithActivity - origem: K2B; modulo: <sem-modulo>; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BMenuPersistenceSetShowIn - origem: K2B; modulo: <sem-modulo>; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BMenuSetShowIn - origem: K2B; modulo: <sem-modulo>; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BPersistGridConfiguration - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BPersistGridConfiguration.
- K2BPersistRowsPerPage - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BPersistRowsPerPage.
- K2BRemoveExcelDocument - origem: K2B; modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento de apoio para K2BRemoveExcelDocument.
- K2BRemovePromptDA - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BRemovePromptDA.
- K2BRemoveTransactionPK - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BRemoveTransactionPK.
- K2BRemoveTrnContextByName - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BRemoveTrnContextByName.
- K2BRetrieveGridConfiguration - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BRetrieveGridConfiguration.
- K2BRetrieveRowsPerPage - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BRetrieveRowsPerPage.
- K2BSCAddItem - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BSCAddItem.
- K2BSCJoinString - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BSCJoinString.
- K2BSCRemoveItem - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BSCRemoveItem.
- K2BSaveGridConfiguration - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BSaveGridConfiguration.
- K2BSaveGridState - origem: K2B; modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento de apoio para K2BSaveGridState.
- K2BSaveRowsPerPage - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BSaveRowsPerPage.
- K2BSessionGet - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BSessionGet.
- K2BSessionRemove - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BSessionRemove.
- K2BSessionSet - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BSessionSet.
- K2BSetComponentContext - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BSetComponentContext.
- K2BSetContext - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BSetContext.
- K2BSetObjectContainerName - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BSetObjectContainerName.
- K2BSetPromptDA - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BSetPromptDA.
- K2BSetTransactionPK - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BSetTransactionPK.
- K2BSetTrnContext - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BSetTrnContext.
- K2BSetTrnContextByName - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BSetTrnContextByName.
- K2BT_DateFromString - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BT_DateFromString.
- K2BT_ExtendedControlValuesAddRange - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BT_ExtendedControlValuesAddRange.
- K2BT_GetCollectionDescriptionsFromExtendedControlValuesSDT - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BT_GetCollectionDescriptionsFromExtendedControlValuesSDT.
- K2BT_GetValueFromExtendedControlValuesSDT - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BT_GetValueFromExtendedControlValuesSDT.
- K2BT_GetValuesFromExtendedControlValuesSDT - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BT_GetValuesFromExtendedControlValuesSDT.
- K2BT_IsInExternalStorage - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BT_IsInExternalStorage.
- K2BT_ReturnFileInHttpResponse - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento acessivel por protocolo HTTP.
- K2BTools.Comments.ExecuteAfterInsertCommentActions - origem: K2B; modulo: K2BTools.Comments; familia: colaboracao; papel: Procedimento de apoio para ExecuteAfterInsertCommentActions.
- K2BTools.Comments.GetEntityInstanceUnreadCommentCount - origem: K2B; modulo: K2BTools.Comments; familia: colaboracao; papel: Procedimento de apoio para GetEntityInstanceUnreadCommentCount.
- K2BTools.Comments.GetFormattedCommentMessage - origem: K2B; modulo: K2BTools.Comments; familia: colaboracao; papel: Procedimento de apoio para GetFormattedCommentMessage.
- K2BTools.Comments.GetMentionedUsersFromCommentText - origem: K2B; modulo: K2BTools.Comments; familia: colaboracao; papel: Procedimento de apoio para GetMentionedUsersFromCommentText.
- K2BTools.Comments.GetUsersInvolvedInEntityInstanceComments - origem: K2B; modulo: K2BTools.Comments; familia: colaboracao; papel: Procedimento de apoio para GetUsersInvolvedInEntityInstanceComments.
- K2BTools.Comments.GetUsersWhoSawCommentThread - origem: K2B; modulo: K2BTools.Comments; familia: colaboracao; papel: Procedimento de apoio para GetUsersWhoSawCommentThread.
- K2BTools.Comments.SaveCommentView - origem: K2B; modulo: K2BTools.Comments; familia: colaboracao; papel: Procedimento de apoio para SaveCommentView.
- K2BTools.Comments.SendNewCommentNotifications - origem: K2B; modulo: K2BTools.Comments; familia: notificacoes e subscriptions; papel: Procedimento de apoio para SendNewCommentNotifications.
- K2BTools.Comments.SendNewCommentWebSocketNotifications - origem: K2B; modulo: K2BTools.Comments; familia: notificacoes e subscriptions; papel: Procedimento de apoio para SendNewCommentWebSocketNotifications.
- K2BTools.Comments.SendThreadDeletedWebSocketNotifications - origem: K2B; modulo: K2BTools.Comments; familia: notificacoes e subscriptions; papel: Procedimento de apoio para SendThreadDeletedWebSocketNotifications.
- K2BTools.Comments.SendThreadResolvedWebSocketNotifications - origem: K2B; modulo: K2BTools.Comments; familia: notificacoes e subscriptions; papel: Procedimento de apoio para SendThreadResolvedWebSocketNotifications.
- K2BTools.ControlTypes.ColorOptionPicker.GetColorDescription - origem: K2B; modulo: K2BTools.ControlTypes.ColorOptionPicker; familia: procedimento; papel: Procedimento de apoio para GetColorDescription.
- K2BTools.ControlTypes.Datepicker.WeekendsNotAvailable - origem: K2B; modulo: K2BTools.ControlTypes.Datepicker; familia: procedimento; papel: Procedimento de apoio para WeekendsNotAvailable.
- K2BTools.Controls.DynamicForm.AddItem - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: procedimento; papel: Procedimento de apoio para AddItem.
- K2BTools.Controls.DynamicForm.AddSubstructure - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: procedimento; papel: Procedimento de apoio para AddSubstructure.
- K2BTools.Controls.DynamicForm.CleanupNonExistentFields - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: procedimento; papel: Procedimento de apoio para CleanupNonExistentFields.
- K2BTools.Controls.DynamicForm.CreateValidationParameters - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: procedimento; papel: Procedimento de apoio para CreateValidationParameters.
- K2BTools.Controls.DynamicForm.EvalExpression - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: procedimento; papel: Procedimento de apoio para EvalExpression.
- K2BTools.Controls.DynamicForm.GetFormItemById - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: procedimento; papel: Procedimento de apoio para GetFormItemById.
- K2BTools.Controls.DynamicForm.GetSubstructureById - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: procedimento; papel: Procedimento de apoio para GetSubstructureById.
- K2BTools.Controls.DynamicForm.IsSubstructure - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: procedimento; papel: Procedimento de apoio para IsSubstructure.
- K2BTools.Controls.DynamicForm.MoveElementDown - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: procedimento; papel: Procedimento de apoio para MoveElementDown.
- K2BTools.Controls.DynamicForm.MoveElementUp - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: procedimento; papel: Procedimento de apoio para MoveElementUp.
- K2BTools.Controls.DynamicForm.MoveItem - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: procedimento; papel: Procedimento de apoio para MoveItem.
- K2BTools.Controls.DynamicForm.MoveStructure - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: procedimento; papel: Procedimento de apoio para MoveStructure.
- K2BTools.Controls.DynamicForm.RemoveItem - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: procedimento; papel: Procedimento de apoio para RemoveItem.
- K2BTools.Controls.DynamicForm.RemoveSubStructure - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: procedimento; papel: Procedimento de apoio para RemoveSubStructure.
- K2BTools.Controls.DynamicForm.TokenizeExpression - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: procedimento; papel: Procedimento de apoio para TokenizeExpression.
- K2BTools.Controls.DynamicForm.ValidateCharacterField - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: procedimento; papel: Procedimento de apoio para ValidateCharacterField.
- K2BTools.Controls.DynamicForm.ValidateComboField - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: procedimento; papel: Procedimento de apoio para ValidateComboField.
- K2BTools.Controls.DynamicForm.ValidateDateField - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: procedimento; papel: Procedimento de apoio para ValidateDateField.
- K2BTools.Controls.DynamicForm.ValidateNumericField - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: procedimento; papel: Procedimento de apoio para ValidateNumericField.
- K2BTools.Controls.DynamicForm.ValidateValueStructure - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: procedimento; papel: Procedimento de apoio para ValidateValueStructure.
- K2BTools.Controls.DynamicForm.ValidateValues - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: procedimento; papel: Procedimento de apoio para ValidateValues.
- K2BTools.Controls.Treeview.GetValueDescription - origem: K2B; modulo: K2BTools.Controls.Treeview; familia: procedimento; papel: Procedimento de apoio para GetValueDescription.
- K2BTools.DesignSystems.Common.FormatNumericByMagnitude - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: procedimento; papel: Procedimento de apoio para FormatNumericByMagnitude.
- K2BTools.DesignSystems.Common.GetDateFriendlyString - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: procedimento; papel: Procedimento de apoio para GetDateFriendlyString.
- K2BTools.GetDesignSystemOptionValue - origem: K2B; modulo: K2BTools; familia: procedimento; papel: Procedimento de apoio para GetDesignSystemOptionValue.
- K2BTools.GetDesignSystemOptions - origem: K2B; modulo: K2BTools; familia: procedimento; papel: Procedimento de apoio para GetDesignSystemOptions.
- K2BTools.GetGeneXusGenerator - origem: K2B; modulo: K2BTools; familia: procedimento; papel: Procedimento de apoio para GetGeneXusGenerator.
- K2BTools.GetObjectNameFromScriptName - origem: K2B; modulo: K2BTools; familia: procedimento; papel: Procedimento de apoio para GetObjectNameFromScriptName.
- K2BTools.InitializeEventTypes - origem: K2B; modulo: K2BTools; familia: notificacoes e subscriptions; papel: Procedimento de apoio para InitializeEventTypes.
- K2BTools.IntegrationProcedures.CheckEntityAccessForUser - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: api e integracao; papel: Procedimento de apoio para CheckEntityAccessForUser.
- K2BTools.IntegrationProcedures.CheckPermissionForUser - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: api e integracao; papel: Procedimento de apoio para CheckPermissionForUser.
- K2BTools.IntegrationProcedures.DeleteGridView - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: api e integracao; papel: Procedimento de apoio para DeleteGridView.
- K2BTools.IntegrationProcedures.GetCommentsCandidateUsers - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: colaboracao; papel: Procedimento de apoio para GetCommentsCandidateUsers.
- K2BTools.IntegrationProcedures.GetDesktopNotificationInformation - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: notificacoes e subscriptions; papel: Procedimento de apoio para GetDesktopNotificationInformation.
- K2BTools.IntegrationProcedures.GetGridViews - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: api e integracao; papel: Procedimento de apoio para GetGridViews.
- K2BTools.IntegrationProcedures.GetUserDataFromCode - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: api e integracao; papel: Procedimento de apoio para GetUserDataFromCode.
- K2BTools.IntegrationProcedures.GetUsersData - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: api e integracao; papel: Procedimento de apoio para GetUsersData.
- K2BTools.IntegrationProcedures.GetWebNotificationsUnreadCount - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: notificacoes e subscriptions; papel: Procedimento de apoio para GetWebNotificationsUnreadCount.
- K2BTools.IntegrationProcedures.LoadFormStructureByRef - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: api e integracao; papel: Procedimento de apoio para LoadFormStructureByRef.
- K2BTools.IntegrationProcedures.LoadGridView - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: api e integracao; papel: Procedimento de apoio para LoadGridView.
- K2BTools.IntegrationProcedures.LoadGridViewByName - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: api e integracao; papel: Procedimento de apoio para LoadGridViewByName.
- K2BTools.IntegrationProcedures.MarkWebNotificationAsRead - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: notificacoes e subscriptions; papel: Procedimento de apoio para MarkWebNotificationAsRead.
- K2BTools.IntegrationProcedures.RegisterClient - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: api e integracao; papel: Procedimento de apoio para RegisterClient.
- K2BTools.IntegrationProcedures.SaveCurrentGridView - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: api e integracao; papel: Procedimento de apoio para SaveCurrentGridView.
- K2BTools.IntegrationProcedures.SendSMS - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: api e integracao; papel: Procedimento de apoio para SendSMS.
- K2BTools.IntegrationProcedures.ShouldShowCommentsModuleInUI - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: colaboracao; papel: Procedimento de apoio para ShouldShowCommentsModuleInUI.
- K2BTools.IntegrationProcedures.ShouldShowMeetingsModuleInUI - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: colaboracao; papel: Procedimento de apoio para ShouldShowMeetingsModuleInUI.
- K2BTools.IntegrationProcedures.ShouldShowNotificationsModuleInUI - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: notificacoes e subscriptions; papel: Procedimento de apoio para ShouldShowNotificationsModuleInUI.
- K2BTools.IntegrationProcedures.UpdateContextAfterLogin - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: api e integracao; papel: Procedimento de apoio para UpdateContextAfterLogin.
- K2BTools.IntegrationProcedures.UserExists - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: api e integracao; papel: Procedimento de apoio para UserExists.
- K2BTools.IsValidURL - origem: K2B; modulo: K2BTools; familia: procedimento; papel: Procedimento de apoio para IsValidURL.
- K2BTools.Meetings.CheckPermissionFromReference - origem: K2B; modulo: K2BTools.Meetings; familia: colaboracao; papel: Procedimento de apoio para CheckPermissionFromReference.
- K2BTools.Meetings.CreateMeeting - origem: K2B; modulo: K2BTools.Meetings; familia: colaboracao; papel: Procedimento de apoio para CreateMeeting.
- K2BTools.Meetings.GetFormattedDate - origem: K2B; modulo: K2BTools.Meetings; familia: colaboracao; papel: Procedimento de apoio para GetFormattedDate.
- K2BTools.Meetings.GetJitsiTokenForRoom - origem: K2B; modulo: K2BTools.Meetings; familia: colaboracao; papel: Procedimento de apoio para GetJitsiTokenForRoom.
- K2BTools.Meetings.GetTwilioTokenForRoom - origem: K2B; modulo: K2BTools.Meetings; familia: colaboracao; papel: Procedimento de apoio para GetTwilioTokenForRoom.
- K2BTools.Meetings.IsEnabledMeetings - origem: K2B; modulo: K2BTools.Meetings; familia: colaboracao; papel: Procedimento de apoio para IsEnabledMeetings.
- K2BTools.Meetings.LoadJitsiConfiguration - origem: K2B; modulo: K2BTools.Meetings; familia: colaboracao; papel: Procedimento de apoio para LoadJitsiConfiguration.
- K2BTools.Meetings.LoadMeetingsConfiguration - origem: K2B; modulo: K2BTools.Meetings; familia: colaboracao; papel: Procedimento de apoio para LoadMeetingsConfiguration.
- K2BTools.Meetings.LoadTwilioConfiguration - origem: K2B; modulo: K2BTools.Meetings; familia: colaboracao; papel: Procedimento de apoio para LoadTwilioConfiguration.
- K2BTools.Meetings.SetMeetingLastAccess - origem: K2B; modulo: K2BTools.Meetings; familia: colaboracao; papel: Procedimento de apoio para SetMeetingLastAccess.
- K2BTools.Notifications.CancelEvent - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para CancelEvent.
- K2BTools.Notifications.CleanupClient - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para CleanupClient.
- K2BTools.Notifications.CreateCustomEventType - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para CreateCustomEventType.
- K2BTools.Notifications.ExecuteNewNotificationsActions - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para ExecuteNewNotificationsActions.
- K2BTools.Notifications.ExportApplicationEventNotificationWC - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para ExportApplicationEventNotificationWC.
- K2BTools.Notifications.ExportNotificationNotificationDeliveryStatusWC - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para ExportNotificationNotificationDeliveryStatusWC.
- K2BTools.Notifications.ExportWWApplicationEvent - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Exportacao gerada do Work With da entidade ApplicationEvent.
- K2BTools.Notifications.GetAllNotificationsForCurrentUser - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para GetAllNotificationsForCurrentUser.
- K2BTools.Notifications.GetDesktopNotificationInformation - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para GetDesktopNotificationInformation.
- K2BTools.Notifications.GetEnabledEntitiesForUser - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para GetEnabledEntitiesForUser.
- K2BTools.Notifications.GetEventTypeIdFromName - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para GetEventTypeIdFromName.
- K2BTools.Notifications.GetEventTypeParametersById - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para GetEventTypeParametersById.
- K2BTools.Notifications.GetEventTypeUserMediaCodes - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para GetEventTypeUserMediaCodes.
- K2BTools.Notifications.GetEventTypeUserRelation - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para GetEventTypeUserRelation.
- K2BTools.Notifications.GetUserNameFromCode - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para GetUserNameFromCode.
- K2BTools.Notifications.GetWebNotificationsUnreadCount - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para GetWebNotificationsUnreadCount.
- K2BTools.Notifications.IsSubscribedToInstanceEvents - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para IsSubscribedToInstanceEvents.
- K2BTools.Notifications.LoadStandardDeliveryMedia - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para LoadStandardDeliveryMedia.
- K2BTools.Notifications.LoadStandardEventType - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para LoadStandardEventType.
- K2BTools.Notifications.MarkNotificationAsRead - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para MarkNotificationAsRead.
- K2BTools.Notifications.MarkWebNotificationAsRead - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para MarkWebNotificationAsRead.
- K2BTools.Notifications.NewEvent - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para NewEvent.
- K2BTools.Notifications.NewEventBatch - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para NewEventBatch.
- K2BTools.Notifications.NotificationsModuleMenuGetMenuInitialization - origem: K2B; modulo: K2BTools.Notifications; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BTools.Notifications.NotificationsModuleMenuStaticMenuLoad - origem: K2B; modulo: K2BTools.Notifications; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BTools.Notifications.ProcessPendingEmailNotifications - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para ProcessPendingEmailNotifications.
- K2BTools.Notifications.ProcessPendingSMSNotifications - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para ProcessPendingSMSNotifications.
- K2BTools.Notifications.ReadEmailParameters - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para ReadEmailParameters.
- K2BTools.Notifications.ReadSMSParameters - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para ReadSMSParameters.
- K2BTools.Notifications.RegisterClient - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para RegisterClient.
- K2BTools.Notifications.SaveEventTypeDeliveryMediaUserPreference - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para SaveEventTypeDeliveryMediaUserPreference.
- K2BTools.Notifications.SendWebNotificationRefreshCommands - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para SendWebNotificationRefreshCommands.
- K2BTools.Notifications.SetEventTypeParameterMetadata - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para SetEventTypeParameterMetadata.
- K2BTools.Notifications.SetEventTypeParametersById - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para SetEventTypeParametersById.
- K2BTools.Notifications.SubscribeToEventType - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para SubscribeToEventType.
- K2BTools.Notifications.SubscribeToInstanceEvents - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para SubscribeToInstanceEvents.
- K2BTools.Notifications.UnsubscribeFromEventType - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para UnsubscribeFromEventType.
- K2BTools.Notifications.UnsubscribeToInstanceEvents - origem: K2B; modulo: K2BTools.Notifications; familia: notificacoes e subscriptions; papel: Procedimento de apoio para UnsubscribeToInstanceEvents.
- K2BTools.ReportLayouts.AfterGridExample - origem: K2B; modulo: K2BTools.ReportLayouts; familia: procedimento; papel: Procedimento de apoio para AfterGridExample.
- K2BTools.ReportLayouts.LineBetweenRows - origem: K2B; modulo: K2BTools.ReportLayouts; familia: procedimento; papel: Procedimento de apoio para LineBetweenRows.
- K2BTools.ReportLayouts.OddEvenRows - origem: K2B; modulo: K2BTools.ReportLayouts; familia: procedimento; papel: Procedimento de apoio para OddEvenRows.
- K2BTools.ReportLayouts.OddEvenRows2 - origem: K2B; modulo: K2BTools.ReportLayouts; familia: procedimento; papel: Procedimento de apoio para OddEvenRows2.
- K2BTools.ReportLayouts.Simple - origem: K2B; modulo: K2BTools.ReportLayouts; familia: procedimento; papel: Procedimento de apoio para Simple.
- K2BTools.SetDesignSystemOptionValue - origem: K2B; modulo: K2BTools; familia: procedimento; papel: Procedimento de apoio para SetDesignSystemOptionValue.
- K2BTools.TabbedView.GetTabsMarkup - origem: K2B; modulo: K2BTools.TabbedView; familia: procedimento; papel: Procedimento de apoio para GetTabsMarkup.
- K2BTools.UserPreferences.ClearGridColumnsSelectedUsers - origem: K2B; modulo: K2BTools.UserPreferences; familia: procedimento; papel: Procedimento de apoio para ClearGridColumnsSelectedUsers.
- K2BTools.UserPreferences.DeleteGridView - origem: K2B; modulo: K2BTools.UserPreferences; familia: procedimento; papel: Procedimento de apoio para DeleteGridView.
- K2BTools.UserPreferences.ExportWWRowsPerPage - origem: K2B; modulo: K2BTools.UserPreferences; familia: api e integracao; papel: Exportacao gerada do Work With da entidade RowsPerPage.
- K2BTools.UserPreferences.GetFromVisibleColumns - origem: K2B; modulo: K2BTools.UserPreferences; familia: procedimento; papel: Procedimento de apoio para GetFromVisibleColumns.
- K2BTools.UserPreferences.GetGCValueVersion - origem: K2B; modulo: K2BTools.UserPreferences; familia: procedimento; papel: Procedimento de apoio para GetGCValueVersion.
- K2BTools.UserPreferences.GetGVGridConfigurationVersion - origem: K2B; modulo: K2BTools.UserPreferences; familia: procedimento; papel: Procedimento de apoio para GetGVGridConfigurationVersion.
- K2BTools.UserPreferences.GetGridCViewConfigurationFromVersion - origem: K2B; modulo: K2BTools.UserPreferences; familia: procedimento; papel: Procedimento de apoio para GetGridCViewConfigurationFromVersion.
- K2BTools.UserPreferences.GetGridConfiguration - origem: K2B; modulo: K2BTools.UserPreferences; familia: procedimento; papel: Procedimento de apoio para GetGridConfiguration.
- K2BTools.UserPreferences.GetGridConfigurationFromVersion - origem: K2B; modulo: K2BTools.UserPreferences; familia: procedimento; papel: Procedimento de apoio para GetGridConfigurationFromVersion.
- K2BTools.UserPreferences.GetGridViews - origem: K2B; modulo: K2BTools.UserPreferences; familia: procedimento; papel: Procedimento de apoio para GetGridViews.
- K2BTools.UserPreferences.GetInvisibleColumns - origem: K2B; modulo: K2BTools.UserPreferences; familia: procedimento; papel: Procedimento de apoio para GetInvisibleColumns.
- K2BTools.UserPreferences.GetVisibleColumns - origem: K2B; modulo: K2BTools.UserPreferences; familia: procedimento; papel: Procedimento de apoio para GetVisibleColumns.
- K2BTools.UserPreferences.LoadGridView - origem: K2B; modulo: K2BTools.UserPreferences; familia: procedimento; papel: Procedimento de apoio para LoadGridView.
- K2BTools.UserPreferences.PersistGridConfiguration - origem: K2B; modulo: K2BTools.UserPreferences; familia: procedimento; papel: Procedimento de apoio para PersistGridConfiguration.
- K2BTools.UserPreferences.PersistRowsPerPage - origem: K2B; modulo: K2BTools.UserPreferences; familia: procedimento; papel: Procedimento de apoio para PersistRowsPerPage.
- K2BTools.UserPreferences.PersistRowsPerPageEmtpyUser - origem: K2B; modulo: K2BTools.UserPreferences; familia: procedimento; papel: Procedimento de apoio para PersistRowsPerPageEmtpyUser.
- K2BTools.UserPreferences.ReportWWRowsPerPage - origem: K2B; modulo: K2BTools.UserPreferences; familia: api e integracao; papel: Relatorio gerado do Work With da entidade RowsPerPage.
- K2BTools.UserPreferences.RetrieveGridConfiguration - origem: K2B; modulo: K2BTools.UserPreferences; familia: procedimento; papel: Procedimento de apoio para RetrieveGridConfiguration.
- K2BTools.UserPreferences.RetrieveRowsPerPage - origem: K2B; modulo: K2BTools.UserPreferences; familia: procedimento; papel: Procedimento de apoio para RetrieveRowsPerPage.
- K2BTools.UserPreferences.SaveCurrentGridView - origem: K2B; modulo: K2BTools.UserPreferences; familia: procedimento; papel: Procedimento de apoio para SaveCurrentGridView.
- K2BTools.UserPreferences.SetCurrentUserConfigurationAsDefault - origem: K2B; modulo: K2BTools.UserPreferences; familia: procedimento; papel: Procedimento de apoio para SetCurrentUserConfigurationAsDefault.
- K2BTools.UserPreferences.SetGridRowsConfigurationAsDefault - origem: K2B; modulo: K2BTools.UserPreferences; familia: procedimento; papel: Procedimento de apoio para SetGridRowsConfigurationAsDefault.
- K2BTools.UserPreferences.SetGridViewsAsPublic - origem: K2B; modulo: K2BTools.UserPreferences; familia: procedimento; papel: Procedimento de apoio para SetGridViewsAsPublic.
- K2BTools.UserPreferences.UserPreferencesMainMenuGetMenuInitialization - origem: K2B; modulo: K2BTools.UserPreferences; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BTools.UserPreferences.UserPreferencesMainMenuStaticMenuLoad - origem: K2B; modulo: K2BTools.UserPreferences; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- K2BTools.Utils.Date.GetDatetimeISO8601Format - origem: K2B; modulo: K2BTools.Utils.Date; familia: procedimento; papel: Procedimento de apoio para GetDatetimeISO8601Format.
- K2BTools.Utils.Date.ParseISO8601Date - origem: K2B; modulo: K2BTools.Utils.Date; familia: procedimento; papel: Procedimento de apoio para ParseISO8601Date.
- K2BTools.Utils.Date.ParseISO8601Datetime - origem: K2B; modulo: K2BTools.Utils.Date; familia: procedimento; papel: Procedimento de apoio para ParseISO8601Datetime.
- K2BToolsEncodeForHtml - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BToolsEncodeForHtml.
- K2BToolsEncodeForHtmlAttribute - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BToolsEncodeForHtmlAttribute.
- K2BToolsGetSearchResults - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BToolsGetSearchResults.
- K2BToolsGetUseEncryption - origem: K2B; modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento de apoio para K2BToolsGetUseEncryption.
- K2BToolsMessageQueueAdd - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BToolsMessageQueueAdd.
- K2BToolsMessageQueueAddWithType - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BToolsMessageQueueAddWithType.
- K2BToolsMessageQueueGetAllMessages - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BToolsMessageQueueGetAllMessages.
- K2BToolsMsg - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BToolsMsg.
- K2BUrlGetProgramName - origem: K2B; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para K2BUrlGetProgramName.
- MandarEmaildeRecuperacao - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para MandarEmaildeRecuperacao.
- PRRetornaUsuarioeTms - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PRRetornaUsuarioeTms.
- PrBuscaBrasil - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrBuscaBrasil.
- PrBuscaPaisEstado - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrBuscaPaisEstado.
- PrCriaDiretorio - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrCriaDiretorio.
- PrCriaLogBanco - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrCriaLogBanco.
- PrDebugGenerico - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrDebugGenerico.
- PrDefineConexaoBD - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrDefineConexaoBD.
- PrGerarArquivo - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrGerarArquivo.
- PrGetDataLibercaoPagSeguro - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrGetDataLibercaoPagSeguro.
- PrGetPathSeparator - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrGetPathSeparator.
- PrGetProdutosContratados - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrGetProdutosContratados.
- PrGravaEditaPedido - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrGravaEditaPedido.
- PrGravaLicenca - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrGravaLicenca.
- PrNumeraListaPreco - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrNumeraListaPreco.
- PrNumeroParcelaFaturamento - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrNumeroParcelaFaturamento.
- PrRetDataProximoFechamento - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrRetDataProximoFechamento.
- PrRetLicencaProduto - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrRetLicencaProduto.
- PrRetornaProdutoComposicao - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrRetornaProdutoComposicao.
- PrSomenteNumeros - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrSomenteNumeros.
- PrValidaCNPJ - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrValidaCNPJ.
- PrValidaCPF - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrValidaCPF.
- PrVeClienteSegmentoJson - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrVeClienteSegmentoJson.
- PrVeEmpresaSegmentoJson - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para PrVeEmpresaSegmentoJson.
- ReportClienteClienteContatoWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento acessivel por protocolo HTTP.
- ReportClienteClienteEnderecoWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento acessivel por protocolo HTTP.
- ReportClienteClienteLogWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento acessivel por protocolo HTTP.
- ReportComposicaoComposicaoProdutoWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento acessivel por protocolo HTTP.
- ReportEmpresaEmpresaWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento acessivel por protocolo HTTP.
- ReportProdutoProdutoPrecoWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento acessivel por protocolo HTTP.
- ReportVendedorVendedorContatoWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento acessivel por protocolo HTTP.
- ReportVendedorVendedorEnderecoWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento acessivel por protocolo HTTP.
- ReportWWBairro - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade Bairro.
- ReportWWCEP - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade CEP.
- ReportWWCNAE - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade CNAE.
- ReportWWCadGrupoEconomico - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade CadGrupoEconomico.
- ReportWWCidade - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade Cidade.
- ReportWWCliente - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade Cliente.
- ReportWWClienteConfig - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade ClienteConfig.
- ReportWWClienteContato - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade ClienteContato.
- ReportWWClienteEndereco - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade ClienteEndereco.
- ReportWWClienteLog - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade ClienteLog.
- ReportWWComposicao - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade Composicao.
- ReportWWComposicaoProduto - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade ComposicaoProduto.
- ReportWWCriacaoBanco - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade CriacaoBanco.
- ReportWWCupom - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade Cupom.
- ReportWWEmpresa - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade Empresa.
- ReportWWEndereco - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade Endereco.
- ReportWWEstado - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade Estado.
- ReportWWFormaPagamento - origem: hibrido (K2B + WWP + GAM); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade FormaPagamento.
- ReportWWGrupo - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade Grupo.
- ReportWWLayout - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Relatorio gerado do Work With da entidade Layout.
- ReportWWLicenca - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade Licenca.
- ReportWWListaPreco - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade ListaPreco.
- ReportWWLogradouro - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade Logradouro.
- ReportWWMenu - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: menu e navegacao; papel: Relatorio gerado do Work With da entidade Menu.
- ReportWWModulo - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade Modulo.
- ReportWWMotivoPerda - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade MotivoPerda.
- ReportWWOrigemMercadoria - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade OrigemMercadoria.
- ReportWWPais - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade Pais.
- ReportWWParametros - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade Parametros.
- ReportWWPedido - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade Pedido.
- ReportWWProduto - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade Produto.
- ReportWWProdutoPreco - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade ProdutoPreco.
- ReportWWRamoAtividade - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade RamoAtividade.
- ReportWWRegiao - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade Regiao.
- ReportWWSistema - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade Sistema.
- ReportWWTipoLogradouro - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade TipoLogradouro.
- ReportWWTipoProduto - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade TipoProduto.
- ReportWWTituloLogradouro - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade TituloLogradouro.
- ReportWWUsuario - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade Usuario.
- ReportWWVendedor - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade Vendedor.
- ReportWWVendedorContato - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade VendedorContato.
- ReportWWVendedorEndereco - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: api e integracao; papel: Relatorio gerado do Work With da entidade VendedorEndereco.
- UploadS3 - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para UploadS3.
- UtlPrRetornaErroBanco - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para UtlPrRetornaErroBanco.
- prAPIClienteEmpresaCRUD - origem: custom; modulo: <sem-modulo>; familia: api e integracao; papel: Rotina interna de integracao/API para ClienteEmpresaCRUD.
- prAPI_SendGrid - origem: custom; modulo: <sem-modulo>; familia: api e integracao; papel: Rotina interna de integracao/API para _SendGrid.
- prAlteraOrdemMenu - origem: custom; modulo: <sem-modulo>; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- prBuscaCEPPortal - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prBuscaCEPPortal.
- prBuscaEmpresaSuperior - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prBuscaEmpresaSuperior.
- prCRUDGAMMenu - origem: custom; modulo: <sem-modulo>; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- prCRUDGAMRole - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prCRUDGAMRole.
- prCRUDGAMUser - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prCRUDGAMUser.
- prCRUDRolePermission - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prCRUDRolePermission.
- prCRUDUserRole - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prCRUDUserRole.
- prCargaGrupo - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prCargaGrupo.
- prCargaMenu - origem: custom; modulo: <sem-modulo>; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- prCargaPermissao - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prCargaPermissao.
- prCargaSistema - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prCargaSistema.
- prChamaAPIEmpCadFilial - origem: custom; modulo: <sem-modulo>; familia: api e integracao; papel: Procedimento de apoio para prChamaAPIEmpCadFilial.
- prClienteCNAEPreenche - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prClienteCNAEPreenche.
- prCriaBancoImplantacao - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prCriaBancoImplantacao.
- prCriaViewBancos - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prCriaViewBancos.
- prDeleteSDTFile - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prDeleteSDTFile.
- prEmpresaCNAEPreenche - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prEmpresaCNAEPreenche.
- prEmpresaUsuarioPreenche - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prEmpresaUsuarioPreenche.
- prFileUploadToSDT - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prFileUploadToSDT.
- prGetFileURL - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prGetFileURL.
- prGetOpcoesMenuRecursive - origem: custom; modulo: <sem-modulo>; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- prGetPermissoesDerivadasRecursive - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prGetPermissoesDerivadasRecursive.
- prGetPermissoesGrupoByMenu - origem: custom; modulo: <sem-modulo>; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- prGetTreeMenuGrupo - origem: custom; modulo: <sem-modulo>; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- prMostraErrosBc - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prMostraErrosBc.
- prNumeraClienteContato - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prNumeraClienteContato.
- prNumeraClienteEndereco - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prNumeraClienteEndereco.
- prNumeraTabela - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prNumeraTabela.
- prNumeraTabelaCliente - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prNumeraTabelaCliente.
- prNumeraVendedorContato - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prNumeraVendedorContato.
- prNumeraVendedorEndereco - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prNumeraVendedorEndereco.
- prRelacionaClienteCNAE - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prRelacionaClienteCNAE.
- prRelacionaEmpresaCNAE - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prRelacionaEmpresaCNAE.
- prRelacionaEmpresaUsuario - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prRelacionaEmpresaUsuario.
- prRetornaConexaoS3 - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prRetornaConexaoS3.
- prRetornaOrigemMercadoria - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prRetornaOrigemMercadoria.
- prSubstituiMenuPrincipal - origem: custom; modulo: <sem-modulo>; familia: menu e navegacao; papel: Procedimento de carga, inicializacao ou adaptacao de menu.
- prUploadFileExternalStorage - origem: custom; modulo: <sem-modulo>; familia: procedimento; papel: Procedimento de apoio para prUploadFileExternalStorage.

### Settings (1)
- K2BGeneralSettings - origem: K2B; modulo: <sem-modulo>; familia: infraestrutura; papel: Objeto do projeto relacionado a K2 BGeneral Settings.

### Structured Data Type (106)
- Context - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para Context.
- DesktopNotificationInfoSDT - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para DesktopNotificationInfoSDT.
- FileUploadData - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para FileUploadData.
- InNewWindowTargets - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para InNewWindowTargets.
- K2BActivity - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BActivity.
- K2BActivityList - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BActivityList.
- K2BAttributeValue - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BAttributeValue.
- K2BCandidateTagsSDT - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BCandidateTagsSDT.
- K2BComponentContext - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BComponentContext.
- K2BContext - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BContext.
- K2BControlsList - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BControlsList.
- K2BDatetimeRangeSet - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BDatetimeRangeSet.
- K2BFSG.RolesSDT - origem: K2B; modulo: K2BFSG; familia: contrato de dados; papel: Contrato de dados reutilizavel para RolesSDT.
- K2BFilterValuesSDT - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BFilterValuesSDT.
- K2BGridColumnInfo - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BGridColumnInfo.
- K2BGridColumns - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BGridColumns.
- K2BGridConfiguration - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BGridConfiguration.
- K2BGridOrders - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BGridOrders.
- K2BGridState - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BGridState.
- K2BGridTotals - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BGridTotals.
- K2BMultiLevelMenu - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BMultiLevelMenu.
- K2BMultiLevelMenuCollection - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BMultiLevelMenuCollection.
- K2BMultiLevelPersistedMenu - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BMultiLevelPersistedMenu.
- K2BNumericRangeSet - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BNumericRangeSet.
- K2BPersistedMenuOutput - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BPersistedMenuOutput.
- K2BPopOver - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BPopOver.
- K2BProgramNames - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BProgramNames.
- K2BSearchResult - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BSearchResult.
- K2BSelectionItem - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BSelectionItem.
- K2BT_CSVImportParameters - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BT_CSVImportParameters.
- K2BT_ExtendedControlValues - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BT_ExtendedControlValues.
- K2BT_ExtendedGridMetadata - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BT_ExtendedGridMetadata.
- K2BT_GridActionGroups - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BT_GridActionGroups.
- K2BT_ImageRegionsDefinition - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BT_ImageRegionsDefinition.
- K2BTabOptions - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BTabOptions.
- K2BTools.ControlTypes.ColorOptionPicker.ColorOptions - origem: K2B; modulo: K2BTools.ControlTypes.ColorOptionPicker; familia: contrato de dados; papel: Contrato de dados reutilizavel para ColorOptions.
- K2BTools.ControlTypes.Datepicker.ExtendedDatepickerDateStatus - origem: K2B; modulo: K2BTools.ControlTypes.Datepicker; familia: contrato de dados; papel: Contrato de dados reutilizavel para ExtendedDatepickerDateStatus.
- K2BTools.Controls.Calendar.CalendarItem - origem: K2B; modulo: K2BTools.Controls.Calendar; familia: contrato de dados; papel: Contrato de dados reutilizavel para CalendarItem.
- K2BTools.Controls.Calendar.Calendars - origem: K2B; modulo: K2BTools.Controls.Calendar; familia: contrato de dados; papel: Contrato de dados reutilizavel para Calendars.
- K2BTools.Controls.Calendar.SetPeriodAppointmentsParm - origem: K2B; modulo: K2BTools.Controls.Calendar; familia: contrato de dados; papel: Contrato de dados reutilizavel para SetPeriodAppointmentsParm.
- K2BTools.Controls.DynamicForm.ErrorMessage - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: contrato de dados; papel: Contrato de dados reutilizavel para ErrorMessage.
- K2BTools.Controls.DynamicForm.FormCondition - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: contrato de dados; papel: Contrato de dados reutilizavel para FormCondition.
- K2BTools.Controls.DynamicForm.FormDefinition - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: contrato de dados; papel: Contrato de dados reutilizavel para FormDefinition.
- K2BTools.Controls.DynamicForm.FormItem - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: contrato de dados; papel: Contrato de dados reutilizavel para FormItem.
- K2BTools.Controls.DynamicForm.FormValidationParameters - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: contrato de dados; papel: Contrato de dados reutilizavel para FormValidationParameters.
- K2BTools.Controls.DynamicForm.FormValidationResult - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: contrato de dados; papel: Contrato de dados reutilizavel para FormValidationResult.
- K2BTools.Controls.DynamicForm.FormValues - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: contrato de dados; papel: Contrato de dados reutilizavel para FormValues.
- K2BTools.Controls.DynamicForm.LevelPosition - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: contrato de dados; papel: Contrato de dados reutilizavel para LevelPosition.
- K2BTools.Controls.DynamicForm.Structure - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: contrato de dados; papel: Contrato de dados reutilizavel para Structure.
- K2BTools.Controls.DynamicForm.ValueChangeData - origem: K2B; modulo: K2BTools.Controls.DynamicForm; familia: contrato de dados; papel: Contrato de dados reutilizavel para ValueChangeData.
- K2BTools.Controls.Kanban.Column - origem: K2B; modulo: K2BTools.Controls.Kanban; familia: contrato de dados; papel: Contrato de dados reutilizavel para Column.
- K2BTools.Controls.Kanban.DropEventArgs - origem: K2B; modulo: K2BTools.Controls.Kanban; familia: contrato de dados; papel: Contrato de dados reutilizavel para DropEventArgs.
- K2BTools.Controls.Kanban.Item - origem: K2B; modulo: K2BTools.Controls.Kanban; familia: contrato de dados; papel: Contrato de dados reutilizavel para Item.
- K2BTools.Controls.Pill.Pill - origem: K2B; modulo: K2BTools.Controls.Pill; familia: contrato de dados; papel: Contrato de dados reutilizavel para Pill.
- K2BTools.Controls.Treeview.LoadTreeContentsParms - origem: K2B; modulo: K2BTools.Controls.Treeview; familia: contrato de dados; papel: Contrato de dados reutilizavel para LoadTreeContentsParms.
- K2BTools.Controls.Treeview.Structure - origem: K2B; modulo: K2BTools.Controls.Treeview; familia: contrato de dados; papel: Contrato de dados reutilizavel para Structure.
- K2BTools.IntegrationProcedures.SavedGridViewSDT - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: contrato de dados; papel: Contrato de dados reutilizavel para SavedGridViewSDT.
- K2BTools.IntegrationProcedures.UserDataSDT - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: contrato de dados; papel: Contrato de dados reutilizavel para UserDataSDT.
- K2BTools.IntegrationProcedures.WebNotificationSDT - origem: K2B; modulo: K2BTools.IntegrationProcedures; familia: contrato de dados; papel: Contrato de dados reutilizavel para WebNotificationSDT.
- K2BTools.Meetings.JitsiConfiguration - origem: K2B; modulo: K2BTools.Meetings; familia: contrato de dados; papel: Contrato de dados reutilizavel para JitsiConfiguration.
- K2BTools.Meetings.JitsiConnectionInfo - origem: K2B; modulo: K2BTools.Meetings; familia: contrato de dados; papel: Contrato de dados reutilizavel para JitsiConnectionInfo.
- K2BTools.Meetings.JitsiParticipantJoinedData - origem: K2B; modulo: K2BTools.Meetings; familia: contrato de dados; papel: Contrato de dados reutilizavel para JitsiParticipantJoinedData.
- K2BTools.Meetings.JitsiParticipantLeftData - origem: K2B; modulo: K2BTools.Meetings; familia: contrato de dados; papel: Contrato de dados reutilizavel para JitsiParticipantLeftData.
- K2BTools.Meetings.MeetingSDT - origem: K2B; modulo: K2BTools.Meetings; familia: contrato de dados; papel: Contrato de dados reutilizavel para MeetingSDT.
- K2BTools.Meetings.MeetingsConfiguration - origem: K2B; modulo: K2BTools.Meetings; familia: contrato de dados; papel: Contrato de dados reutilizavel para MeetingsConfiguration.
- K2BTools.Meetings.TwilioConfiguration - origem: K2B; modulo: K2BTools.Meetings; familia: contrato de dados; papel: Contrato de dados reutilizavel para TwilioConfiguration.
- K2BTools.Meetings.TwilioConnectionInfo - origem: K2B; modulo: K2BTools.Meetings; familia: contrato de dados; papel: Contrato de dados reutilizavel para TwilioConnectionInfo.
- K2BTools.Notifications.EventRelevantData - origem: K2B; modulo: K2BTools.Notifications; familia: contrato de dados; papel: Contrato de dados reutilizavel para EventRelevantData.
- K2BTools.Notifications.EventUserConfiguration - origem: K2B; modulo: K2BTools.Notifications; familia: contrato de dados; papel: Contrato de dados reutilizavel para EventUserConfiguration.
- K2BTools.TransactionUtils.TransactionEventArgs - origem: K2B; modulo: K2BTools.TransactionUtils; familia: contrato de dados; papel: Contrato de dados reutilizavel para TransactionEventArgs.
- K2BTools.UserPreferences.WWGridConfigurationSDT - origem: K2B; modulo: K2BTools.UserPreferences; familia: contrato de dados; papel: Contrato de dados reutilizavel para GridConfigurationSDT.
- K2BTools.UserPreferences.WWGridViewSDT - origem: K2B; modulo: K2BTools.UserPreferences; familia: contrato de dados; papel: Contrato de dados reutilizavel para GridViewSDT.
- K2BTrnContext - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BTrnContext.
- K2BTrnNavigation - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BTrnNavigation.
- K2BValueDescriptionCollection - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BValueDescriptionCollection.
- K2BWizardSteps - origem: K2B; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para K2BWizardSteps.
- MenuData - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para MenuData.
- SDTAPIClienteCNAE - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para SDTAPIClienteCNAE.
- SDTAcessTokenGam - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para SDTAcessTokenGam.
- SDTAdmCadCnae - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para SDTAdmCadCnae.
- SDTArquivo - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para SDTArquivo.
- SDTCadCnae - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para SDTCadCnae.
- SDTCadGrupoEconomico - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para SDTCadGrupoEconomico.
- SDTCargaPermissao - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para SDTCargaPermissao.
- SDTClienteCNAE - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para SDTClienteCNAE.
- SDTEmpresaFilial - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para SDTEmpresaFilial.
- SDTEmpresaTags - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para SDTEmpresaTags.
- SDTGridPermissao - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para SDTGridPermissao.
- SDTGrupo - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para SDTGrupo.
- SDTMenu - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para SDTMenu.
- SDTPermissao - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para SDTPermissao.
- SDTcodigoEnomeComboDynamic - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para SDTcodigoEnomeComboDynamic.
- SearchableTransactions - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para SearchableTransactions.
- TransactionContext - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para TransactionContext.
- TreeNodeCollection - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para TreeNodeCollection.
- WWPBaseObjects.AuditingObject - origem: WWP; modulo: WWPBaseObjects; familia: contrato de dados; papel: Contrato de dados reutilizavel para AuditingObject.
- WWPBaseObjects.DVB_SDTComboData - origem: WWP; modulo: WWPBaseObjects; familia: contrato de dados; papel: Contrato de dados reutilizavel para DVB_SDTComboData.
- WWPBaseObjects.DVB_SDTDropDownOptionsTitleSettingsIcons - origem: WWP; modulo: WWPBaseObjects; familia: contrato de dados; papel: Contrato de dados reutilizavel para DVB_SDTDropDownOptionsTitleSettingsIcons.
- WWPBaseObjects.WWPContext - origem: WWP; modulo: WWPBaseObjects; familia: contrato de dados; papel: Contrato de dados reutilizavel para PContext.
- WWPBaseObjects.WWPTransactionContext - origem: WWP; modulo: WWPBaseObjects; familia: contrato de dados; papel: Contrato de dados reutilizavel para PTransactionContext.
- sdBodySendGrid - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para sdBodySendGrid.
- sdCEPPortal - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para sdCEPPortal.
- sdtCombo - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para sdtCombo.
- sdtImplantacao - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para sdtImplantacao.
- sdtPedido - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para sdtPedido.
- sdtPedidoItem - origem: custom; modulo: <sem-modulo>; familia: contrato de dados; papel: Contrato de dados reutilizavel para sdtPedidoItem.

### Subtype Group (13)
- CEPBairro - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Objeto do projeto relacionado a Bairro.
- CEPCidade - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Objeto do projeto relacionado a Cidade.
- GrupoSistema - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Objeto do projeto relacionado a Grupo Sistema.
- K2BTools.Comments.CommentReplyTo - origem: K2B; modulo: K2BTools.Comments; familia: modelo de dados; papel: Objeto do projeto relacionado a Comment Reply To.
- K2BTools.Notifications.SubscriptionEventType - origem: K2B; modulo: K2BTools.Notifications; familia: modelo de dados; papel: Objeto do projeto relacionado a Subscription Event Type.
- MenuPai - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Objeto do projeto relacionado a Menu Pai.
- MenuSistema - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Objeto do projeto relacionado a Menu Sistema.
- PermissaoDerivada - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Objeto do projeto relacionado a Permissao Derivada.
- StProdutoBaseCodigoProdutoCodigo - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Objeto do projeto relacionado a St Produto Base Codigo Produto Codigo.
- stClienteSuperior - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Objeto do projeto relacionado a Cliente x X.
- stEmpresaSuperior - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Objeto do projeto relacionado a st Empresa Superior.
- stEnderecoPais - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Objeto do projeto relacionado a Endereço x Pais.
- stLicencaProduto - origem: custom; modulo: <sem-modulo>; familia: modelo de dados; papel: Objeto do projeto relacionado a Licença x Produto.

### Table (81)
- Arquivo - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade Arquivo.
- CNAE - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade CNAE.
- CadGrupoEconomico - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade CadGrupoEconomico.
- Cancelamento - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade Cancelamento.
- Cliente - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade Cliente.
- ClienteContato - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade ClienteContato.
- ClienteEndereco - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade ClienteEndereco.
- ClienteFaturamento - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade ClienteFaturamento.
- ClienteLog - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade ClienteLog.
- Composicao - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade Composicao.
- ComposicaoProduto - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade ComposicaoProduto.
- CriacaoBanco - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade CriacaoBanco.
- Cupom - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade Cupom.
- Empresa - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade Empresa.
- EmpresaCNAE - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade EmpresaCNAE.
- EmpresaCNAEEmpresa - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade EmpresaCNAEEmpresa.
- FormaPagamento - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade FormaPagamento.
- GEBairro - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade GEBairro.
- GECEP - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade GECEP.
- GECidade - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade GECidade.
- GEEndereco - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade GEEndereco.
- GEEstado - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade GEEstado.
- GELogradouro - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade GELogradouro.
- GEPais - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade GEPais.
- GERegiao - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade GERegiao.
- GETipoLogradouro - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade GETipoLogradouro.
- GETituloLogradouro - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade GETituloLogradouro.
- GEUsuario - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade GEUsuario.
- Grupo - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade Grupo.
- GrupoPermissao - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade GrupoPermissao.
- K2BT_ApplicationEventAttachment - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_ApplicationEventAttachment.
- K2BT_Comment - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_Comment.
- K2BT_CommentThread - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_CommentThread.
- K2BT_CommentViewStatus - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_CommentViewStatus.
- K2BT_DeliveryMedium - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_DeliveryMedium.
- K2BT_DeliveryMediumParameter - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_DeliveryMediumParameter.
- K2BT_DeliveryMediumRequiredTemplate - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_DeliveryMediumRequiredTemplate.
- K2BT_Event - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_Event.
- K2BT_EventType - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_EventType.
- K2BT_EventTypeDeliveryMedium - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_EventTypeDeliveryMedium.
- K2BT_EventTypeMessageTemplate - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_EventTypeMessageTemplate.
- K2BT_EvtTypeDelMethUsrPref - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_EvtTypeDelMethUsrPref.
- K2BT_GridColumns - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_GridColumns.
- K2BT_GridView - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_GridView.
- K2BT_Meeting - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_Meeting.
- K2BT_Notification - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_Notification.
- K2BT_NotificationDeliveryAttempt - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_NotificationDeliveryAttempt.
- K2BT_NotificationDeliveryStatus - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_NotificationDeliveryStatus.
- K2BT_NotificationNotificationMessage - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_NotificationNotificationMessage.
- K2BT_RowsPerPage - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_RowsPerPage.
- K2BT_Subscription - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_Subscription.
- K2BT_VisibleColumns - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_VisibleColumns.
- K2BT_WebNotificationClientInformation - origem: K2B; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade K2BT_WebNotificationClientInformation.
- Licenca - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade Licenca.
- ListaPreco - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade ListaPreco.
- ListaPrecoItem - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade ListaPrecoItem.
- Menu - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade Menu.
- Modulo - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade Modulo.
- MotivoPerda - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade MotivoPerda.
- OrigemMercadoria - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade OrigemMercadoria.
- Parametros - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade Parametros.
- Pedido - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade Pedido.
- PedidoContratos - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade PedidoContratos.
- PedidoProduto - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade PedidoProduto.
- PedidoTemporario - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade PedidoTemporario.
- PedidoTemporarioProdutos - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade PedidoTemporarioProdutos.
- Permissao - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade Permissao.
- PermissaoDerivada - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade PermissaoDerivada.
- Produto - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade Produto.
- ProdutoLicAdicional - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade ProdutoLicAdicional.
- ProdutoModulo - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade ProdutoModulo.
- ProdutoPreco - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade ProdutoPreco.
- RamoAtividade - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade RamoAtividade.
- Sistema - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade Sistema.
- TipoProduto - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade TipoProduto.
- UsuarioEmpresa - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade UsuarioEmpresa.
- UsuarioGrupo - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade UsuarioGrupo.
- Vendedor - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade Vendedor.
- VendedorContato - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade VendedorContato.
- VendedorEndereco - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade VendedorEndereco.
- dvBancosDados - origem: custom; modulo: <sem-modulo>; familia: persistencia; papel: Estrutura fisica persistida da entidade dvBancosDados.

### Theme Class (37)
- K2BT_CollapsibleMenuContainer - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Collapsible Menu Container.
- K2BT_CollapsibleMenuContainerVisible - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Collapsible Menu Container Visible.
- K2BT_FixedMenuCollapsed - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Fixed Menu Collapsed.
- K2BT_FixedMenuOpen - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Fixed Menu Open.
- K2BT_FreezeColumnTitles - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Freeze Column Titles.
- K2BT_GridSettingsSectionTitle - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Grid Settings Section Title.
- K2BT_GridSettingsSectionTitleClosed - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Grid Settings Section Title Closed.
- K2BT_MenuCollapsed - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Menu Collapsed.
- K2BT_NotificationContainer - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Notification Container.
- K2BT_NotificationsTableContainer - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Notifications Table Container.
- K2BT_SimpleECommerceEmptyImage - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Simple ECommerce Empty Image.
- K2BT_SimpleECommerceImage - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Simple ECommerce Image.
- K2BT_Tab - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Tab.
- K2BT_TabItem - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Tab Item.
- K2BT_TabItemSelected - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Tab Item Selected.
- K2BT_ToggleDark - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Toggle Dark.
- K2BT_UnreadNotificationContainer - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Unread Notification Container.
- K2BT_VerticalFiltersSection - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Vertical Filters Section.
- K2BT_VerticalFiltersSectionOpen - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Vertical Filters Section Open.
- K2BT_VerticalFiltersToggle - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Vertical Filters Toggle.
- K2BT_VerticalFiltersToggleOpen - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Vertical Filters Toggle Open.
- K2BT_VerticalFloatingFiltersSection - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Vertical Floating Filters Section.
- K2BT_VerticalFloatingFiltersToggle - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BT_Vertical Floating Filters Toggle.
- K2BToolsButton_BtnToggle - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools Button_Btn Toggle.
- K2BToolsButton_BtnToggleActive - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools Button_Btn Toggle Active.
- K2BToolsMenuContainer - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools Menu Container.
- K2BToolsMenuContainerCompact - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools Menu Container Compact.
- K2BToolsMenuContainerInvisibleCompact - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools Menu Container Invisible Compact.
- K2BToolsMenuContainerVisible - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools Menu Container Visible.
- K2BToolsMenuContainerVisibleCompact - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools Menu Container Visible Compact.
- K2BToolsTable_Invisible - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools Table_Invisible.
- K2BToolsTextBlock_PaginationDisabled - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools Text Block_Pagination Disabled.
- K2BToolsTextBlock_PaginationNormal - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por K2 BTools Text Block_Pagination Normal.
- MasterPage3 - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Master Page3.
- MasterPage4 - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Master Page4.
- SDPLegendLabel - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por SDPLegend Label.
- Section_Grid - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Section_Grid.

### Transaction (76)
- Arquivo - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Arquivo.
- Bairro - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Bairro.
- CEP - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade CEP.
- CNAE - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade CNAE.
- CadGrupoEconomico - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade CadGrupoEconomico.
- Cancelamento - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Cancelamento.
- Cidade - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Cidade.
- Cliente - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Cliente.
- ClienteConfig - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade ClienteConfig.
- ClienteContato - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade ClienteContato.
- ClienteEndereco - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade ClienteEndereco.
- ClienteFaturamento - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade ClienteFaturamento.
- ClienteLog - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade ClienteLog.
- Composicao - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Composicao.
- ComposicaoProduto - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade ComposicaoProduto.
- CriacaoBanco - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade CriacaoBanco.
- Cupom - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Cupom.
- Empresa - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Empresa.
- EmpresaCNAE - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade EmpresaCNAE.
- EmpresaCNAEEmpresa - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade EmpresaCNAEEmpresa.
- Endereco - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Endereco.
- Estado - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Estado.
- FormaPagamento - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade FormaPagamento.
- Grupo - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Grupo.
- GrupoPermissao - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade GrupoPermissao.
- K2BTools.Comments.Comment - origem: K2B; modulo: K2BTools.Comments; familia: cadastro transacional; papel: Objeto transacional principal da entidade Comment.
- K2BTools.Comments.CommentThread - origem: K2B; modulo: K2BTools.Comments; familia: cadastro transacional; papel: Objeto transacional principal da entidade CommentThread.
- K2BTools.Comments.CommentViewStatus - origem: K2B; modulo: K2BTools.Comments; familia: cadastro transacional; papel: Objeto transacional principal da entidade CommentViewStatus.
- K2BTools.Meetings.Meeting - origem: K2B; modulo: K2BTools.Meetings; familia: cadastro transacional; papel: Objeto transacional principal da entidade Meeting.
- K2BTools.Notifications.ApplicationEvent - origem: K2B; modulo: K2BTools.Notifications; familia: cadastro transacional; papel: Objeto transacional principal da entidade ApplicationEvent.
- K2BTools.Notifications.ApplicationEventAttachment - origem: K2B; modulo: K2BTools.Notifications; familia: cadastro transacional; papel: Objeto transacional principal da entidade ApplicationEventAttachment.
- K2BTools.Notifications.DeliveryMedia - origem: K2B; modulo: K2BTools.Notifications; familia: cadastro transacional; papel: Objeto transacional principal da entidade DeliveryMedia.
- K2BTools.Notifications.EventType - origem: K2B; modulo: K2BTools.Notifications; familia: cadastro transacional; papel: Objeto transacional principal da entidade EventType.
- K2BTools.Notifications.EventTypeDeliveryMedia - origem: K2B; modulo: K2BTools.Notifications; familia: cadastro transacional; papel: Objeto transacional principal da entidade EventTypeDeliveryMedia.
- K2BTools.Notifications.EventTypeMessageTemplate - origem: K2B; modulo: K2BTools.Notifications; familia: cadastro transacional; papel: Objeto transacional principal da entidade EventTypeMessageTemplate.
- K2BTools.Notifications.EvtTypeDelMedUsrPref - origem: K2B; modulo: K2BTools.Notifications; familia: cadastro transacional; papel: Objeto transacional principal da entidade EvtTypeDelMedUsrPref.
- K2BTools.Notifications.Notification - origem: K2B; modulo: K2BTools.Notifications; familia: cadastro transacional; papel: Objeto transacional principal da entidade Notification.
- K2BTools.Notifications.NotificationDeliveryAttempt - origem: K2B; modulo: K2BTools.Notifications; familia: cadastro transacional; papel: Objeto transacional principal da entidade NotificationDeliveryAttempt.
- K2BTools.Notifications.NotificationDeliveryStatus - origem: K2B; modulo: K2BTools.Notifications; familia: cadastro transacional; papel: Objeto transacional principal da entidade NotificationDeliveryStatus.
- K2BTools.Notifications.Subscription - origem: K2B; modulo: K2BTools.Notifications; familia: cadastro transacional; papel: Objeto transacional principal da entidade Subscription.
- K2BTools.Notifications.WebNotificationClientInformation - origem: K2B; modulo: K2BTools.Notifications; familia: cadastro transacional; papel: Objeto transacional principal da entidade WebNotificationClientInformation.
- K2BTools.UserPreferences.GridConfiguration - origem: K2B; modulo: K2BTools.UserPreferences; familia: cadastro transacional; papel: Objeto transacional principal da entidade GridConfiguration.
- K2BTools.UserPreferences.GridView - origem: K2B; modulo: K2BTools.UserPreferences; familia: cadastro transacional; papel: Objeto transacional principal da entidade GridView.
- K2BTools.UserPreferences.RowsPerPage - origem: K2B; modulo: K2BTools.UserPreferences; familia: cadastro transacional; papel: Objeto transacional principal da entidade RowsPerPage.
- K2BTools.UserPreferences.VisibleColumnRule - origem: K2B; modulo: K2BTools.UserPreferences; familia: cadastro transacional; papel: Objeto transacional principal da entidade VisibleColumnRule.
- Licenca - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Licenca.
- ListaPreco - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade ListaPreco.
- Logradouro - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Logradouro.
- Menu - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Menu.
- Modulo - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Modulo.
- MotivoPerda - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade MotivoPerda.
- OrigemMercadoria - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade OrigemMercadoria.
- Pais - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Pais.
- Parametros - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Parametros.
- Pedido - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Pedido.
- PedidoContratos - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade PedidoContratos.
- PedidoTemporario - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade PedidoTemporario.
- PedidoTemporarioProdutos - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade PedidoTemporarioProdutos.
- Permissao - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Permissao.
- PermissaoDerivada - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade PermissaoDerivada.
- Produto - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Produto.
- ProdutoModulo - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade ProdutoModulo.
- ProdutoPreco - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade ProdutoPreco.
- RamoAtividade - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade RamoAtividade.
- Regiao - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Regiao.
- Sistema - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Sistema.
- TipoLogradouro - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade TipoLogradouro.
- TipoProduto - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade TipoProduto.
- TituloLogradouro - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade TituloLogradouro.
- Usuario - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Usuario.
- UsuarioEmpresa - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade UsuarioEmpresa.
- UsuarioGrupo - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade UsuarioGrupo.
- Vendedor - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade Vendedor.
- VendedorContato - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade VendedorContato.
- VendedorEndereco - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade VendedorEndereco.
- dvBancosDados - origem: custom; modulo: <sem-modulo>; familia: cadastro transacional; papel: Objeto transacional principal da entidade dvBancosDados.

### Trn Form (50)
- K2BTools.Notifications.K2BTrnFormApplicationEvent - origem: K2B; modulo: K2BTools.Notifications; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade ApplicationEvent.
- K2BTools.Notifications.K2BTrnFormDeliveryMedia - origem: K2B; modulo: K2BTools.Notifications; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade DeliveryMedia.
- K2BTools.Notifications.K2BTrnFormEventType - origem: K2B; modulo: K2BTools.Notifications; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade EventType.
- K2BTools.Notifications.K2BTrnFormEventTypeDeliveryMedia - origem: K2B; modulo: K2BTools.Notifications; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade EventTypeDeliveryMedia.
- K2BTools.Notifications.K2BTrnFormEventTypeMessageTemplate - origem: K2B; modulo: K2BTools.Notifications; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade EventTypeMessageTemplate.
- K2BTools.Notifications.K2BTrnFormNotification - origem: K2B; modulo: K2BTools.Notifications; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Notification.
- K2BTools.Notifications.K2BTrnFormSubscription - origem: K2B; modulo: K2BTools.Notifications; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Subscription.
- K2BTools.UserPreferences.K2BTrnFormRowsPerPage - origem: K2B; modulo: K2BTools.UserPreferences; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade RowsPerPage.
- K2BTools.UserPreferences.K2BTrnFormVisibleColumnRule - origem: K2B; modulo: K2BTools.UserPreferences; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade VisibleColumnRule.
- K2BTrnFormBairro - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Bairro.
- K2BTrnFormCEP - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade CEP.
- K2BTrnFormCNAE - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade CNAE.
- K2BTrnFormCadGrupoEconomico - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade CadGrupoEconomico.
- K2BTrnFormCidade - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Cidade.
- K2BTrnFormCliente - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Cliente.
- K2BTrnFormClienteConfig - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade ClienteConfig.
- K2BTrnFormClienteContato - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade ClienteContato.
- K2BTrnFormClienteEndereco - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade ClienteEndereco.
- K2BTrnFormClienteLog - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade ClienteLog.
- K2BTrnFormComposicao - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Composicao.
- K2BTrnFormComposicaoProduto - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade ComposicaoProduto.
- K2BTrnFormCriacaoBanco - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade CriacaoBanco.
- K2BTrnFormCupom - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Cupom.
- K2BTrnFormEmpresa - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Empresa.
- K2BTrnFormEndereco - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Endereco.
- K2BTrnFormEstado - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Estado.
- K2BTrnFormFormaPagamento - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade FormaPagamento.
- K2BTrnFormGrupo - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Grupo.
- K2BTrnFormLicenca - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Licenca.
- K2BTrnFormListaPreco - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade ListaPreco.
- K2BTrnFormLogradouro - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Logradouro.
- K2BTrnFormMenu - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Menu.
- K2BTrnFormModulo - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Modulo.
- K2BTrnFormMotivoPerda - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade MotivoPerda.
- K2BTrnFormOrigemMercadoria - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade OrigemMercadoria.
- K2BTrnFormPais - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Pais.
- K2BTrnFormParametros - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Parametros.
- K2BTrnFormPedido - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Pedido.
- K2BTrnFormProduto - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Produto.
- K2BTrnFormProdutoPreco - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade ProdutoPreco.
- K2BTrnFormRamoAtividade - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade RamoAtividade.
- K2BTrnFormRegiao - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Regiao.
- K2BTrnFormSistema - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Sistema.
- K2BTrnFormTipoLogradouro - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade TipoLogradouro.
- K2BTrnFormTipoProduto - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade TipoProduto.
- K2BTrnFormTituloLogradouro - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade TituloLogradouro.
- K2BTrnFormUsuario - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Usuario.
- K2BTrnFormVendedor - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade Vendedor.
- K2BTrnFormVendedorContato - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade VendedorContato.
- K2BTrnFormVendedorEndereco - origem: K2B; modulo: <sem-modulo>; familia: pattern de formulario transacional; papel: Metadados de formulario K2B para a entidade VendedorEndereco.

### User Control (13)
- K2BT_ActionGroup - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Action Group.
- K2BT_Component - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Component.
- K2BT_ConfirmDialog - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Confirm Dialog.
- K2BT_ExtendedCombobox - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Dynamic Combo Box K2BTools.
- K2BT_ModalWindow - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Modal Window.
- K2BT_Stepper - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Stepper K2BTools.
- K2BT_ToggleBar - origem: K2B; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por Toggle Bar K2BTools.
- K2BTools.Controls.ErrorDialog - origem: K2B; modulo: K2BTools.Controls; familia: ui e design system; papel: Recurso visual/UX usado por Error Dialog.
- K2BTools.Controls.ExtendedButton - origem: K2B; modulo: K2BTools.Controls; familia: ui e design system; papel: Recurso visual/UX usado por Extended Button.
- K2BTools.Controls.IconsetImageButton - origem: K2B; modulo: K2BTools.Controls; familia: ui e design system; papel: Recurso visual/UX usado por Iconset Image Button.
- K2BTools.Controls.PagingBar - origem: K2B; modulo: K2BTools.Controls; familia: ui e design system; papel: Recurso visual/UX usado por Paging Bar.
- K2BTools.DesignSystems.Aries.NotificationsButton - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui e design system; papel: Recurso visual/UX usado por Notifications Button.
- ucClipboard - origem: custom; modulo: <sem-modulo>; familia: ui e design system; papel: Recurso visual/UX usado por uc Clipboard.

### Web Master Panel (351)
- AcessoNegado - origem: custom; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para AcessoNegado.
- BairroGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para BairroGeneral.
- CEPGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para CEPGeneral.
- CNAEGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para CNAEGeneral.
- CadGrupoEconomicoGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para CadGrupoEconomicoGeneral.
- CidadeGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para CidadeGeneral.
- ClienteClienteContatoWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para ClienteClienteContatoWC.
- ClienteClienteEnderecoWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para ClienteClienteEnderecoWC.
- ClienteClienteLogWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para ClienteClienteLogWC.
- ClienteConfigGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para ClienteConfigGeneral.
- ClienteContatoGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para ClienteContatoGeneral.
- ClienteEnderecoGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para ClienteEnderecoGeneral.
- ClienteGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para ClienteGeneral.
- ClienteLogGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para ClienteLogGeneral.
- ComposicaoComposicaoProdutoWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para ComposicaoComposicaoProdutoWC.
- ComposicaoGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para ComposicaoGeneral.
- ComposicaoProdutoGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para ComposicaoProdutoGeneral.
- CriacaoBancoGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para CriacaoBancoGeneral.
- CupomGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para CupomGeneral.
- EmpresaEmpresaWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EmpresaEmpresaWC.
- EmpresaGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EmpresaGeneral.
- EnderecoGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EnderecoGeneral.
- EntityManagerBairro - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerBairro.
- EntityManagerCEP - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerCEP.
- EntityManagerCNAE - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerCNAE.
- EntityManagerCadGrupoEconomico - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerCadGrupoEconomico.
- EntityManagerCidade - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerCidade.
- EntityManagerCliente - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerCliente.
- EntityManagerClienteConfig - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerClienteConfig.
- EntityManagerClienteContato - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerClienteContato.
- EntityManagerClienteEndereco - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerClienteEndereco.
- EntityManagerClienteLog - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerClienteLog.
- EntityManagerComposicao - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerComposicao.
- EntityManagerComposicaoProduto - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerComposicaoProduto.
- EntityManagerCriacaoBanco - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerCriacaoBanco.
- EntityManagerCupom - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerCupom.
- EntityManagerEmpresa - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerEmpresa.
- EntityManagerEndereco - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerEndereco.
- EntityManagerEstado - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerEstado.
- EntityManagerFormaPagamento - origem: hibrido (K2B + GAM); modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerFormaPagamento.
- EntityManagerGrupo - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerGrupo.
- EntityManagerLicenca - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerLicenca.
- EntityManagerListaPreco - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerListaPreco.
- EntityManagerLogradouro - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerLogradouro.
- EntityManagerMenu - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerMenu.
- EntityManagerModulo - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerModulo.
- EntityManagerMotivoPerda - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerMotivoPerda.
- EntityManagerOrigemMercadoria - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerOrigemMercadoria.
- EntityManagerPais - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerPais.
- EntityManagerParametros - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerParametros.
- EntityManagerPedido - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerPedido.
- EntityManagerProduto - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerProduto.
- EntityManagerProdutoPreco - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerProdutoPreco.
- EntityManagerRamoAtividade - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerRamoAtividade.
- EntityManagerRegiao - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerRegiao.
- EntityManagerSistema - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerSistema.
- EntityManagerTipoLogradouro - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerTipoLogradouro.
- EntityManagerTipoProduto - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerTipoProduto.
- EntityManagerTituloLogradouro - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerTituloLogradouro.
- EntityManagerUsuario - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerUsuario.
- EntityManagerVendedor - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerVendedor.
- EntityManagerVendedorContato - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerVendedorContato.
- EntityManagerVendedorEndereco - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EntityManagerVendedorEndereco.
- EstadoGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para EstadoGeneral.
- FormaPagamentoGeneral - origem: hibrido (K2B + GAM); modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para FormaPagamentoGeneral.
- GAMExampleActivateUserAccount - origem: GAM; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para GAMExampleActivateUserAccount.
- GAMExampleChangePassword - origem: GAM; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para GAMExampleChangePassword.
- GAMExampleIDPLogin - origem: GAM; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para GAMExampleIDPLogin.
- GAMExampleLogin - origem: GAM; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para GAMExampleLogin.
- GAMExampleNotAuthorized - origem: GAM; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para GAMExampleNotAuthorized.
- GAMExampleOTPAuthentication - origem: GAM; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para GAMExampleOTPAuthentication.
- GAMExampleRecoverPasswordStep1 - origem: GAM; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para GAMExampleRecoverPasswordStep1.
- GAMExampleRecoverPasswordStep2 - origem: GAM; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para GAMExampleRecoverPasswordStep2.
- GAMExampleRegisterUser - origem: GAM; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para GAMExampleRegisterUser.
- GAMExampleSSOLogin - origem: GAM; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para GAMExampleSSOLogin.
- GAMExampleUpdateRegisterUser - origem: GAM; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para GAMExampleUpdateRegisterUser.
- GAMHome - origem: GAM; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para GAMHome.
- General.UI.MasterPrompt - origem: custom; modulo: General.UI; familia: ui web; papel: Painel web mestre para MasterPrompt.
- General.UI.MasterUnanimoSidebar - origem: custom; modulo: General.UI; familia: ui web; papel: Painel web mestre para MasterUnanimoSidebar.
- GrupoGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para GrupoGeneral.
- K2BChangePassword - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para K2BChangePassword.
- K2BFSG.ActivateUserAccount - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para ActivateUserAccount.
- K2BFSG.AddPermissionChildren - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para AddPermissionChildren.
- K2BFSG.ApplicationHome - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para ApplicationHome.
- K2BFSG.ApplicationMenuWC - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para ApplicationMenuWC.
- K2BFSG.ChangePassword - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para ChangePassword.
- K2BFSG.ChangeRepository - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para ChangeRepository.
- K2BFSG.EmailSent - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para EmailSent.
- K2BFSG.EntryApplication - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para EntryApplication.
- K2BFSG.EntryApplicationPermission - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para EntryApplicationPermission.
- K2BFSG.EntryAuthenticationType - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para EntryAuthenticationType.
- K2BFSG.EntryConnection - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para EntryConnection.
- K2BFSG.EntryMenu - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para EntryMenu.
- K2BFSG.EntryMenuOption - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para EntryMenuOption.
- K2BFSG.EntryRepository - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para EntryRepository.
- K2BFSG.EntryRole - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para EntryRole.
- K2BFSG.EntrySecurityPolicy - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para EntrySecurityPolicy.
- K2BFSG.EntryUser - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para EntryUser.
- K2BFSG.EventSubscriptionEntry - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para EventSubscriptionEntry.
- K2BFSG.ForceChangePassword - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para ForceChangePassword.
- K2BFSG.GAMConfiguration - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para GAMConfiguration.
- K2BFSG.K2BToolsAccessDenied - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para K2BToolsAccessDenied.
- K2BFSG.Login - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para Login.
- K2BFSG.Logout - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para Logout.
- K2BFSG.OTPAuthentication - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para OTPAuthentication.
- K2BFSG.PermissionChildren - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para PermissionChildren.
- K2BFSG.RecoverPasswordStep1 - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para RecoverPasswordStep1.
- K2BFSG.RecoverPasswordStep2 - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para RecoverPasswordStep2.
- K2BFSG.RegisterUser - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para RegisterUser.
- K2BFSG.RegisterUserSuccess - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para RegisterUserSuccess.
- K2BFSG.RemoteLogin - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para RemoteLogin.
- K2BFSG.RepositoryConfiguration - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para RepositoryConfiguration.
- K2BFSG.RoleAddPermission - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para RoleAddPermission.
- K2BFSG.RoleAddUser - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para RoleAddUser.
- K2BFSG.RoleSelectChildren - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para RoleSelectChildren.
- K2BFSG.RoleSelectPermission - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para RoleSelectPermission.
- K2BFSG.RoleUsers - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para RoleUsers.
- K2BFSG.SSOLogin - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para SSOLogin.
- K2BFSG.SecBackendHome - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para SecBackendHome.
- K2BFSG.SetPassword - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para SetPassword.
- K2BFSG.TestAuthenticationType - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para TestAuthenticationType.
- K2BFSG.UserAddRole - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para UserAddRole.
- K2BFSG.UserTotpActivation - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para UserTotpActivation.
- K2BFSG.WCAuthenticationTypeEntryGeneral - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para WCAuthenticationTypeEntryGeneral.
- K2BFSG.WCAuthenticationTypeEntryOauth20 - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para WCAuthenticationTypeEntryOauth20.
- K2BFSG.WCAuthenticationTypeEntrySaml20 - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Painel web mestre para WCAuthenticationTypeEntrySaml20.
- K2BFSG.WWApplication - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Listagem/manutencao Work With da entidade Application.
- K2BFSG.WWApplicationPermission - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Listagem/manutencao Work With da entidade ApplicationPermission.
- K2BFSG.WWAuthType - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Listagem/manutencao Work With da entidade AuthType.
- K2BFSG.WWConnections - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Listagem/manutencao Work With da entidade Connections.
- K2BFSG.WWEventSubscription - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Listagem/manutencao Work With da entidade EventSubscription.
- K2BFSG.WWMenu - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Listagem/manutencao Work With da entidade Menu.
- K2BFSG.WWMenuOptions - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Listagem/manutencao Work With da entidade MenuOptions.
- K2BFSG.WWRepositories - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Listagem/manutencao Work With da entidade Repositories.
- K2BFSG.WWRole - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Listagem/manutencao Work With da entidade Role.
- K2BFSG.WWSecurityPolicy - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Listagem/manutencao Work With da entidade SecurityPolicy.
- K2BFSG.WWUser - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Listagem/manutencao Work With da entidade User.
- K2BFSG.WWUserRole - origem: K2B; modulo: K2BFSG; familia: ui web; papel: Listagem/manutencao Work With da entidade UserRole.
- K2BHome - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para K2BHome.
- K2BLogout - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para K2BLogout.
- K2BNotAuthorized - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para K2BNotAuthorized.
- K2BT_MasterPage - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para K2BT_MasterPage.
- K2BT_ViewAllNotifications - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para K2BT_ViewAllNotifications.
- K2BTools.Comments.EntityComments - origem: K2B; modulo: K2BTools.Comments; familia: ui web; papel: Painel web mestre para EntityComments.
- K2BTools.Comments.ThreadView - origem: K2B; modulo: K2BTools.Comments; familia: ui web; papel: Painel web mestre para ThreadView.
- K2BTools.DesignSystems.Aries.CollectionViewLayout - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para CollectionViewLayout.
- K2BTools.DesignSystems.Aries.EntityManagerComponentsLayout - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para EntityManagerComponentsLayout.
- K2BTools.DesignSystems.Aries.EntityManagerLayout - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para EntityManagerLayout.
- K2BTools.DesignSystems.Aries.GeneralLayout - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para GeneralLayout.
- K2BTools.DesignSystems.Aries.GridSettings - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para GridSettings.
- K2BTools.DesignSystems.Aries.ImportPreviewLayout - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para ImportPreviewLayout.
- K2BTools.DesignSystems.Aries.MasterPage1_VerticalMenu - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para MasterPage1_VerticalMenu.
- K2BTools.DesignSystems.Aries.MasterPage2_HorizontalMenu - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para MasterPage2_HorizontalMenu.
- K2BTools.DesignSystems.Aries.MasterPage3_VerticalMenu - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para MasterPage3_VerticalMenu.
- K2BTools.DesignSystems.Aries.MasterPage4_VerticalMenu - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para MasterPage4_VerticalMenu.
- K2BTools.DesignSystems.Aries.MasterPage5_VerticalMenu - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para MasterPage5_VerticalMenu.
- K2BTools.DesignSystems.Aries.MasterPage6_VerticalMenu - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para MasterPage6_VerticalMenu.
- K2BTools.DesignSystems.Aries.MasterPage7_VerticalMenu - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para MasterPage7_VerticalMenu.
- K2BTools.DesignSystems.Aries.MasterPage8_MegaMenu - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para MasterPage8_MegaMenu.
- K2BTools.DesignSystems.Aries.NotificationsViewer - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para NotificationsViewer.
- K2BTools.DesignSystems.Aries.PromptLayout - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para PromptLayout.
- K2BTools.DesignSystems.Aries.PromptLayoutAlwaysVisibleFilters - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para PromptLayoutAlwaysVisibleFilters.
- K2BTools.DesignSystems.Aries.PromptLayoutVerticalFixedFilters - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para PromptLayoutVerticalFixedFilters.
- K2BTools.DesignSystems.Aries.PromptLayoutVerticalFloatingFilters - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para PromptLayoutVerticalFloatingFilters.
- K2BTools.DesignSystems.Aries.PromptLayoutVerticalSlideFilters - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para PromptLayoutVerticalSlideFilters.
- K2BTools.DesignSystems.Aries.SampleFooterComponent - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para SampleFooterComponent.
- K2BTools.DesignSystems.Aries.SearchResult - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para SearchResult.
- K2BTools.DesignSystems.Aries.SearchResultEntityWC - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para SearchResultEntityWC.
- K2BTools.DesignSystems.Aries.SubWWLayout - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para SubWWLayout.
- K2BTools.DesignSystems.Aries.SubWWLayoutAlwaysVisibleFilters - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para SubWWLayoutAlwaysVisibleFilters.
- K2BTools.DesignSystems.Aries.SubWWLayoutVerticalFixedFilters - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para SubWWLayoutVerticalFixedFilters.
- K2BTools.DesignSystems.Aries.SubWWLayoutVerticalFloatingFilters - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para SubWWLayoutVerticalFloatingFilters.
- K2BTools.DesignSystems.Aries.SubWWLayoutVerticalSlideFilters - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para SubWWLayoutVerticalSlideFilters.
- K2BTools.DesignSystems.Aries.SubWWTwoPaneLayout - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para SubWWTwoPaneLayout.
- K2BTools.DesignSystems.Aries.TabbedViewForUniversalSearch - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para TabbedViewForUniversalSearch.
- K2BTools.DesignSystems.Aries.UIConfiguration - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para UIConfiguration.
- K2BTools.DesignSystems.Aries.ViewAllNotifications - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para ViewAllNotifications.
- K2BTools.DesignSystems.Aries.WPDLayout_SelectionBottom - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para WPDLayout_SelectionBottom.
- K2BTools.DesignSystems.Aries.WPDLayout_SelectionRight - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para WPDLayout_SelectionRight.
- K2BTools.DesignSystems.Aries.WPDLayout_SelectionTab - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para WPDLayout_SelectionTab.
- K2BTools.DesignSystems.Aries.WWLayout - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Listagem/manutencao Work With da entidade Layout.
- K2BTools.DesignSystems.Aries.WWLayoutAlwaysVisibleFilters - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Listagem/manutencao Work With da entidade LayoutAlwaysVisibleFilters.
- K2BTools.DesignSystems.Aries.WWLayoutVerticalFixedFilters - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Listagem/manutencao Work With da entidade LayoutVerticalFixedFilters.
- K2BTools.DesignSystems.Aries.WWLayoutVerticalFloatingFilters - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Listagem/manutencao Work With da entidade LayoutVerticalFloatingFilters.
- K2BTools.DesignSystems.Aries.WWLayoutVerticalSlideFilters - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Listagem/manutencao Work With da entidade LayoutVerticalSlideFilters.
- K2BTools.DesignSystems.Aries.WWTwoPaneLayout - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Listagem/manutencao Work With da entidade TwoPaneLayout.
- K2BTools.DesignSystems.Aries.WWTwoPaneLayoutAlwaysVisibleFilters - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Listagem/manutencao Work With da entidade TwoPaneLayoutAlwaysVisibleFilters.
- K2BTools.DesignSystems.Aries.WebPanelDesignerLayout - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para WebPanelDesignerLayout.
- K2BTools.DesignSystems.Aries.WebPanelDesignerLayoutAlwaysVisibleFilters - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para WebPanelDesignerLayoutAlwaysVisibleFilters.
- K2BTools.DesignSystems.Aries.WebPanelDesignerLayoutVerticalFixedFilters - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para WebPanelDesignerLayoutVerticalFixedFilters.
- K2BTools.DesignSystems.Aries.WebPanelDesignerLayoutVerticalFloatingFilters - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para WebPanelDesignerLayoutVerticalFloatingFilters.
- K2BTools.DesignSystems.Aries.WebPanelDesignerLayoutVerticalSlideFilters - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para WebPanelDesignerLayoutVerticalSlideFilters.
- K2BTools.DesignSystems.Aries.WizardBasicLayout - origem: K2B; modulo: K2BTools.DesignSystems.Aries; familia: ui web; papel: Painel web mestre para WizardBasicLayout.
- K2BTools.DesignSystems.Common.CardPhotoActions - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para CardPhotoActions.
- K2BTools.DesignSystems.Common.CardPhotoCompact - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para CardPhotoCompact.
- K2BTools.DesignSystems.Common.CardWithSummary - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para CardWithSummary.
- K2BTools.DesignSystems.Common.CardWithSummaryVariant1 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para CardWithSummaryVariant1.
- K2BTools.DesignSystems.Common.DashboardKPIComponent1_Color1 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DashboardKPIComponent1_Color1.
- K2BTools.DesignSystems.Common.DashboardKPIComponent1_Color2 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DashboardKPIComponent1_Color2.
- K2BTools.DesignSystems.Common.DashboardKPIComponent1_Color3 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DashboardKPIComponent1_Color3.
- K2BTools.DesignSystems.Common.DashboardKPIComponent1_Color4 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DashboardKPIComponent1_Color4.
- K2BTools.DesignSystems.Common.DashboardKPIComponent1_Color5 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DashboardKPIComponent1_Color5.
- K2BTools.DesignSystems.Common.DashboardKPIComponent2_Color1 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DashboardKPIComponent2_Color1.
- K2BTools.DesignSystems.Common.DashboardKPIComponent2_Color2 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DashboardKPIComponent2_Color2.
- K2BTools.DesignSystems.Common.DashboardKPIComponent2_Color3 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DashboardKPIComponent2_Color3.
- K2BTools.DesignSystems.Common.DashboardKPIComponent2_Color4 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DashboardKPIComponent2_Color4.
- K2BTools.DesignSystems.Common.DashboardKPIComponent2_Color5 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DashboardKPIComponent2_Color5.
- K2BTools.DesignSystems.Common.DashboardKPIComponent3_Color1 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DashboardKPIComponent3_Color1.
- K2BTools.DesignSystems.Common.DashboardKPIComponent3_Color2 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DashboardKPIComponent3_Color2.
- K2BTools.DesignSystems.Common.DashboardKPIComponent3_Color3 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DashboardKPIComponent3_Color3.
- K2BTools.DesignSystems.Common.DashboardKPIComponent3_Color4 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DashboardKPIComponent3_Color4.
- K2BTools.DesignSystems.Common.DashboardKPIComponent3_Color5 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DashboardKPIComponent3_Color5.
- K2BTools.DesignSystems.Common.DashboardKPIComponent4_Color1 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DashboardKPIComponent4_Color1.
- K2BTools.DesignSystems.Common.DashboardKPIComponent4_Color2 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DashboardKPIComponent4_Color2.
- K2BTools.DesignSystems.Common.DashboardKPIComponent4_Color3 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DashboardKPIComponent4_Color3.
- K2BTools.DesignSystems.Common.DashboardKPIComponent4_Color4 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DashboardKPIComponent4_Color4.
- K2BTools.DesignSystems.Common.DashboardKPIComponent4_Color5 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DashboardKPIComponent4_Color5.
- K2BTools.DesignSystems.Common.DetailPopOver - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DetailPopOver.
- K2BTools.DesignSystems.Common.DetailVariant1 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DetailVariant1.
- K2BTools.DesignSystems.Common.DetailVariant2 - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DetailVariant2.
- K2BTools.DesignSystems.Common.DetailWithPhoto - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para DetailWithPhoto.
- K2BTools.DesignSystems.Common.GenericEntityList - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para GenericEntityList.
- K2BTools.DesignSystems.Common.GenericEntityListWithImage - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para GenericEntityListWithImage.
- K2BTools.DesignSystems.Common.NotificationList - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para NotificationList.
- K2BTools.DesignSystems.Common.PhotoWithTitle - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para PhotoWithTitle.
- K2BTools.DesignSystems.Common.SelectedItem - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para SelectedItem.
- K2BTools.DesignSystems.Common.SelectedItemTag - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para SelectedItemTag.
- K2BTools.DesignSystems.Common.SimplePriceList - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para SimplePriceList.
- K2BTools.DesignSystems.Common.StructuredList - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para StructuredList.
- K2BTools.DesignSystems.Common.StructuredPeopleList - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para StructuredPeopleList.
- K2BTools.DesignSystems.Common.Timeline - origem: K2B; modulo: K2BTools.DesignSystems.Common; familia: ui web; papel: Painel web mestre para Timeline.
- K2BTools.Meetings.MeetingJitsiWC - origem: K2B; modulo: K2BTools.Meetings; familia: ui web; papel: Painel web mestre para MeetingJitsiWC.
- K2BTools.Meetings.MeetingTwilioWC - origem: K2B; modulo: K2BTools.Meetings; familia: ui web; papel: Painel web mestre para MeetingTwilioWC.
- K2BTools.Meetings.MeetingViewer - origem: K2B; modulo: K2BTools.Meetings; familia: ui web; papel: Painel web mestre para MeetingViewer.
- K2BTools.Notifications.ApplicationEventGeneral - origem: K2B; modulo: K2BTools.Notifications; familia: ui web; papel: Painel web mestre para ApplicationEventGeneral.
- K2BTools.Notifications.ApplicationEventNotificationWC - origem: K2B; modulo: K2BTools.Notifications; familia: ui web; papel: Painel web mestre para ApplicationEventNotificationWC.
- K2BTools.Notifications.ApplicationEventViewRelevantData - origem: K2B; modulo: K2BTools.Notifications; familia: ui web; papel: Painel web mestre para ApplicationEventViewRelevantData.
- K2BTools.Notifications.EntityManagerApplicationEvent - origem: K2B; modulo: K2BTools.Notifications; familia: ui web; papel: Painel web mestre para EntityManagerApplicationEvent.
- K2BTools.Notifications.EntityManagerEventType - origem: K2B; modulo: K2BTools.Notifications; familia: ui web; papel: Painel web mestre para EntityManagerEventType.
- K2BTools.Notifications.EntityManagerNotification - origem: K2B; modulo: K2BTools.Notifications; familia: ui web; papel: Painel web mestre para EntityManagerNotification.
- K2BTools.Notifications.EventConfigurationCenter - origem: K2B; modulo: K2BTools.Notifications; familia: ui web; papel: Painel web mestre para EventConfigurationCenter.
- K2BTools.Notifications.EventTypeApplicationEventWC - origem: K2B; modulo: K2BTools.Notifications; familia: ui web; papel: Painel web mestre para EventTypeApplicationEventWC.
- K2BTools.Notifications.EventTypeEventTypeDeliveryMediaWC - origem: K2B; modulo: K2BTools.Notifications; familia: ui web; papel: Painel web mestre para EventTypeEventTypeDeliveryMediaWC.
- K2BTools.Notifications.EventTypeEventTypeMessageTemplateWC - origem: K2B; modulo: K2BTools.Notifications; familia: ui web; papel: Painel web mestre para EventTypeEventTypeMessageTemplateWC.
- K2BTools.Notifications.EventTypeGeneral - origem: K2B; modulo: K2BTools.Notifications; familia: ui web; papel: Painel web mestre para EventTypeGeneral.
- K2BTools.Notifications.EventTypeParametersWC - origem: K2B; modulo: K2BTools.Notifications; familia: ui web; papel: Painel web mestre para EventTypeParametersWC.
- K2BTools.Notifications.EventTypeSubscriptionWC - origem: K2B; modulo: K2BTools.Notifications; familia: ui web; papel: Painel web mestre para EventTypeSubscriptionWC.
- K2BTools.Notifications.K2BAttributeValueCollectionEditor - origem: K2B; modulo: K2BTools.Notifications; familia: ui web; papel: Painel web mestre para K2BAttributeValueCollectionEditor.
- K2BTools.Notifications.NotificationGeneral - origem: K2B; modulo: K2BTools.Notifications; familia: ui web; papel: Painel web mestre para NotificationGeneral.
- K2BTools.Notifications.NotificationNotificationDeliveryStatusWC - origem: K2B; modulo: K2BTools.Notifications; familia: ui web; papel: Painel web mestre para NotificationNotificationDeliveryStatusWC.
- K2BTools.Notifications.UserPrompt - origem: K2B; modulo: K2BTools.Notifications; familia: ui web; papel: Painel web mestre para UserPrompt.
- K2BTools.Notifications.WWApplicationEvent - origem: K2B; modulo: K2BTools.Notifications; familia: ui web; papel: Listagem/manutencao Work With da entidade ApplicationEvent.
- K2BTools.Notifications.WWDeliveryMedia - origem: K2B; modulo: K2BTools.Notifications; familia: ui web; papel: Listagem/manutencao Work With da entidade DeliveryMedia.
- K2BTools.Notifications.WWEventType - origem: K2B; modulo: K2BTools.Notifications; familia: ui web; papel: Listagem/manutencao Work With da entidade EventType.
- K2BTools.UserPreferences.EntityManagerRowsPerPage - origem: K2B; modulo: K2BTools.UserPreferences; familia: ui web; papel: Painel web mestre para EntityManagerRowsPerPage.
- K2BTools.UserPreferences.EntityManagerVisibleColumnRule - origem: K2B; modulo: K2BTools.UserPreferences; familia: ui web; papel: Painel web mestre para EntityManagerVisibleColumnRule.
- K2BTools.UserPreferences.RowsPerPageGeneral - origem: K2B; modulo: K2BTools.UserPreferences; familia: ui web; papel: Painel web mestre para RowsPerPageGeneral.
- K2BTools.UserPreferences.SetDefaultRows - origem: K2B; modulo: K2BTools.UserPreferences; familia: ui web; papel: Painel web mestre para SetDefaultRows.
- K2BTools.UserPreferences.VisibleColumnRuleGeneral - origem: K2B; modulo: K2BTools.UserPreferences; familia: ui web; papel: Painel web mestre para VisibleColumnRuleGeneral.
- K2BTools.UserPreferences.WWGridConfiguration - origem: K2B; modulo: K2BTools.UserPreferences; familia: ui web; papel: Listagem/manutencao Work With da entidade GridConfiguration.
- K2BTools.UserPreferences.WWGridView - origem: K2B; modulo: K2BTools.UserPreferences; familia: ui web; papel: Listagem/manutencao Work With da entidade GridView.
- K2BTools.UserPreferences.WWRowsPerPage - origem: K2B; modulo: K2BTools.UserPreferences; familia: ui web; papel: Listagem/manutencao Work With da entidade RowsPerPage.
- K2BTools.UserPreferences.WWVisibleColumnRule - origem: K2B; modulo: K2BTools.UserPreferences; familia: ui web; papel: Listagem/manutencao Work With da entidade VisibleColumnRule.
- K2BToolsComponentPlaceHolder - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para K2BToolsComponentPlaceHolder.
- K2BToolsTabsTitleComponent - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para K2BToolsTabsTitleComponent.
- LicencaGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para LicencaGeneral.
- ListaPrecoGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para ListaPrecoGeneral.
- LoginTeoCompErp - origem: custom; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para LoginTeoCompErp.
- LogradouroGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para LogradouroGeneral.
- MenuGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para MenuGeneral.
- ModuloGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para ModuloGeneral.
- MotivoPerdaGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para MotivoPerdaGeneral.
- NaoAutorizado - origem: custom; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para NaoAutorizado.
- OrigemMercadoriaGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para OrigemMercadoriaGeneral.
- PaisGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para PaisGeneral.
- ParametrosGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para ParametrosGeneral.
- PedidoGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para PedidoGeneral.
- ProdutoGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para ProdutoGeneral.
- ProdutoPrecoGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para ProdutoPrecoGeneral.
- ProdutoProdutoPrecoWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para ProdutoProdutoPrecoWC.
- RamoAtividadeGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para RamoAtividadeGeneral.
- RecuperarSenhaPassoDois - origem: custom; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para RecuperarSenhaPassoDois.
- RecuperarSenhaPassoUm - origem: custom; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para RecuperarSenhaPassoUm.
- RegiaoGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para RegiaoGeneral.
- SistemaGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para SistemaGeneral.
- TipoLogradouroGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para TipoLogradouroGeneral.
- TipoProdutoGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para TipoProdutoGeneral.
- TituloLogradouroGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para TituloLogradouroGeneral.
- UsuarioGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para UsuarioGeneral.
- VendedorContatoGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para VendedorContatoGeneral.
- VendedorEnderecoGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para VendedorEnderecoGeneral.
- VendedorGeneral - origem: K2B; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para VendedorGeneral.
- VendedorVendedorContatoWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para VendedorVendedorContatoWC.
- VendedorVendedorEnderecoWC - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para VendedorVendedorEnderecoWC.
- WWBairro - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade Bairro.
- WWCEP - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade CEP.
- WWCNAE - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade CNAE.
- WWCadGrupoEconomico - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade CadGrupoEconomico.
- WWCidade - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade Cidade.
- WWCliente - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade Cliente.
- WWClienteConfig - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade ClienteConfig.
- WWClienteContato - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade ClienteContato.
- WWClienteEndereco - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade ClienteEndereco.
- WWClienteLog - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade ClienteLog.
- WWComposicao - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade Composicao.
- WWComposicaoProduto - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade ComposicaoProduto.
- WWCriacaoBanco - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade CriacaoBanco.
- WWCupom - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade Cupom.
- WWEmpresa - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade Empresa.
- WWEndereco - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade Endereco.
- WWEstado - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade Estado.
- WWFormaPagamento - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade FormaPagamento.
- WWGrupo - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade Grupo.
- WWLicenca - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade Licenca.
- WWListaPreco - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade ListaPreco.
- WWLogradouro - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade Logradouro.
- WWMenu - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade Menu.
- WWMenuSubmenu - origem: WWP; modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade MenuSubmenu.
- WWModulo - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade Modulo.
- WWMotivoPerda - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade MotivoPerda.
- WWOrigemMercadoria - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade OrigemMercadoria.
- WWPais - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade Pais.
- WWParametros - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade Parametros.
- WWPedido - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade Pedido.
- WWProduto - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade Produto.
- WWProdutoPreco - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade ProdutoPreco.
- WWRamoAtividade - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade RamoAtividade.
- WWRegiao - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade Regiao.
- WWSistema - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade Sistema.
- WWTipoLogradouro - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade TipoLogradouro.
- WWTipoProduto - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade TipoProduto.
- WWTituloLogradouro - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade TituloLogradouro.
- WWUsuario - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade Usuario.
- WWVendedor - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade Vendedor.
- WWVendedorContato - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade VendedorContato.
- WWVendedorEndereco - origem: hibrido (K2B + WWP); modulo: <sem-modulo>; familia: ui web; papel: Listagem/manutencao Work With da entidade VendedorEndereco.
- WcImplantacaoCliente - origem: custom; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para WcImplantacaoCliente.
- wcCompProdutoSelection - origem: custom; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para wcCompProdutoSelection.
- wcGridLevelPedidoProdutos - origem: custom; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para wcGridLevelPedidoProdutos.
- wcImplantacaoBanco - origem: custom; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para wcImplantacaoBanco.
- wcImplantacaoResumo - origem: custom; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para wcImplantacaoResumo.
- wcPedidoClientWizard - origem: custom; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para wcPedidoClientWizard.
- wcPedidoComposicaoWizard - origem: custom; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para wcPedidoComposicaoWizard.
- wcPedidoFormaPagWizard - origem: custom; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para wcPedidoFormaPagWizard.
- wcPedidoResumoWizard - origem: custom; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para wcPedidoResumoWizard.
- wcPedidoVendedorWizard - origem: custom; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para wcPedidoVendedorWizard.
- wcProdutoItens - origem: custom; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para wcProdutoItens.
- wpAceitePedido - origem: custom; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para wpAceitePedido.
- wpImplantacao - origem: custom; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para wpImplantacao.
- wpInsereUrl - origem: custom; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para wpInsereUrl.
- wpPedido - origem: custom; modulo: <sem-modulo>; familia: ui web; papel: Painel web mestre para wpPedido.

### WebPanelDesigner (1)
- WebPanelDesignerSettings - origem: custom; modulo: <sem-modulo>; familia: infraestrutura; papel: Objeto do projeto relacionado a Web Panel Designer Settings.
