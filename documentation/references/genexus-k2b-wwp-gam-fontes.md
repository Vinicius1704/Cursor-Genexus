# Fontes de referencia para estudo do KB

Este arquivo reune a camada humana de leitura das fontes externas usadas como base para interpretar a KB em modo somente leitura.
Ele cobre integralmente o nucleo canonico do manifest oficial e pode acrescentar observacoes ou referencias suplementares de forma explicitamente separada.
O manifest canonico do corpus oficial e legivel por maquina e fica em `documentation/references/corpus-docs-oficiais-manifest.json`.
O JSON regeneravel sai de `python utilities/ingestar_docs_oficiais.py --json`, incluindo `chunks`, `indexes` e `knowledge_packs`, e a consulta local para agentes ou troubleshooting fica disponivel em `python utilities/buscar_docs_oficiais.py --query "<termo>" --json`.
No estado atual, essa camada tambem pode ser filtrada por `framework_role` e `compatibility`, o que ajuda a alimentar catalogo, planner e validadores sem depender de internet em runtime.

## GeneXus

- GeneXus objects: https://wiki.genexus.com/commwiki/wiki?1866,Table+of+contents:GeneXus+objects=
  - Eixo central para localizar `Transaction`, `Procedure`, `API`, `Data Provider`, `Domain`, `Structured Data Type`, `Web Panel` e `Web Master Panel` como familias nativas de GeneXus.
  - Bom ponto de partida para o catalogo forte porque separa familia GeneXus base de sinal de framework, sem substituir as ancoras semanticas especificas como `Procedure Source`.
- Procedure Source: https://wiki.genexus.com/commwiki/wiki?6664,Procedure+Source=
  - Ajuda a ler `Procedure Source` e os marcadores mais comuns de fonte de procedure.
  - Serve como referencia central para extratores de `procedure` no catalogo.
- Transaction object: https://wiki.genexus.com/commwiki/wiki?48636,Category:Transaction+object+(GeneXus+16+or+prior)=
  - Descreve a base estrutural de `Transaction`, incluindo estrutura, regras e UI de manipulacao.
  - Mesmo sendo pagina de versao anterior, continua util como referencia oficial de conceito para a familia.
- Type property (in Web Panels and Transactions): https://wiki.genexus.com/commwiki/wiki?10444,Type+property+(in+Web+Panels+and+Transactions)=
  - Esclarece a diferenca entre `Web Panel`, `Web Master Panel` e `Web Component`, importante para nao confundir tipo declarado com papel visual.
- API object - ListCustomers service definition and declaration: https://docs.genexus.com/en/wiki?50051,API+object+-+ListCustomers+service+definition+and+declaration
  - Mostra a declaracao de `API object`, o mapeamento entre servico exposto e implementacao interna e a relacao com `Data Provider`.
- Business Component property: https://wiki.genexus.com/commwiki/wiki?9548,Business+Component+property=
  - Apoia a leitura de `Business Component` em `Transaction` e a interpretacao de transacoes usadas como componente de negocio.
  - Complementa a leitura de transacoes usadas como BC sem confundir propriedade com metodo.
- GeneXus KB Preferences: https://wiki.genexus.com/commwiki/wiki?54588,Category%3AKnowledge+Base+Preferences+%28GeneXus+17+Upgrade+7+or+prior%29
  - Util para localizar e entender preferences da KB, propriedades do ambiente e ajustes de configuracao.
  - No contexto do estudo, ajuda a separar configuracao de KB de regra de negocio.
- GAM Applications Registration: https://wiki.genexus.com/commwiki/wiki?16288,GAM+-+Applications+Registration+option
  - Util para entender o registro de aplicacoes no repositorio GAM.
  - Observacao importante: a documentacao indica que o registro pode ser acionado em rebuild e que mudancas na conexao do data store GAM podem exigir revisao da configuracao.
- GAM Applications: https://wiki.genexus.com/commwiki/wiki?57690,GAM+-+Applications+(GeneXus+18+Upgrade+6+or+prior)=
  - Esclarece o papel das aplicacoes GAM, o agrupamento de permissoes e a relacao com objetos web e main objects.
- Managing GAM Repositories and GAM Applications in GX development time: https://wiki.genexus.com/commwiki/wiki?18685,Managing+GAM+Repositories+and+GAM+Applications+in+GX+development+time=
  - Apoia a leitura da relacao entre repositorio, aplicacao e configuracao de desenvolvimento no GAM.
  - E importante para separar identidade da aplicacao, registro e contexto de build.

## K2BTools

- K2BTools patterns: https://wiki.k2btools.com/k2btools/wiki?21467,K2BTools+patterns=
  - Fonte marco para separar `K2BEntityServices`, `K2BPrompt` e `K2BMenu` como patterns distintos.
  - Base natural para o reconhecimento de papel de framework no catalogo forte.
- Creating an Entity Services instance: https://wiki.k2btools.com/k2btools/wiki?22151,Creating+an+Entity+Services+instance
  - Explica o fluxo de criacao de uma instancia de Entity Services a partir de uma Transaction.
  - A documentacao tambem ressalta que objetos gerados pelo padrao devem ser mantidos pelo padrao, nao por edicao manual direta.
- How to show the menu in your application: https://wiki.k2btools.com/k2btools/wiki?20750,How+to+show+the+menu+in+your+application=
  - Ajuda a interpretar a orquestracao de menu K2B e a entrada via `K2BGetUserMenu`.
  - E uma das referencias centrais para o papel `menu_initializer`; a ponte `menu_gam_bridge` fica ancorada na documentacao de integracao GAM.
- Creating application menus using the GAM integration module: https://wiki.k2btools.com/k2btools/wiki?21267,Creating+application+menus+using+the+GAM+integration+module=
  - Sustenta a leitura da ponte entre K2B e GAM na camada de menu e ancora o papel `menu_gam_bridge`.
- Aries sample applications: https://wiki.k2btools.com/k2btools/wiki?22496,Aries+sample+applications
  - Fonte de referencia para a camada visual e de navegacao baseada em Aries.
  - Util para comparar menu, master page e padroes de apresentacao.

## WorkWithPlus

- WorkWithPlus for Web: https://docs.workwithplus.com/web
  - Porta de entrada da documentacao oficial do stack WWP para web.
  - Serve como referencia principal para `workwith_surface`, `master_page` e `dynamic_forms`; o papel `prompt_or_filter` fica ancorado em `Filter Prompt`.
- How To add Menu Items: https://docs.workwithplus.com/wiki?2182,How+To+add+Menu+Items,
  - Pagina oficial que inclui o topico de adicionar itens de menu dentro da infraestrutura WWP.
  - E util para separar menu de negocio da moldura de seguranca e customizacao.
- Filter Prompt: https://docs.workwithplus.com/com.wiki.wiki?646%2C%2C=
  - Mostra o comportamento do prompt usado para selecionar registros.
  - A documentacao recomenda usar objetos Prompt criados com WorkWithPlus em vez de desenvolver a tela de selecao do zero.
  - Esta e a ancora principal do papel `prompt_or_filter` no catalogo forte.
- GAM + WorkWithPlus: https://docs.workwithplus.com/wiki?60%2CToc%3AGAM+%2B+WorkWithPlus%2C=
  - Reforca a convivencia entre seguranca GAM e objetos WWP sem misturar os papeis.
- GAM Backend Packaged: https://docs.workwithplus.com/wiki?4586%2CGAM+Backend+Packaged%2CArticle=
  - Explica o backend empacotado, o limite de customizacao e o efeito na compilacao.
  - Ajuda a reconhecer quando a infra WWP nao deve ser tratada como superficie de autoria manual.
- Runtime Design Settings: https://docs.workwithplus.com/wiki?4321%2CRuntime+Design+Settings%2CArticle=
  - Ajuda a reconhecer a linha de documentacao WWP for Web que trata ajustes de runtime e design system.
  - E apoio bom para separar infraestrutura WWP de tela de negocio.

## Comunidade

- Preload de grid subnivel: https://stackoverflow.com/questions/59850323/how-to-preload-with-data-a-sublevel-grid-in-genexus
  - Recurso comunitario para entender uma estrategia de preenchimento antecipado de subniveis.
  - Deve ser tratado como referencia contextual, com confianca media, porque o comportamento pode variar por versao e padrao.

## Amarracao com a KB local

- `model.ini` mostra `K2BToolsStatus=Active`, recursos `K2BEntityServices` e `K2BMenu`, alem de sinalizadores ligados a `GAM`.
- `GXRESTSPC\projeto externo` mostra servicos com e sem `HasGAM`, o que ajuda a distinguir integracao de seguranca de endpoints puramente funcionais.
- `SDTMenu` e `SDTPermissao` indicam que menu e permissao foram modelados com nomes e campos ligados ao GAM.

