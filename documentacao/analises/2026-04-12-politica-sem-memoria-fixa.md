# Politica Sem Memoria Fixa

## Objetivo

Registrar a decisao estrutural de que o repositorio nao pode manter memoria fixa derivada de KBs ou XPZs de terceiros, mesmo quando houver anonimização ou pseudonimizacao.

## Decisoes

- remover dossies, atlas, inventarios e snapshots persistidos de entradas externas
- exigir caminho explicito para qualquer KB ou XPZ analisado em tempo de uso
- permitir apenas saidas efemeras em `artefatos/temporarios`
- bloquear regressao por validadores e testes

## Impacto esperado

- documentacao mais reutilizavel
- menor risco de vazamento conceitual
- ferramentas mais previsiveis e menos acopladas a um caso historico
