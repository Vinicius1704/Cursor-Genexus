# Documentacao do Workspace

Esta pasta reune a superficie humana do projeto. O foco atual e manter contratos, trilhas e guias genericos, sem ancorar o repositorio em KBs ou XPZs de terceiros.

## Como navegar

- [Portal GeneXus](./genexus-portal/README.md)
- [GeneXus Knowledge Layer](./genexus-knowledge/README.md)
- [Analises](./analyses/README.md)
- [Guias](./guides/README.md)
- [Referencias](./references/README.md)
- [Superpowers](./superpowers/README.md)

## Superficies atuais

- `genexus-portal/`: trilhas genericas por volume, stack, workflow e plataforma XPZ
- `genexus-knowledge/`: cards e preflight agentico para tarefas GeneXus/XPZ
- `guides/`: contratos normativos e playbooks operacionais do workspace, incluindo o guia completo do KB Intelligence local
- `references/`: manifestos, catalogos e bases estaveis de referencia
- `analyses/`: decisoes internas genericas do proprio workspace
- `superpowers/`: apoio interno de processo, sem historico de sessoes externas

## Fronteira com artifacts

A documentacao versionada descreve o workspace; ela nao substitui as saidas operacionais locais. Para isso, o projeto usa:

- `artifacts/exports/` para bundles de mutacao e validacao
- `artifacts/reports/` para relatorios e exportacoes geradas
- `artifacts/temporary/` para material efemero de analise

## Regras de interpretacao

- guias e portal concentram regras universais do workspace
- analises mantem apenas consolidacoes genericas e politicas internas
- referencias apontam para documentacao oficial e materiais estaveis
- qualquer mudanca nessa superficie deve ser validada com `python utilities/workspace_contracts.py`
- a trilha XPZ fica em [v10-xpz-platform-track](./genexus-portal/v10-xpz-platform-track/README.md)
- o contrato detalhado do indice local fica em [kb-intelligence-local-playbook](./guides/kb-intelligence-local-playbook.md)
- tarefas GeneXus/XPZ devem consultar `python utilities/genexus_knowledge.py preflight --task "..." --json` antes de acao operacional
- tarefas de empacotamento XPZ devem separar XML bem-formado de Source provavelmente importavel e respeitar os gates de SourceSanity, colisao de pacote e revisao por blocos
- tarefas de KB Intelligence devem tratar o SQLite como derivado, regeneravel e bloqueavel por drift de metadata

