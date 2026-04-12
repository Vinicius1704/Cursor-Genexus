# Playbook Read-Only de KB GeneXus

## Regra principal

- sempre trabalhar com caminho explicito para a KB
- tratar a KB fonte como somente leitura
- registrar apenas heuristicas genericas na documentacao versionada
- manter derivados operacionais fora da superficie versionada

## Fluxo pratico

1. Confirme o caminho real da KB no momento da execucao.
2. Leia os arquivos base antes de formular conclusoes.
3. Separe fato, inferencia e proximo passo.
4. Persistir apenas saidas efemeras em `artefatos/temporarios`.
5. Descartar qualquer derivado que nao precise virar regra universal do workspace.
