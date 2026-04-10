# Programa Dual de Autoria GeneXus

## Resumo executivo

Este dossie consolida a virada do projeto de um pacote majoritariamente read-only para uma academia dual de autoria GeneXus. A nova base separa explicitamente tres perfis operacionais:

- `generic`: fundamentos neutros de GeneXus
- `k2b`: autoria ancorada em `ExternalProject` e na instalacao `C:\Program Files (x86)\Genexus U14 K2B Tools`
- `wwp`: autoria ancorada em `ExternalProject` e na instalacao `C:\Program Files (x86)\GeneXus\GeneXus18`

A restricao estrutural do projeto continua valendo: `K2BTools` e `WorkWithPlus` nao devem ser usados ao mesmo tempo na mesma instalacao, no mesmo laboratorio nem na mesma receita.

## Evidencia executavel consolidada

- Perfis locais confirmados pelo comando `python utilitarios\verificar_perfis_genexus.py --json`
- Catalogo `k2b` regenerado em:
  - `documentacao/analises/2026-04-08-external-project-autoria-k2b.md`
  - `artefatos/relatorios/external-project-autoria-k2b.json` (saida local ignorada pelo Git)
- Catalogo `wwp` regenerado em:
  - `documentacao/analises/2026-04-08-externalproject-autoria-wwp.md`
  - `artefatos/relatorios/externalproject-autoria-wwp.json` (saida local ignorada pelo Git)
- Matrizes de confianca regeneradas em:
  - `documentacao/analises/2026-04-08-matriz-confianca-generic.md`
  - `documentacao/analises/2026-04-08-matriz-confianca-k2b.md`
  - `documentacao/analises/2026-04-08-matriz-confianca-wwp.md`
- Corpus RAG-ready regenerado em `artefatos/relatorios/corpus-genexus-dual.jsonl` (saida local ignorada pelo Git)

## Perfil K2B confirmado

No `ExternalProject`, os sinais centrais continuam consistentes:

- `AriesCustom`
- `K2BToolsStatus=Active`
- datastore `GAM` presente
- instalacao `Genexus U14 K2B Tools`

Para autoria, os exemplares mais uteis seguem sendo:

- `K2BListAllStaticMenus`
- `K2BListAllMenusInitializations`
- `K2BFSG.FastStartGAMMenu`
- `WWPedido`, `ExportWWPedido`, `ReportWWPedido`
- `prAPIClienteEmpresaCRUD`
- `APIAtulizaClienteEmpresas`

O catalogo `k2b` também registra que `GenericLoadRoutine` nao aparece em `nav_objs.xml`, entao seu estudo precisa continuar ancorado no dossie e no fluxo XPZ.

## Perfil WWP confirmado

Na `ExternalProject`, os sinais confirmados hoje sao fortes o bastante para sustentar uma trilha propria:

- tema `WorkWithPlusDS`
- instalacao `GeneXus18`
- grande superficie `WWPBaseObjects.*`
- pacote amplo `WorkWithPlus.DynamicForms.*`
- objetos `GAMWW*`
- telas `PessoaWW` e `SolicitacaoServicoWW`

Os casos de estudo mais promissores para autoria `wwp` sao:

- `PessoaWW`
- `SolicitacaoServicoWW`
- `WWPBaseObjects.LoadMenu_GAMMenu`
- `WWPBaseObjects.WorkWithPlusMasterPage`
- `WorkWithPlus.DynamicForms.WWP_FormWW`
- `WorkWithPlus.DynamicForms.WWP_DF_Wizard_WC`

A auditoria do workspace passou a confirmar uma curadoria `wwp` bem mais enxuta: o catalogo atual da `ExternalProject` foi reduzido para `10` exemplares ancora, com rotas `2/5/3` para `dynamic-forms`, `menu-gam` e `workwith-custom`.

## Impacto no portal e nas skills

O portal agora tem tres blocos dedicados a autoria:

- `documentacao/portal-genexus/v07-fundamentos-de-autoria/`
- `documentacao/portal-genexus/v08-trilha-k2btools/`
- `documentacao/portal-genexus/v09-trilha-workwithplus/`

As skills novas e atualizadas passaram a declarar `stack_profile` explicitamente no front matter YAML, o que permite consumo mais seguro por agentes e reduz vazamento de regra entre trilhas.

## Laboratorios e segregacao

Os laboratorios foram planejados como dois ambientes incompatíveis entre si:

- `artefatos/temporarios/laboratorios/gx18u14-k2btools/`
- `artefatos/temporarios/laboratorios/gx18-wwp/`

O perfil `generic` segue existindo como area neutra de treinamento conceitual, mas sem substituir a validacao no stack real.

## Limites atuais

- A base documental `wwp` ainda depende bastante da leitura da `ExternalProject` e dos artefatos gerados agora; ela e mais nova que a trilha `k2b`.
- As matrizes de confianca ainda deixam lacunas abertas em temas genericos como `GXtest`, `Procedure/API` e `Data Provider/SDT`, porque a validacao executavel completa desses fluxos ainda depende de laboratorios reais por stack.
- O corpus RAG-ready ja existe, mas sua qualidade final ainda melhora conforme novas paginas de caso e laboratorio forem adicionadas.
- Os JSONs e JSONL em `artefatos/relatorios/` nao devem ser tratados como conteudo garantido do repositorio; por padrao eles sao saidas locais regeneraveis.

## Proxima leitura recomendada

1. `documentacao/portal-genexus/v07-fundamentos-de-autoria/README.md`
2. `documentacao/portal-genexus/v08-trilha-k2btools/README.md`
3. `documentacao/portal-genexus/v09-trilha-workwithplus/README.md`
4. `documentacao/analises/2026-04-08-external-project-autoria-k2b.md`
5. `documentacao/analises/2026-04-08-externalproject-autoria-wwp.md`
