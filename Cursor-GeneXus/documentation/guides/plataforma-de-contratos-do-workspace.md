# Plataforma de Contratos do Workspace

## Objetivo

Definir os contratos editoriais e tecnicos que mantem o repositorio generico, validavel e seguro para uso humano e por agentes.

## Regras universais

- nao versionar memoria derivada de KBs ou XPZs de terceiros
- exigir caminho explicito para entradas externas
- concentrar saidas temporarias em `artifacts/temporary`
- manter documentacao generica, por stack e por workflow
- validar skills, portal e referencias antes de publicar mudancas
- validar tambem `README.md`, `templates/README.md` e o nucleo editorial com `python utilities/workspace_contracts.py`

## Separacao de camadas

- `documentation/guides`: regras permanentes do workspace
- `documentation/genexus-portal`: navegacao humana por stack e fluxo
- `documentation/analyses`: apenas consolidacoes internas e genericas
- `documentation/references`: manifestos, catalogos e bases oficiais estaveis
- `documentation/superpowers`: apoio interno de processo sem historico externo
- `templates`: templates XML versionados para autoria programatica
- `utilities`: utilitarios Python e wrappers CLI versionados
- `tests`: suite deterministica e fixtures sinteticos
- `artifacts/exports`: bundles locais de mutacao e validacao
- `artifacts/reports`: relatorios e corpus gerados localmente
- `artifacts/temporary`: saidas descartaveis

## Mecanismos de padronizacao

- `utilities/workspace_contracts.py`: valida front matter, links, referencias, linguagem editorial, projecoes humanas do manifesto oficial e auditoria estrutural XPZ
- `tests/test_dual_authoring_tools.py`: protege a estrutura generica do portal, skills e contratos
- `tests/test_compose_and_validate_xpz.py`: protege utilitarios e templates usados no fluxo XPZ

## Regra de versionamento para artifacts

As pastas `artifacts/exports`, `artifacts/reports` e `artifacts/temporary` existem como raizes operacionais do workspace, mas apenas `.gitkeep` deve permanecer rastreado por padrao. Bundles, relatorios e derivados reais sao saida local.

Em Windows, `artifacts/temporary` pode conter diretorios ignorados pelo Git com permissao ruim, lock temporario ou handle externo. Isso nao altera o contrato versionado. Se for necessario limpar, resolva somente alvos explicitamente dentro de `artifacts/temporary` e nunca use essa pasta como memoria permanente.

## Regra de ouro

Se um aprendizado so faz sentido porque veio de uma KB ou XPZ externa especifica, ele nao deve ser salvo como memoria estrutural do repositorio.

