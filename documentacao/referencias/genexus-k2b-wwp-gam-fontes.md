# Fontes de referência para estudo do KB

Este arquivo reúne as fontes externas usadas como base para interpretar a KB em modo somente leitura.

## GeneXus

- GeneXus KB Preferences: https://wiki.genexus.com/commwiki/wiki?54588,Category%3AKnowledge+Base+Preferences+%28GeneXus+17+Upgrade+7+or+prior%29
  - Útil para localizar e entender preferências da KB, propriedades do ambiente e ajustes de configuração.
  - No contexto do estudo, ajuda a separar configuração de KB de regra de negócio.
- GAM Applications Registration: https://wiki.genexus.com/commwiki/wiki?16288,GAM+-+Applications+Registration+option
  - Útil para entender o registro de aplicações no repositório GAM.
  - Observação importante: a documentação indica que o registro pode ser acionado em rebuild e que mudanças na conexão do data store GAM podem exigir revisão da configuração.

## K2BTools

- Creating an Entity Services instance: https://wiki.k2btools.com/k2btools/wiki?22151,Creating+an+Entity+Services+instance
  - Explica o fluxo de criação de uma instância de Entity Services a partir de uma Transaction.
  - A documentação também ressalta que objetos gerados pelo padrão devem ser mantidos pelo padrão, não por edição manual direta.
- Aries sample applications: https://wiki.k2btools.com/k2btools/wiki?22496,Aries+sample+applications
  - Fonte de referência para a camada visual e de navegação baseada em Aries.
  - Útil para comparar menu, master page e padrões de apresentação.

## WorkWithPlus

- Filter Prompt: https://docs.workwithplus.com/com.wiki.wiki?646%2C%2C=
  - Mostra o comportamento do prompt usado para selecionar registros.
  - A documentação recomenda usar objetos Prompt criados com WorkWithPlus em vez de desenvolver a tela de seleção do zero.

## Comunidade

- Preload de grid subnível: https://stackoverflow.com/questions/59850323/how-to-preload-with-data-a-sublevel-grid-in-genexus
  - Recurso comunitário para entender uma estratégia de preenchimento antecipado de subníveis.
  - Deve ser tratado como referência contextual, com confiança média, porque o comportamento pode variar por versão e padrão.

## Amarração com a KB local

- `model.ini` mostra `K2BToolsStatus=Active`, recursos `K2BEntityServices` e `K2BMenu`, além de sinalizadores ligados a `GAM`.
- `GXRESTSPC\ExternalProjectErp` mostra serviços com e sem `HasGAM`, o que ajuda a distinguir integração de segurança de endpoints puramente funcionais.
- `SDTMenu` e `SDTPermissao` indicam que menu e permissão foram modelados com nomes e campos ligados ao GAM.
