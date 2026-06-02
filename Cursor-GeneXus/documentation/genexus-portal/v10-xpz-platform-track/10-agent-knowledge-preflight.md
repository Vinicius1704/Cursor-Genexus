---
id: v10-xpz-agent-knowledge-preflight
titulo: Preflight Agentico Da Knowledge Layer
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
fontes_principais:
  - README.md
  - ../../genexus-knowledge/README.md
confianca_maxima: confirmado
relacionados:
  - ../../references/genexus-knowledge-manifest.json
  - ../../genexus-knowledge/cards/concepts/xpz-agent-preflight.md
  - ../../genexus-knowledge/cards/concepts/xpz-conservative-builder.md
  - ../../genexus-knowledge/cards/concepts/xpz-kb-intelligence-index.md
  - ../../genexus-knowledge/cards/concepts/xpz-msbuild-headless.md
  - ../../genexus-knowledge/cards/concepts/xpz-explicit-import-build-permission.md
  - ../../genexus-knowledge/cards/concepts/xpz-source-sanity-gate.md
  - ../../genexus-knowledge/cards/concepts/xpz-package-round-collision.md
  - ../../guides/kb-intelligence-local-playbook.md
tags:
  - portal
  - generic
  - xpz
  - preflight
  - knowledge
---

# Preflight Agentico Da Knowledge Layer

Toda tarefa GeneXus ou XPZ deve comecar por uma consulta de preflight quando houver duvida operacional, autoria de XPZ, KB Intelligence, MSBuild/headless, daemon ou documentacao derivada.

## Comando

```bash
python utilities/genexus_knowledge.py preflight --task "descreva a tarefa" --json
```

## Como interpretar

- `intent_profile` indica o tipo de tarefa detectado.
- `recommended_skills` lista as skills locais que devem guiar a execucao.
- `required_cards` lista os cards que o agente deve ler antes de agir.
- `guardrails` registra limites que nao podem ser ignorados.
- `risks` separa riscos remanescentes de validacao externa.
- cards de SourceSanity, permissao explicita de import/build, colisao de pacote, `Procedure` de relatorio, metadata wrapper, setup audit, revisao por blocos ou drift de metadados funcionam como gates antes de empacotar, consultar indice amplo, auditar setup, importar, buildar ou ampliar escopo de edicao.
- se `required_cards` incluir `xpz-explicit-import-build-permission`, pergunte import automatico e build pos-import separadamente; uma permissao nunca autoriza a outra.
- quando `required_cards` incluir KB Intelligence, leia tambem [kb-intelligence-local-playbook](../../guides/kb-intelligence-local-playbook.md) antes de executar `build`, `query` ou `validate-queries`.
- se o preflight apontar drift de metadata, a unica consulta aceita antes da correcao e diagnostico minimo como `index-metadata`.

## Fluxo de pergunta obrigatoria

Quando `required_cards` incluir `xpz-explicit-import-build-permission`, o agente deve separar a conversa em duas permissoes:

- antes de import real, emitir ou apresentar `permission_cards` com `id=confirm-automatic-import`, `default_response=deny` e pergunta direta sobre import automatico;
- depois de import real concluido, usar `next_permission_card` com `id=confirm-post-import-build` para perguntar se o usuario deseja buildar;
- tratar falta de resposta, resposta ambigua ou permissao anterior como negacao para a etapa real;
- nunca transformar `--approval-token I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION` em permissao humana de import ou build.

## Sequencia para KB Intelligence

1. Rodar preflight com a tarefa real.
2. Ler `xpz-parallel-folder-gate`, `xpz-metadata-drift-gate` e `xpz-kb-intelligence-index` quando retornados.
3. Confirmar gate de pasta paralela e origem da entrada.
4. Executar `genexus_kb_intelligence.py build` quando o indice precisar ser gerado ou reconstruido.
5. Consultar `index-metadata` e comparar timestamps explicitos.
6. Executar consultas de triagem somente depois de liberar o frescor.
7. Registrar limites: ausencia no indice nao prova inexistencia, e `functional-trace-basic` nao substitui leitura semantica do XML.

## Limite

O preflight organiza o trabalho do agente. Ele nao prova que um XPZ importa, que uma KB especifica compila ou que um fluxo headless funciona em producao.
