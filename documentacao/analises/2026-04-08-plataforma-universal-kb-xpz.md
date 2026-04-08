# Plataforma Universal de KB/XPZ

## Resumo

Esta rodada introduz a primeira fundacao da plataforma universal de KB/XPZ do workspace.
O objetivo dela e parar de tratar `KB`, `XPZ`, catalogacao, planejamento de mudanca e validacao como scripts isolados e passar a operar sobre uma mesma IR GeneXus.

Capacidades novas desta base:

- snapshot unificado para `KB`, `XPZ` e diretorios mistos
- catalogo universal de objetos com reconhecimento de familia semantica e suporte de mutacao
- planner deterministico de mudanca a partir de `ChangeIntent`
- aplicacao `XPZ-first` com artefato de rollback
- diff estrutural entre snapshots com tags semanticas limitadas
- validacao pos-mudanca com pos-condicoes controladas ligadas a operacoes suportadas
- corpus local inicial de documentacao oficial indexada

## CLIs novos

```powershell
python utilitarios/snapshot_genexus_input.py "<entrada>" --json
python utilitarios/catalogar_objetos_genexus.py "<entrada>" --json
python utilitarios/planejar_mudanca_genexus.py "<xpz>" --intent-file intent.json --json
python utilitarios/aplicar_mudanca_xpz.py "<xpz>" --plan-file plan.json --out saida.xpz --rollback-out rollback.xpz --json
python utilitarios/validar_mudanca_genexus.py "<antes>" "<depois>" --plan-file plan.json --json
python utilitarios/comparar_snapshots_genexus.py "<antes>" "<depois>" --json
python utilitarios/ingestar_docs_oficiais.py --json
```

## O que esta coberto agora

- leitura universal de entrada
- reconhecimento de familia semantica para `Procedure`, `Data Provider`, `Web Panel`, `Transaction`, `SDT`, `Domain`, `API` e `Menu/Pattern`
- parse semantico forte em objetos `XPZ`; em `KB`, a cobertura atual permanece estrutural mesmo quando a familia do objeto e reconhecida
- mutacao generica inicial de `Source`, `part source` e propriedade top-level em `XPZ`
- validacao de mudanca, diff de objetos alterados e pos-condicoes controladas

## Politica operacional

- `KB` permanece como superficie de leitura e suporte
- `KB` pode ajudar a inspecionar contexto, stack, navegacao, alvo e evidencias para um fluxo de mudanca
- o planner pode ler uma `KB` para resolver contexto e alvo, mas devolve plano nao suportado para escrita ate que exista um `XPZ` como superficie de trabalho
- `KB` nao e superficie de escrita nem de mutacao direta nesta plataforma
- `XPZ` e a superficie canonica para leitura profunda, criacao, mutacao, rollback, diff e validacao editavel
- quando a entrada inicial for uma `KB`, o fluxo esperado e usar a leitura para orientar a criacao ou exportacao do `XPZ` que sera trabalhado

## Limites atuais

- `KB` continua como superficie principal de leitura e suporte, nao de escrita generica
- mutacao direta em `KB` nao faz parte da estrategia atual da plataforma
- a cobertura semantica ainda e progressiva por familia de objeto e mais forte em `XPZ` do que em `KB`
- o corpus de docs oficiais ja e indexado localmente, mas ainda nao faz ingestao automatica remota

## Testes

Os testes novos desta camada cobrem:

- snapshot de `KB`
- cobertura estrutural honesta de `KB`, sem inflar suporte semantico
- snapshot de `XPZ`
- catalogo universal de objetos
- planner de mudanca
- aplicacao `XPZ-first` com rollback
- validacao pos-mudanca com pos-condicoes controladas
- diff entre snapshots
- ingestao do corpus local de documentacao oficial
