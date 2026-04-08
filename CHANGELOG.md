# Changelog

## 2026-04-08

### Harden KB and XPZ tooling after review (`8a183ad`)

- fortalece a leitura de `model.ini` para associar `MODEL` e `DataStores` com prioridade para correspondencia numerica entre secoes
- melhora a leitura de XPZ para respeitar o encoding declarado no XML, com fallbacks seguros para inspecao e edicao
- substitui copias soltas dos utilitarios XPZ da skill por wrappers finos apontando para a implementacao canonica da raiz
- padroniza o front matter do portal `portal-genexus` com taxonomia controlada em `frameworks` e caminhos reais em `relacionados`
- adiciona testes de regressao para parser de KB, encoding de XPZ, wrappers da skill e contrato estrutural do portal

### Verificacao

- `python -m unittest discover -s testes -v` -> `17/17` testes OK
- `python habilidades-em-preparacao\genexus-xpz-dadoscarga\utilitarios\inspect_xpz.py --help` -> OK
- `python utilitarios\inspect_genexus_kb.py "C:\KBs\ExternalProject"` -> executou sem escrita
- arquivos sentinela do KB (`model.ini`, `nav_objs.xml`, `kb.data`) permaneceram inalterados
