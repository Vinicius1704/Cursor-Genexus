# Playbook Somente Leitura de KB GeneXus

## Regra principal

- sempre trabalhar com caminho explicito para a KB
- tratar a KB fonte como somente leitura
- registrar apenas heuristicas genericas na documentacao versionada
- manter derivados operacionais fora da superficie versionada
- validar qualquer consolidacao persistida com os contratos do workspace

## Fluxo pratico

1. Confirme o caminho real da KB no momento da execucao.
2. Rode `python utilities/inspect_genexus_kb.py <caminho_kb>` para levantar metadados, Data Stores, seguranca e sinais de framework.
3. Quando precisar localizar candidatos de manutencao, rode `python utilities/search_nav_objects.py <caminho_kb> --query "<termo>" --json`.
4. Gere snapshot amplo com `python utilities/genexus_platform.py snapshot <caminho_kb> --json` quando o contexto exigir catalogo semantico.
5. Separe fato, inferencia e proximo passo antes de escrever qualquer documentacao permanente.
6. Persistir apenas saidas efemeras em `artifacts/temporary`.
7. Descartar qualquer derivado que nao precise virar regra universal do workspace.

