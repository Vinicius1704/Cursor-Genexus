# Playbook de leitura da KB GeneXus em modo somente leitura

## Regra principal

- `ExternalProject` e `ExternalProject` sao aliases operacionais obrigatorios; os utilitarios que recebem `<kb_dir>` ou `--kb-dir` aceitam esses aliases automaticamente e tambem podem usar `CURSOR_GENEXUS_AURORA_ERP_KB_DIR` e `CURSOR_GENEXUS_BOREAL_KB_DIR`.
- Trate `C:\KBs\ExternalProject` como fonte somente leitura.
- Registre descobertas em `documentacao/` ou `artefatos/`.
- Nao altere objetos, metadados ou artefatos do KB fonte.
- Nunca publique caminho real de KB, nome real de cliente ou metadado confidencial em stdout, JSON, Markdown ou fixtures.

## Fluxo pratico

1. Confirme qual snapshot esta sendo estudado e anote a data.
2. Leia primeiro `model.ini` para entender configuracao, data stores, tema, master page e recursos carregados.
3. Rode `python utilitarios/inspect_genexus_kb.py "<kb_dir>"` para capturar uma leitura estruturada sem abrir GeneXus.
4. Use `python utilitarios/search_nav_objects.py "<kb_dir>" --query "<texto>"` para buscar objetos em `nav_objs.xml`.
5. Leia `GXRESTSPC\ExternalProject` para enxergar a superficie exportada dos objetos.
6. Separe fatos diretos de inferencias.
7. Reforce inferencias com referencias externas antes de escrever conclusoes.
8. Documente tudo em portugues, com linguagem curta e operacional.
9. Antes de versionar a saida, confirme que o material exposto usa apenas `ExternalProject` e `ExternalProject`.

## O que observar primeiro

- `model.ini`
  - `K2BToolsStatus`
  - `PWFEnableGamRolesSynchronization`
  - `Resources:K2BEntityServices`
  - `Resources:K2BMenu`
  - `selectedThemeName`
  - `selectedMasterPageName`
  - `ApiFiles`
- `nav_objs.xml`
  - nomes de objetos `K2B*`, `WW*`, `ExportWW*`, `ReportWW*` e `GAM*`
  - caminhos de navegacao para identificar framework e ownership
- `GXRESTSPC`
  - `HasGAM`
  - nomes de servicos e procedures
  - presenca de `SDTMenu`, `SDTPermissao`, `K2BActivity` e objetos similares
- nomes de objeto
  - `K2B*` sugere camada de padrao e automacao
  - `GAM*` sugere identidade, permissoes ou sincronizacao
  - `WW*` sugere convivencia com WorkWithPlus
  - `API*` e `pr*` costumam indicar pontos customizados

## Como registrar inferencias

- Escreva a hipotese em uma frase curta.
- Diga o que a sustenta.
- Atribua confianca:
  - Alta: o texto ou metadado confirma quase diretamente.
  - Media: o sinal e forte, mas ainda ha margem para interpretacao.
  - Baixa: util para exploracao, mas nao para conclusao.

Exemplo:

- `A KB parece usar Aries como padrao visual.` Confianca: media.
- Base: `selectedThemeName=K2BTools.DesignSystems.Aries.Aries` e `selectedMasterPageName=...VerticalMenu`.

## O que evitar

- Nao concluir regra de negocio so pelo nome do objeto.
- Nao assumir que um objeto gerado deve ser editado manualmente.
- Nao tratar artefato REST como prova de uso em producao.
- Nao misturar observacao local com recomendacao externa sem sinalizar a origem.

## Checkpoint final

- O que foi confirmado diretamente?
- O que foi inferido?
- Qual a confianca de cada inferencia?
- Que fonte externa reforca a leitura?
- Existe alguma lacuna que ainda precisa de leitura adicional?
