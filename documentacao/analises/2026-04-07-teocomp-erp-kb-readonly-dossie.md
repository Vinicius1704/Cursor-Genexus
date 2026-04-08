# Dossiê técnico do KB ExternalProjectErp em modo somente leitura

- Data de referência: 2026-04-07
- Fonte local: `C:\KBs\ExternalProject`
- Regra de uso: este material deve ser lido, nunca alterado

## Leitura executiva

O material observado aponta para uma KB GeneXus com `K2BTools` ativo, integração com `GAM` presente na configuração e uso de tema `Aries` com `MasterPage1_VerticalMenu`. O espelho de metadados REST mostra uma convivência entre objetos customizados, serviços gerados e estruturas auxiliares de segurança, menu e autorização.

A leitura mais segura é que a KB usa `K2BTools` como camada principal de produtividade, `GAM` como eixo de identidade/permissão e algumas extensões customizadas para APIs, cargas e integrações específicas.

## Fatos observáveis

- `DataStore0002=GAM 0` em `model.ini`.
- `PWFEnableGamRolesSynchronization=Yes` em `model.ini`.
- `K2BToolsStatus=Active` em seções do `model.ini`.
- `Resources:K2BEntityServices==10.3` em `model.ini`.
- `Resources:K2BMenu=K2BMenuBasicObjects=16.0` em `model.ini`.
- `selectedThemeName=K2BTools.DesignSystems.Aries.Aries` em `model.ini`.
- `selectedMasterPageName=K2BTools.DesignSystems.Aries.MasterPage1_VerticalMenu` em `model.ini`.
- `K2BTools_Language_Portuguese_Version=16.0.0.30056` em `model.ini`.
- `ApiFiles` lista `gam_lib_delete.xpz` e `gam_frontend.xpz`.
- Em `GXRESTSPC\ExternalProjectErp`, aparecem artefatos como `APIAtulizaClienteEmpresas`, `GenericLoadRoutine`, `prAPIClienteEmpresaCRUD`, `K2BActivity`, `K2BActivityList` e `K2BIsAuthorizedActivityList`.
- Alguns metadados REST têm `HasGAM:true`, por exemplo em serviços de `General.Services`.
- `SDTMenu` contém campos como `MenuGAMName` e `PermissaoGAMName`.
- `SDTPermissao` contém `PermissaoGAMGUID`, `PermissaoGAMName`, `PermissoesDerivadas` e campos de apoio de recurso/descrição.

## Inferências com confiança

- `K2BTools` parece ser a estrutura dominante da KB. Confiança: alta.
- `GAM` parece ser usado como camada de autorização e sincronização de papéis. Confiança: média-alta.
- A experiência padrão de navegação tende a ser um layout `Aries` com menu vertical. Confiança: média.
- Há coexistência de artefatos customizados com artefatos gerados por padrões. Confiança: alta.

## O que este dossiê não confirma

- Não confirma regras de negócio específicas.
- Não confirma que todos os objetos listados estejam ativos em produção.
- Não confirma que as seções do `model.ini` representem exatamente o mesmo ambiente de execução.

## Uso recomendado

- Use este dossiê como mapa inicial para estudar a KB sem editar a fonte.
- Quando precisar validar uma hipótese, volte ao `model.ini`, ao espelho `GXRESTSPC` e às referências externas antes de concluir.
