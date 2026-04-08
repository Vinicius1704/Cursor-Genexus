# Resumo local do workspace Cursor-GeneXus

## Snapshot

- Workspace local: `c:\Users\Win11\Desktop\Cursor-GeneXus`
- XPZ analisado: `c:\Users\Win11\Desktop\ExternalProjectErp.xpz`
- Objetos: `2149`
- KMW: `4.0` build `187794`
- Artefatos principais:
  - `documentacao/analises/2026-04-06-externalproject-erp-xpz-dossie.md`
  - `documentacao/analises/2026-04-06-externalproject-erp-xpz-inventario.json`
- Pastas de saida no workspace:
  - `artefatos/exportacoes/`
  - `artefatos/relatorios/`
  - `artefatos/temporarios/`

## Leitura curta

- A base eh predominantemente `K2BTools`.
- `GAM` aparece integrado a permissao, menu e seguranca.
- `WorkWithPlus` existe, mas como camada complementar em `WW*`, `ReportWW*`, `ExportWW*` e `WWPBaseObjects`.
- O dominio de negocio gira fortemente em torno de:
  - `Pedido`
  - `Cliente`
  - `Produto`
  - `Usuario`
  - `Menu`

## Objetos mais sensiveis

- `GenericLoadRoutine`
- `K2BListAllMenusInitializations`
- `K2BListAllStaticMenus`
- `K2BFSG.FastStartGAMMenu`
- `prCargaSistema`
- `prAPIClienteEmpresaCRUD`
- `APIAtulizaClienteEmpresas`

## Regras praticas para futuros agentes

- Antes de responder algo sobre o projeto, consulte o dossie.
- Para localizar um objeto exato, use o inventario JSON.
- Para editar `GenericLoadRoutine`, reuse tambem a skill:
  - `habilidades-em-preparacao/genexus-xpz-dadoscarga/SKILL.md`
- Grave artefatos gerados fora da raiz:
  - `artefatos/exportacoes/` para `.xpz` e dumps `.txt`
  - `artefatos/relatorios/` para relatorios `.json`
  - `artefatos/temporarios/` para arquivos temporarios
- Nao trate `WW*` como a camada principal do projeto; aqui eles convivem com `K2BTools`.
- Nao trate `GAM` como algo isolado; menu/permissao e seguranca estao acoplados.

## Comandos uteis

```powershell
python utilitarios/analyze_externalproject_erp_xpz.py "c:\Users\Win11\Desktop\ExternalProjectErp.xpz"
python utilitarios/inspect_xpz.py "c:\Users\Win11\Desktop\ExternalProjectErp.xpz"
```

Quando o comando gerar saidas locais no workspace, use `artefatos/exportacoes/`, `artefatos/relatorios/` ou `artefatos/temporarios/`.
