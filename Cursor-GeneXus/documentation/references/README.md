# Referencias

Esta pasta concentra o corpus oficial e as projecoes humanas das fontes tecnicas usadas pelo workspace.

## Fonte de verdade

- [corpus-docs-oficiais-manifest.json](./corpus-docs-oficiais-manifest.json)
- [genexus-k2b-wwp-gam-fontes.md](./genexus-k2b-wwp-gam-fontes.md)
- [genexus-error-database.json](./genexus-error-database.json)
- [genexus-knowledge-manifest.json](./genexus-knowledge-manifest.json)

## Papel de cada arquivo

- `corpus-docs-oficiais-manifest.json`: manifesto canonico consumido pelos validadores e exportadores
- `genexus-k2b-wwp-gam-fontes.md`: projecao humana principal do corpus oficial
- `genexus-error-database.json`: base curada de erros GeneXus para skills e fluxos de validacao
- `genexus-knowledge-manifest.json`: manifesto curado da Knowledge Layer XPZ, separado do corpus oficial
- o manifesto XPZ aponta o commit remoto curatorial atual `5b6c094ac2eb8b8ac5ea01c6d12e03c985ebe85b`, com 88 Markdown cobertos
- `documentation/genexus-portal/v06-references-and-appendices/01-catalogo-fontes.md`: projecao humana complementar dentro do portal

## Regra

Estas referencias podem ser versionadas porque nao carregam inventarios de KB ou XPZ real de terceiros. O manifesto oficial representa fontes oficiais e estaveis; o manifesto `genexus-knowledge` representa curadoria generica e rastreavel do snapshot remoto XPZ.

