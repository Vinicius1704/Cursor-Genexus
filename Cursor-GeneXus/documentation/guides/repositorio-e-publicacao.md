# Repositorio E Publicacao

## Objetivo

Este guia define como o projeto deve ser mantido no GitHub, qual branch representa a verdade operacional, onde executar validacoes e quais limites impedem que dados externos virem memoria fixa do repositorio.

Use este documento quando precisar:

- confirmar qual remoto e qual branch usar;
- publicar alteracoes;
- revisar se uma mudanca documental esta pronta;
- limpar branches antigas;
- explicar a estrutura com raiz Git externa e raiz interna operacional.

## Identidade Atual

| Campo | Valor |
|---|---|
| Repositorio GitHub | `Vinicius1704/Cursor-Genexus` |
| URL | `https://github.com/Vinicius1704/Cursor-Genexus` |
| Branch default | `main` |
| Branch operacional | `main` |
| Raiz Git externa | contem `README.md`, `LICENSE` e `Cursor-GeneXus/` |
| Raiz interna operacional | `Cursor-GeneXus/` |

`main` deve sempre ser a branch default. O projeto nao depende de branch paralela permanente para funcionar. Branches temporarias podem existir durante trabalho isolado, mas nao devem substituir `main` como destino final quando o usuario pedir para deixar tudo em um unico fluxo.

## Topologia Do Workspace

```text
repo-root/
  README.md               # entrada rapida do repositorio GitHub
  LICENSE
  Cursor-GeneXus/
    README.md             # entrada operacional completa
    AGENTS.md             # guia para agentes AI
    utilities/            # CLIs Python
    tests/                # testes unitarios e contratuais
    documentation/        # portal, guias, referencias, cards e analises
    skills-in-preparation/# skills locais
    templates/            # XML e PowerShell sanitizados
    artifacts/            # saidas locais ignoradas, exceto .gitkeep
```

Comandos tecnicos rodam a partir de `Cursor-GeneXus/`. Comandos Git podem rodar da raiz externa ou da raiz interna, desde que o status seja conferido antes de commitar.

## Contrato De Publicacao

Antes de publicar qualquer alteracao em `origin/main`, execute:

```powershell
cd Cursor-GeneXus
python utilities/workspace_contracts.py
python utilities/genexus_knowledge.py validate --json
python -m unittest discover -s tests
git diff --check
git status -sb
```

Interprete os resultados assim:

- `workspace_contracts.py` precisa terminar com `Errors: 0`.
- `genexus_knowledge.py validate --json` precisa manter `error_count: 0`.
- A suite de testes precisa passar sem falhas.
- `git diff --check` nao deve reportar espacos finais nem problemas de patch.
- `git status -sb` deve mostrar apenas mudancas intencionais antes do commit e deve ficar limpo depois do push.

Quando a mudanca afetar somente texto, ainda assim rode os contratos. A documentacao alimenta skills, portal, cards, manifestos e handoffs; por isso mudancas editoriais tambem podem quebrar a plataforma.

## Fluxo Recomendado

1. Conferir o estado:

```powershell
git status -sb
git branch --show-current
git remote -v
```

2. Trabalhar na raiz interna quando mexer em projeto:

```powershell
cd Cursor-GeneXus
```

3. Rodar validacoes locais.

4. Voltar para a raiz Git quando quiser revisar e commitar tudo:

```powershell
cd ..
git status -sb
git diff --stat
git add README.md Cursor-GeneXus
git commit -m "Atualiza documentacao do projeto"
git push origin main
```

O `git add README.md Cursor-GeneXus` cobre a entrada externa e a superficie interna sem capturar diretorios fora do projeto. Use `git add -A` somente depois de revisar que nao ha artefatos efemeros.

## Branches

Politica atual:

- `main` e a branch default e deve continuar assim.
- `origin/main` e o destino de publicacao normal.
- Branches antigas nao devem permanecer como alternativas oficiais.
- Branches temporarias podem ser apagadas depois que o conteudo estiver em `main`.
- Nao force-push em `main` sem pedido explicito.

Comandos uteis de auditoria:

```powershell
git branch -a
git ls-remote --symref origin HEAD
git ls-remote --heads origin
```

Se for necessario apagar uma branch remota antiga depois de confirmar que `main` contem tudo:

```powershell
git push origin --delete nome-da-branch
```

Se for necessario apagar uma branch local antiga:

```powershell
git branch -d nome-da-branch
```

Use `-D` apenas quando houver certeza de que a branch ja foi absorvida ou descartada pelo usuario.

## O Que Nunca Publicar

Nunca versionar:

- XPZ bruto de terceiros;
- XML materializado de KB real;
- SQLite de KB Intelligence;
- JSON empirico de inventario real;
- logs reais de MSBuild/GeneXus fora de `artifacts/temporary`;
- credenciais, tokens, GUIDs externos, caminhos privados ou nomes de acervo real;
- reports permanentes derivados de KB externa.

Saidas locais permitidas durante trabalho devem ficar em:

- `artifacts/temporary/` para scratchpads, logs e indices descartaveis;
- `artifacts/reports/` para reports gerados localmente;
- `artifacts/exports/` para bundles locais de mutacao e validacao.

Nessas pastas, apenas `.gitkeep` deve permanecer rastreado por padrao.

## Relacao Com Outros Guias

- [README interno](../../README.md) resume a superficie operacional completa.
- [AGENTS.md](../../AGENTS.md) define comportamento esperado para agentes AI.
- [Documentacao do workspace](../README.md) organiza portal, guias, referencias e analises.
- [Estado operacional atual](./estado-operacional-atual-do-projeto.md) registra status, comandos, gates e limites.
- [Plataforma de contratos](./plataforma-de-contratos-do-workspace.md) define os contratos editoriais e estruturais.
- [XPZ End-to-End Operational Playbook](./xpz-end-to-end-operational-playbook.md) governa fluxos XPZ amplos.
- [KB Intelligence Local Playbook](./kb-intelligence-local-playbook.md) governa o indice SQLite derivado.

## Checklist De Fechamento

Antes de dizer que a documentacao foi atualizada:

- [ ] a raiz externa explica o repositorio e aponta para a raiz interna;
- [ ] a raiz interna explica o estado operacional e os comandos;
- [ ] os indices de guias apontam para paginas novas;
- [ ] `main` aparece como branch default e operacional;
- [ ] as validacoes foram executadas e registradas no handoff;
- [ ] nenhum artefato real ou bruto foi adicionado;
- [ ] `origin/main` recebeu o commit final.
