# Guias

Os guias consolidam as regras operacionais do workspace e as decisoes permanentes de autoria, validacao e higiene documental.

## Entradas principais

- [estado-operacional-atual-do-projeto.md](./estado-operacional-atual-do-projeto.md) -- mapa detalhado do que esta utilizavel hoje, comandos publicos, gates, limites, validacoes e handoff
- [repositorio-e-publicacao.md](./repositorio-e-publicacao.md) -- contrato do remoto atual, `main` como branch default, validacao local, commit, push e limpeza de branches
- [plataforma-de-contratos-do-workspace.md](./plataforma-de-contratos-do-workspace.md) -- contrato editorial, estrutural e de persistencia do repositorio
- [genexus-kb-readonly-playbook.md](./genexus-kb-readonly-playbook.md) -- fluxo padrao para inspecao segura de KBs GeneXus
- [kb-intelligence-local-playbook.md](./kb-intelligence-local-playbook.md) -- contrato completo do motor local `genexus_kb_intelligence.py`, incluindo build, query, validacao, frescor, limites e handoff
- [xpz-end-to-end-operational-playbook.md](./xpz-end-to-end-operational-playbook.md) -- fluxo operacional XPZ completo, de preflight a handoff para validacao externa real no GeneXus

## Uso esperado

- consulte estes guias antes de alterar documentacao, skills, templates ou fluxos de analise
- trate o conteudo aqui como normativo para o restante do workspace
- quando houver divergencia entre um card curto e um guia, o guia prevalece e o card deve ser atualizado
- depois de alterar qualquer regra, revalide o projeto com `python utilities/workspace_contracts.py`

