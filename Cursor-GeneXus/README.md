# Cursor-GeneXus

Workspace para estudar, documentar e automatizar fluxos de GeneXus com foco em contratos, documentacao generica, validacao estrutural e ferramentas de apoio.

## Principios atuais

- nenhuma KB ou XPZ de terceiros pode virar memoria fixa do repositorio
- entradas externas devem ser tratadas como efemeras
- documentacao versionada deve permanecer generica e reutilizavel
- validadores e testes devem bloquear regressao conceitual

## Como navegar

- [Documentacao](documentation/README.md)
- [Utilitarios](utilities/)
- [Testes](tests/)
- [Skills em preparacao](skills-in-preparation/)

## Politica de persistencia

Analises de KB ou XPZ externo podem acontecer sob demanda, mas seus derivados devem permanecer fora da superficie versionada. O destino permitido para saidas temporarias do workspace e `artifacts/temporary/`.

