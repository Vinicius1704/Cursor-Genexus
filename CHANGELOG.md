# Changelog

## 2026-04-08

### Audit pass and documentation refresh (workspace)

- corrige a validacao de caminho em `utilitarios/genexus_authoring_profiles.py` para usar ancestralidade real de `Path`, bloqueando escapes como `artefatos/relatorios-escape/...`
- corrige a classificacao de objetos `*WW` em `utilitarios/genexus_kb_readonly.py`, fazendo `PessoaWW` e `SolicitacaoServicoWW` entrarem como `workwithplus` no catalogo `wwp`
- adiciona testes de regressao para os dois defeitos acima
- reduz a curadoria do catalogo `wwp` para exemplares ancora explicitamente priorizados, em vez de curingas largos de framework
- atualiza a documentacao principal para refletir o estado comprovado do repositorio, distinguindo documentos versionados de artefatos locais ignorados pelo Git
- registra a nova curadoria `wwp` da `ExternalProject` com `10` exemplares e rotas `2/5/3`

### Verificacao

- `python -m unittest discover -s testes -v` -> `32/32` testes OK
- `python utilitarios\verificar_perfis_genexus.py --json` -> perfis `k2b` e `wwp` prontos
- `python utilitarios\inspect_genexus_kb.py "C:\KBs\ExternalProject"` -> executou em modo read-only
- `python utilitarios\catalogar_objetos_autoria.py --kb-dir C:\KBs\ExternalProject --stack wwp ...` -> catalogo curado com `10` exemplares e `PessoaWW`/`SolicitacaoServicoWW` classificados como `workwithplus`

### Harden KB and XPZ tooling after review (`8a183ad`)

- fortalece a leitura de `model.ini` para associar `MODEL` e `DataStores` com prioridade para correspondencia numerica entre secoes
- melhora a leitura de XPZ para respeitar o encoding declarado no XML, com fallbacks seguros para inspecao e edicao
- substitui copias soltas dos utilitarios XPZ da skill por wrappers finos apontando para a implementacao canonica da raiz
- padroniza o front matter do portal `portal-genexus` com taxonomia controlada em `frameworks` e caminhos reais em `relacionados`
- adiciona testes de regressao para parser de KB, encoding de XPZ, wrappers da skill e contrato estrutural do portal

### Verificacao

- `python -m unittest discover -s testes -v` -> `17/17` testes OK na data do commit
- `python habilidades-em-preparacao\genexus-xpz-dadoscarga\utilitarios\inspect_xpz.py --help` -> OK
- `python utilitarios\inspect_genexus_kb.py "C:\KBs\ExternalProject"` -> executou sem escrita
- arquivos sentinela do KB (`model.ini`, `nav_objs.xml`, `kb.data`) permaneceram inalterados
