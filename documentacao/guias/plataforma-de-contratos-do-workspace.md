# Plataforma de Contratos do Workspace

## Objetivo

Definir os contratos editoriais e tecnicos que mantem o repositório generico, validavel e seguro para uso humano e por agentes.

## Regras universais

- nao versionar memoria derivada de KBs ou XPZs de terceiros
- exigir caminho explicito para entradas externas
- concentrar saidas temporarias em `artefatos/temporarios`
- manter documentacao generica, por stack e por workflow
- validar skills, portal e referencias antes de publicar mudancas

## Separacao de camadas

- `documentacao/guias`: regras permanentes do workspace
- `documentacao/portal-genexus`: navegacao humana por stack e fluxo
- `documentacao/analises`: apenas consolidacoes internas e genericas
- `artefatos/temporarios`: saidas descartaveis

## Regra de ouro

Se um aprendizado so faz sentido porque veio de uma KB ou XPZ externa especifica, ele nao deve ser salvo como memoria estrutural do repositorio.
