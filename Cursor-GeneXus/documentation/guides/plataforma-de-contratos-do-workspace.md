# Plataforma de Contratos do Workspace

## Objetivo

Definir os contratos editoriais e tecnicos que mantem o repositorio generico, validavel e seguro para uso humano e por agentes.

## Regras universais

- nao versionar memoria derivada de KBs ou XPZs de terceiros
- exigir caminho explicito para entradas externas
- concentrar saidas temporarias em `artifacts/temporary`
- manter documentacao generica, por stack e por workflow
- validar skills, portal e referencias antes de publicar mudancas

## Separacao de camadas

- `documentation/guides`: regras permanentes do workspace
- `documentation/genexus-portal`: navegacao humana por stack e fluxo
- `documentation/analyses`: apenas consolidacoes internas e genericas
- `artifacts/temporary`: saidas descartaveis

## Regra de ouro

Se um aprendizado so faz sentido porque veio de uma KB ou XPZ externa especifica, ele nao deve ser salvo como memoria estrutural do repositorio.

