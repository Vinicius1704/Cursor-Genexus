# Fontes de referencia para estudo do KB

Este arquivo reune as fontes externas usadas como base para interpretar a KB em modo somente leitura.

## GeneXus

- GeneXus KB Preferences: https://wiki.genexus.com/commwiki/wiki?54588,Category%3AKnowledge+Base+Preferences+%28GeneXus+17+Upgrade+7+or+prior%29
  - Util para localizar e entender preferencias da KB, propriedades do ambiente e ajustes de configuracao.
  - No contexto do estudo, ajuda a separar configuracao de KB de regra de negocio.
- GAM Applications Registration: https://wiki.genexus.com/commwiki/wiki?16288,GAM+-+Applications+Registration+option
  - Util para entender o registro de aplicacoes no repositorio GAM.
  - Observacao importante: a documentacao indica que o registro pode ser acionado em rebuild e que mudancas na conexao do data store GAM podem exigir revisao da configuracao.

## K2BTools

- Creating an Entity Services instance: https://wiki.k2btools.com/k2btools/wiki?22151,Creating+an+Entity+Services+instance
  - Explica o fluxo de criacao de uma instancia de Entity Services a partir de uma Transaction.
  - A documentacao tambem ressalta que objetos gerados pelo padrao devem ser mantidos pelo padrao, nao por edicao manual direta.
- Aries sample applications: https://wiki.k2btools.com/k2btools/wiki?22496,Aries+sample+applications
  - Fonte de referencia para a camada visual e de navegacao baseada em Aries.
  - Util para comparar menu, master page e padroes de apresentacao.

## WorkWithPlus

- Filter Prompt: https://docs.workwithplus.com/com.wiki.wiki?646%2C%2C=
  - Mostra o comportamento do prompt usado para selecionar registros.
  - A documentacao recomenda usar objetos Prompt criados com WorkWithPlus em vez de desenvolver a tela de selecao do zero.

## Comunidade

- Preload de grid subnivel: https://stackoverflow.com/questions/59850323/how-to-preload-with-data-a-sublevel-grid-in-genexus
  - Recurso comunitario para entender uma estrategia de preenchimento antecipado de subniveis.
  - Deve ser tratado como referencia contextual, com confianca media, porque o comportamento pode variar por versao e padrao.

## Amarracao com a KB local

- `model.ini` mostra `K2BToolsStatus=Active`, recursos `K2BEntityServices` e `K2BMenu`, alem de sinalizadores ligados a `GAM`.
- `GXRESTSPC\ExternalProject` mostra servicos com e sem `HasGAM`, o que ajuda a distinguir integracao de seguranca de endpoints puramente funcionais.
- `SDTMenu` e `SDTPermissao` indicam que menu e permissao foram modelados com nomes e campos ligados ao GAM.
