# Cursor-GeneXus

Workspace read-only para estudo, documentacao e analise de KBs e XPZs GeneXus, com portal tecnico em PT-BR, utilitarios de inspecao, skills operacionais e base de referencia sobre GeneXus, GAM, K2BTools e WorkWithPlus. Usa `ExternalProject` e `ExternalProject` como pseudonimos operacionais dos clientes analisados, com foco em estudo seguro, segregacao de stack, reutilizacao, privacidade e contratos estruturais para humanos e agentes.

## Visao geral

Este repositorio organiza uma plataforma de aprendizado e operacao para GeneXus centrada em quatro camadas:

- documentacao enciclopedica em PT-BR
- utilitarios Python para leitura e triagem read-only
- skills operacionais para orientar analise futura
- contratos, validadores e catalogos para manter o workspace coerente

O diretorio `C:\KBs\ExternalProject` e tratado como fonte somente leitura. Toda escrita acontece apenas dentro deste workspace.

`ExternalProject` e `ExternalProject` sao a fronteira publica de privacidade do workspace. Documentacao, codigo versionado, fixtures, stdout e JSON gerado pelos utilitarios devem expor apenas esses aliases. Quando um caminho local real for necessario para execucao, ele deve entrar apenas por variavel de ambiente como `CURSOR_GENEXUS_AURORA_ERP_KB_DIR` ou `CURSOR_GENEXUS_BOREAL_KB_DIR`, nunca como identidade publicada.

## Estrutura principal

- [documentacao/portal-genexus/README.md](documentacao/portal-genexus/README.md)
  - porta de entrada do portal enciclopedico
- [documentacao/analises/](documentacao/analises)
  - dossies, relatorios e inventarios consolidados
- [documentacao/analises/2026-04-08-auditoria-completa-do-repositorio.md](documentacao/analises/2026-04-08-auditoria-completa-do-repositorio.md)
  - auditoria tecnica mais recente do codigo, testes e documentacao
- [documentacao/guias/](documentacao/guias)
  - playbooks e metodo de trabalho
- [documentacao/guias/plataforma-de-contratos-do-workspace.md](documentacao/guias/plataforma-de-contratos-do-workspace.md)
  - contrato editorial e tecnico para portal, skills e catalogos
- [documentacao/referencias/](documentacao/referencias)
  - mapa de fontes oficiais e comunitarias
- [habilidades-em-preparacao/](habilidades-em-preparacao)
  - skills para GeneXus, KB read-only, menu/permissoes e XPZ
- [utilitarios/](utilitarios)
  - CLIs e bibliotecas locais para inspecao e automacao
- [testes/](testes)
  - testes automatizados dos utilitarios read-only

## Comece aqui

1. Leia o portal central:
   - [documentacao/portal-genexus/README.md](documentacao/portal-genexus/README.md)
2. Para contexto rapido do caso real:
   - [documentacao/analises/2026-04-07-external-project-kb-readonly-dossie.md](documentacao/analises/2026-04-07-external-project-kb-readonly-dossie.md)
   - [documentacao/analises/2026-04-06-external-project-xpz-dossie.md](documentacao/analises/2026-04-06-external-project-xpz-dossie.md)
3. Para fluxo de leitura seguro:
   - [documentacao/guias/genexus-kb-readonly-playbook.md](documentacao/guias/genexus-kb-readonly-playbook.md)
4. Para o contrato atual do workspace:
   - [documentacao/guias/plataforma-de-contratos-do-workspace.md](documentacao/guias/plataforma-de-contratos-do-workspace.md)
   - [documentacao/analises/2026-04-08-catalogo-workspace-contratual.md](documentacao/analises/2026-04-08-catalogo-workspace-contratual.md)

## Utilitarios principais

Todos os scripts atuais usam apenas a biblioteca padrao do Python.

```powershell
python utilitarios/inspect_genexus_kb.py "C:\KBs\ExternalProject"
python utilitarios/search_nav_objects.py "C:\KBs\ExternalProject" --query "WWPedido" --kind wwp --json
python utilitarios/inspect_xpz.py "c:\caminho\arquivo.xpz"
python utilitarios/analyze_aurora_erp_xpz.py "c:\caminho\ExternalProject.xpz"
python utilitarios/verificar_perfis_genexus.py --json
python utilitarios/validar_contratos_workspace.py --json
python utilitarios/exportar_catalogo_workspace.py --stack all --json
```

## Verificacao

```powershell
python utilitarios/validar_contratos_workspace.py --json
python -m unittest discover -s testes -v
```

## Ultimas melhorias

O pacote mais recente endureceu a base apos a rodada de code review e da auditoria completa do workspace:

- parser de `model.ini` mais confiavel para associar `MODEL` e `DataStores`
- leitura de XPZ com suporte a encoding declarado no XML
- wrappers da skill `genexus-xpz-dadoscarga` alinhados com os scripts canonicos da raiz
- contrato editorial do portal padronizado e coberto por testes de regressao
- validacao de caminho do modulo de autoria endurecida contra escapes por prefixo textual
- catalogo `wwp` corrigido para classificar objetos `*WW` como `workwithplus`
- curadoria `wwp` reduzida para exemplares ancora e rotas curtas de estudo
- todas as `SKILL.md` agora seguem front matter contratual com metadata estruturada
- o portal inteiro passou a declarar `stack_profile` de forma coerente com o volume
- validacao e exportacao do workspace agora usam `utilitarios/validar_contratos_workspace.py` e `utilitarios/exportar_catalogo_workspace.py`
- a anonimizacao passou a valer para toda a superficie publica do projeto, incluindo stdout, JSON e dossies derivados

Resumo desta rodada:
- [CHANGELOG.md](CHANGELOG.md)
- [documentacao/analises/2026-04-08-auditoria-completa-do-repositorio.md](documentacao/analises/2026-04-08-auditoria-completa-do-repositorio.md)
- [documentacao/analises/2026-04-08-catalogo-workspace-contratual.md](documentacao/analises/2026-04-08-catalogo-workspace-contratual.md)

## Regras importantes

- nao escreva em `C:\KBs\ExternalProject`
- use o workspace atual como unica area de saida
- preserve `ExternalProject` e `ExternalProject` como unicos identificadores publicos dos clientes
- separe fatos, inferencias e limites
- privilegie fontes oficiais para GeneXus, GAM, K2BTools e WorkWithPlus

## GitHub e artefatos

O repositorio versiona documentacao, skills, utilitarios, testes e artefatos de referencia selecionados.
Saidas geradas localmente, temporarios e exports mutaveis ficam ignorados por padrao no Git.
Em especial, a maior parte de `artefatos/relatorios/` e `artefatos/exportacoes/` deve ser tratada como evidencia local regeneravel, nao como conteudo garantido de um checkout limpo.
