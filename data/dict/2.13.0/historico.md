# Changelog
Mudanças relevantes na API do DICT serão documentadas aqui.

## [2.13.0] - 2026-10-26

### Alterado

- Alterado valor default de MonitorAccount de Refund para false


## [2.13.0_rc2] - 2026-09-28

### Adicionado

- Adiciona type em algumas propriedades: AccountType, AnalysisDetails, ReportDetails, SummarizedInfractionReport, SummarizedFraudMarker, RefundDetails e PolicyCategory.
- Lista “FundsRecoveryId“ como Path Parameter nos Endpoints “Listar Notificações de Infração“ e “Listar Solicitações de Devolução“ em Recuperação de Valores.
- Adiciona parâmetros opcionais minParameterValue e maxParameterValue em violation.


### Alterado

- Corrige path parameter do Endoint “Consultar Política“ para Policy.
- Ajusta descrição do erro FundsRecoveryTrackingGraphParameterInvalid para deixar mais claro que retorna uma lista de violation.
- Ajusta descrição do erro FundsRecoveryTrackingGraphParameterInvalid no Endpoint “Criar Recuperação de Valores“.
- Alterado regex do TaxIdNumber de LEGAL_PERSON para permitir apenas números, letras maiúsculas e últimos 2 dígitos apenas numéricos (^[A-Z0-9]{12}[0-9]{2}$).
- Alterada descrição de “Notificação de Infração“ para deixar mais claro o fluxo atual, considerando o Mecanismo de Recuperação de Valores (MED).
- Alterada descrição de "Solicitação de Devolução" restringindo os casos em que pode ser criada.


## [2.13.0_rc1 ] - 2026-08-31

### Adicionado

- Inclusão do valor “COURT_ORDER“ no domínio ClaimOperationReason.
- Criação do erro AccountTypeInvalid, aplicável quando o tipo de conta utilizada na criação de um vínculo ou na reivindicação for SLRY.
- Detalhamento dos valores do enum ClaimOperationReason.
- Detalhamento dos valores do enum RefundReason.
- Campo TransactionDepth em InfractionReport para indicar a profundidade da transação no grafo de rastreamento.
- Campo TransactionDepth em TrackingGraphTransaction para indicar a profundidade da transação no grafo de rastreamento.
- Novos campos minParameterValue e maxParameterValue no erro FundsRecoveryTrackingGraphParameterInvalid para
indicar o intervalo de valores aceitos em caso de violação.


### Alterado

- Incluídos detalhes da razão COURT_ORDER na descrição do Endpoint “Cancelar Reivindicação”.
- Ajustada descrição dos domínios ClaimOperationReason.
- Incluídos detalhes do tipo de conta SLRY na descrição dos Endpoints “Criar Vínculo” e “Criar Reivindicação”.
- Regex para número de conta passou apenas a permitir letras maísculas e números (^[A-Z0-9]{1,20}$).
- Alterado regex do CNPJ para permitir apenas números, letras maiúsculas e últimos 2 dígitos apenas numéricos (^[A-Z0-9]{12}[0-9]{2}$).
- Alterado regex de Participant e PI-RequestingParticipant para permitir apenas números e letras maiúsculas (^[A-Z0-9]{8}$).
- Alterado regex de PI-PayerId e TaxIdNumber na parte do CNPJ para permitir apenas números, letras maiúsculas e últimos 2 dígitos apenas numéricos (^([0-9]{11}|[A-Z0-9]{12}[0-9]{2})$).
- Melhoria na descrição de regras de contagem das políticas para deixar mais claro erro HTTP 400 e 5XX.
- Omitidos intervalos de valores válidos nas descrições dos parâmetros de geração do Grafo de Rastreamento do MED.


## [2.12.1] - 2026-07-14

### Alterado

- Alterado valor limite do parâmetro MaxHops em TrackingGraphParameters.
- Incluídos detalhes da razão PARTICIPANT_EXCLUSION na descrição do Endpoint “Cancelar Reivindicação”.
- Ajustada descrição dos domínios ClaimOperationReason e RefundRejectionReason.
- Alterado um dos motivos possíveis para o erro FundsRecoveryTransactionNotEligible quando a transação raiz for uma transação de reembolso.


## [2.12.0] - 2026-06-29

### Adicionado

- Inclusão do valor “PARTICIPANT_EXCLUSION“ no domínio ClaimOperationReason.
- Inclusão do valor “PARTICIPANT_EXCLUSION“ no domínio RefundRejectionReason.
- Inclusão do valor “PARTICIPANT_EXCLUSION“ no domínio EntryOperationReason.


### Alterado

- Alterada expressão regular para formato de chaves CNPJ (passa a aceitar alfanuméricos).
- Alterada expressão regular para formato de números de conta (passa a aceitar alfanuméricos).
- Alterada expressão regular para formato de nome fantasia (restringe para não aceitar somente *).
- Alterada descrição dos campos ReporterParticipant e CounterpartyParticipant do objeto InfractionReport.


## [2.11.0] - 2026-05-11

### Adicionado

- Inclusão do parâmetro opcional Cursor no Endpoint “Listar Solicitações de Devolução”.
- Criação do erro DeprecatedResourceException, aplicável quando um Endpoint descontinuado (deprecated) é acessado.
- Criação do erro ResourceConflict, aplicável quando um recurso já está sendo processado naquele momento.


## [2.11.0_RC1] - 2026-05-04

### Adicionado

- Inclusão do parâmetro IncludeIndirectParticipants no request da operação listEventNotifications.
- Inclusão do campo Participant no response da operação listEventNotifications.
- Criação do erro RefundTransactionInvalid, aplicável quando a transação de devolução informada é igual à transação de pagamento original.
- Inclusão de descrição adicional na seção “Notificação de Eventos”.
- Inclusão do parâmetro opcional Status no Endpoint “Listar Marcações de Fraude”.
- Criação do erro TransactionTypeInvalid, aplicável quando é informada uma transação do tipo pacs.004 em contexto no qual se espera uma pacs.008.


### Alterado

- Atualização da descrição do erro RefundOperationInvalid.
- Marcação do Endpoint “Criar Notificação de Infração” como deprecated.
- Marcação do Endpoint “Atualizar Notificação de Infração” como deprecated.
- Alteração dos valores padrão dos parâmetros TrackingGraphParameters do Endpoint “Criar Recuperação de Valores”.


### Removido

- Exclusão do domínio REFUNDCANCELLED_ do campo RefundReason do Endpoint "Criar Solicitação de Devolução".


## [2.10.1] - 2026-02-25

### Adicionado

- Incluído valor 'OTHR' no domínio AccountType.


### Alterado

- Alteração da descrição do erro UserOrAccountWithFraudRelatedRestriction.
- Parâmetros page.pageNumber e page.itemsPerPage do Endpoint "Listar Marcações de Fraude" deprecados.
- Ajustes na descrição da seção "Recuperação de Valores".
- Ajustes na descrição da seção “Cancelar Notificação de Infração”.
- Ajustes na descrição do erro FundsRecoveryForTransactionAlreadyExists.
- Ajustes na descrição do erro InfractionReportOperationInvalid.
- Melhoria na descrição de erros no endpoint Endpoint "Criar Recuperação de Valores".
- Ajustes na descrição do campo RefundAccount/TaxIdNumber do objeto Refund.


## [2.10.0] - 2026-01-22

### Alterado

- Endpoint "Criar Notificação de Infração" reativado.
- Endpoint "Atualizar Notificação de Infração" reativado.
- Ajuste na descrição do campo EffectiveRefundedAmount no Endpoint "Fechar Solicitação de Devolução" para deixar claro seu escopo de obrigatoriedade.


### Removido

- Exclusão do domínio "FUNDS_RECOVERY_CANCELLED" para o campo RefundReason do Endpoint "Criar Solicitação de Devolução".


## [2.9.0] - 2025-12-26

### Alterado

- Endpoint "Criar Notificação de Infração" deprecado.
- Endpoint "Atualizar Notificação de Infração" deprecado.
- Inclusão do informativo do padrão ISO 8601 no parâmetro HopWindow do TrackingGraph.
- Removida a duplicação do item 'Atualizar Notificação de Infração' no menu Notificação de Infração.
- Endpoint "Criar Grafo de Rastreamento" deprecado.
- Endpoint "Solicitar Bloqueio em Recuperação de Valores" deprecado.
- Erro FundsRecoveryPrioritizationInvalid deprecado.
- Erro FundsRecoveryTransactionNotSettled criado.
- Texto "Vide contatos informados na Recuperação de Valores" adicionado ao campo ContactInformation da notificação de infração.
- Remoção do campo FlowType do endpoint "Criar Recuperação de Valores".
- Remoção do campo FlowType nos exemplos de FundsRecovery.
- Inclusão dos tipos de evento "FUNDS_RECOVERY_INFORMATION_UPDATED" e "FUNDS_RECOVERY_CANCELLED" no campo EventType do endpoint listEventNotifications
- Atualização da descrição do item “Cancelar Recuperação de Valores”
- Inclusão do domínio "FUNDS_RECOVERY_ANCELLED" no campo RefundReason do Endpoint "Criar Solicitação de Devolução"
- Alteração da descrição do erro FundsRecoveryTransactionNotIndexed
- Inclusão do erro UserOrAccountWithFraudRelatedRestriction


## [2.8.0] - 2025-11-23

### Adicionado

- Inclusão dos Endpoints da Recuperação de Valores (MED 2.0).
- Inclusão do Endpoint listEventNotifications para obter notificações de eventos de interesse do participante no DICT.
- Campo FundsRecoveryId incluído na notificação de infração e na solicitação de devolução.
- Campo ContactInformation incluído na FundsRecovery para informar telefone e email de contato do participante demandante.
- Campo opcional TrackingGraph incluído na resposta da criação de Recuperação de Valores, caso exista.
- Nova política de limitação EVENT_LIST para o endpoint listEventNotifications.
- Campo MonitorAccount incluído em Refund para indicar se a conta deve ser monitorada após a devolução.
- Campo InfractionAmount incluído em InfractionReport para indicar o valor a ser bloqueado na conta.
- Campo RefundAccount incluído em Refund para indicar os dados da conta de devolução.
- Campo EffectiveRefundedAmount incluído na Refund para indicar o valor efetivamente devolvido.


### Alterado

- Reorganização do agregador de seções da API, agrupando por Diretório, MED, Antifraude e Operação.
- Tipo do campo MinTransactionAmount do Endpoint createFundsRecovery alterado de 'integer' para 'number <currency>'.
- Generalizada a descrição do campo ContactInformation.
- Ajustes em vários exemplos de requests XML para refletir os novos campos.
- Endpoint de criação da Recuperação de Valores permite apenas o uso do fluxo 'AUTOMATED'.


## [2.7.0] - 2025-10-31

### Adicionado

- Novos parâmetros de consulta no endpoint listFraudMarkers: Participant, ModifiedAfter, ModifiedBefore e Limit.
- Incluída seção Path Parameters no endpoint updateInfractionReport.
- Novos motivos para alteração de chaves EVP: 'BRANCH_TRANSFER' e 'RECONCILIATION'.


### Alterado

- Definida política de limitação para o endpoint updateInfractionReport.
- Corrigida nomenclatura do request e response do endpoint updateInfractionReport.


## [2.6.1] - 2025-10-04

### Adicionado

- Novo tipo de erro EntryWithFraudRelatedRestriction, para casos em que a chave está vinculada a uma conta ou usuário com restrição.


## [2.6.0] - 2025-09-27

### Adicionado

- Incluído novo endpoint updateInfractionReport para atualização de notificação de infração.
- Incluído novo endpoint listFraudMarkers para consulta de marcações de fraudes realizadas pelo próprio participante a um usuário ou a uma chave específica.


### Alterado

- Endpoints getBucketState e listBucketStates passam a responder na URL comum dict.pi.rsfn.net.br e não mais na dict-ratelimit.pi.rsfn.net.br. A URL antiga passa a responder HTTP 410.
- Ajustes corretivos no texto descritivo do endpoint updateEntry para esclarecer o motivo 'RFB_VALIDATION'.
- Ajustes no texto descritivo do endpoint cancelClaim para adicionar os motivos 'RFB_VALIDATION' e 'RECONCILIATION'.
- Enumeração ClaimOperationReason passa a incluir o valor 'RFB_VALIDATION' para cancelamentos de Claim.
- Removido '&' do conjunto de caracteres permitidos para chaves do tipo EMAIL.


### Alterado

- Corrigida sintaxe do campo de domínio 'AWAITING_ANALYSIS'.


### Removido

- Campo Segment removido na TrackingGraphAccount.


### Alterado

- Detalhamento do texto descritivo do endpoint listEventNotifications.
- Ajuste no texto descritivo de FundsRecovery.


## [2.5.0] - 2025-05-08

### Alterado

- Atualização de Chaves EVP (aleatórias) volta a ser permitida com motivo 'RFB_VALIDATION'.


## [2.4.3] - 2025-04-08

### Alterado

- O campo name do Schema LegalPerson e NaturalPerson passa a aceitar 150 caracteres.
- EntryOperationReason 'RFB_VALIDATION' passa a ser aceita no cenário de alteração de chaves por validação da Receita Federal.


## [2.4.2] - 2025-03-10

### Alterado

- Endpoint getFraudMarker passa a incluir informação da Notificação de Infração associada.
- Endpoints listPersonFraudMarkers e listEntryFraudMarkers removidos.


## [2.4.1] - 2024-12-06

### Alterado

- Correção do texto da reivindicação de posse. Deixa de ser possível fazer reivindicação de posse de chave e-mail.
- Ajuste na descrição do campo AnalysisDetails para indicar obrigatoriedade quando FraudType=OTHER.


## [2.4.0] - 2024-11-29

### Adicionado

- Endpoints listPersonFraudMarkers e listEntryFraudMarkers, para consultar as marcações de fraude associadas a um CPF/CNPJ ou chave.
- Nova política de limitação: 'FRAUD_MARKERS_LIST'


### Alterado

- Campo ContactInformation passa a ser obrigatório.
- Campo RefundDetails passa a ser obrigatório na criação de solicitação de devolução quando RefundReason for OPERATIONAL_FLAW.
- Campo RefundAnalysisDetails torna-se obrigatório no fechamento de solicitação de devolução quando RefundAnalysisResult=REJECT e RefundRejectionReason=INVALID_REQUEST.
- Deixa de ser possível criar reivindicação de posse de chave do tipo EMAIL.
- Deixa de ser possível atualizar chaves do tipo EVP.


## [2.3.0] - 2024-11-29

### Adicionado

- Campo opcional ContactInformation, na notificação de infração, para informar telefone e email de contato do participante.


### Alterado

- Nova EntryOperationReason: 'RFB_VALIDATION', para cenário de exclusão de chaves por validação da Receita Federal.
- Nova RefundRejectionReason: 'INVALID_REQUEST', para rejeição de solicitação de devolução por falha operacional.
- Descrição dos erros TaxIdNumberBlocked e TransactionRefundable


## [2.2.0] - 2024-08-30

### Adicionado

- Enumeração RefundReason passa a incluir o valor 'PIX_AUTOMATICO' para os casos de Pix Automático


### Alterado

- Nome da seção 'Devolução' passa a ser 'Solicitação de Devolução'
- Adendo no texto descritivo de cancelamento de solicitação de devolução


## [2.1.0] - 2024-02-09

### Alterado

- Reposição temporal do balde de pessoa jurídica ampliada de 2/min para 20/min
- Reposição por envio de ordem de pessoa jurídica ampliada de 1/ordem para 2/ordem
- Permitido o cancelamento de Claim no status 'OPEN'


## [2.0.1] - 2023-11-26

### Alterado

- Enumeração ClaimOperationReason teve tipo 'PSP_INACTIVATED' subtituído por 'RECONCILIATION'
- Esclarecimento sobre o tipo de fraude 'UNKNOWN' na operação de fechamento de notificação de infração
- Melhoria na descrição de contadores na seção 'Estatísticas'
- Informação do tipo de truncamento para o contador 'TotalFraudTransactionAmount'


## [2.0.0] - 2023-09-21

### Adicionado

- Redimensionamento e novas categorias para os baldes da política ENTRIES_READ_PARTICIPANT_ANTISCAN
- Campo 'UnknownFrauds' aos schemas de PersonStatistics e KeyStatistics


### Alterado

- Operação cancelInfractionReport pode ser feita a qualquer momento pelo PSP que a abriu, inclusive após notificação de infração ter sido fechada.
- Operação cancelFraudMarker, quando marcador de fraude é resultado do fechamento de uma notificação de infração, pode ser feita apenas pelo PSP contraparte da notificação.
- Campo 'SituationType' na operação createInfractionReport, quando Reason=REFUND_CANCELLED, deve ser preenchido com OTHER


### Removido

- Campo 'TotalFrauds' dos schemas de PersonStatistics e KeyStatistics
- Campo 'Details' do objeto FraudMarker


## [2.0.0-RC2] - 2023-06-19

### Adicionado

- Campo 'RequestId' na requisição de criação de marcador de fraude
- Erros 'FraudMarkerInvalid' e 'Gone'
- Políticas de limitação ENTRIES_STATISTICS_READ, PERSONS_STATISTICS_READ, FRAUD_MARKERS_READ, FRAUD_MARKERS_WRITE
- Parâmetros 'isReporter' e 'IsCounterparty' na operação listInfractionReports
- Campos 'ReporterParticipant', 'CounterpartyParticipant' e 'FraudMarkerId' nas respostas de InfractionReport


### Alterado

- Tabela de erros passa a incluir HTTP status code correspondente
- Operação getOwnerStatistics (/statistics/owner/{TaxIdNumber}) renomeada para getPersonStatistics (/persons/{TaxIdNumber}/statistics)
- Operação getKeyStatistics (/statistics/entry/{key}) renomeada para getEntryStatistics (/entries/{Key}/statistics)
- Schema dos dados estatísticos retornados nas operações getEntry, getEntryStatistics e getPersonStatistics


### Removido

- Parâmetros 'isDebited' e 'isCredited' da operação listInfractionReports
- Campos 'DebitedParticipant', 'CreditedParticipant' e 'ReportedBy' nas respostas de InfractionReport


## [2.0.0-RC1] - 2023-04-28

### Adicionado

- Endpoints para "Marcação de Fraude Transacional"
- Campo obrigatório 'SituationType' no objeto InfractionReport
- Campo obrigatório 'FraudType' na requisição de fechamento de notificação de infração, operação closeInfractionReport
- Contadores de fraude segregados por tipo de fraude
- Parâmetro opcional 'IncludeStatistics' na operação getEntry


### Alterado

- Seção "Relato de Infração" passou a ser "Notificação de Infração"
- Campo 'InfractionType' renomeado para 'Reason' no objeto InfractionReport
- 'FRAUD' deixou de ser válido para motivo de notificação de infração. Foi criado fluxo de marcação de fraude transacional para isso.
- Tamanho das janelas temporais dos contadores foram aumentados


### Removido

- Contadores de fraude agregados por conta bancária
- Campos 'TransactionType', 'TransactionResult', 'InfractionData' do objeto InfractionReport
- Política de limitação STATISTICS_READ


## [1.9.1] - 2023-02-16

### Adicionado

- Esclarecimento sobre erro EntryBlocked para chaves bloqueadas
- Inclusão de erro ParticipantInvalid para casos como o do Tesouro Nacional
- Referência para a versão beta da API 2.0.0


### Alterado

- Expansão da tabela de guia para o fluxo de cancelamento de reivindicações


## [1.9.0] - 2022-11-29

### Removido

- Removida a razão de rejeição 'CANNOTREFUND' para solicitação de devolução. Deve-se utilizar apenas 'NOBALANCE', 'ACCOUNT_CLOSURE' ou 'OTHER'


## [1.8.0] - 2022-09-25

### Adicionado

- Novas políticas de limitação REFUND_LIST_WITH_ROLE e REFUND_LIST_WITHOUT_ROLE para listagem de pedidos de devolução
- Novas políticas de limitação POLICIESREAD e POLICIESLIST para o serviço de consulta de baldes
- Endpoints para consulta de baldes na seção “Política de Limitação"


### Alterado

- Política de limitação KEYSREAD renomeada para KEYSCHECK
- Taxa de reposição e tamanho do balde da política de limitação STATISTICS_READ alterados de 100 para 500
- Texto de descrição do campo PI-RequestingParticipant do grupo HEADER PARAMETERS da seção “Consultar Vínculo”. Passa a considerar Iniciadores de pagamento
- Endpoint “Consultar Vínculo(PSP iniciador)” deprecado
- Inclusão de 3 casas decimais na precisão dos campos de data nos XML’s de exemplo de respostas na API
- Melhoria nos textos descritivos das seções “Receber Relato de Infração” e “Fechar Relato de Infração”
- Políticas de usuário final passam a descontar 20 fichas para consultas inválidas
- Baldes de consultas para participantes das categorias A e B passam a ter reposição de fichas de 12.000/min e 8.000/min
- Baldes de usuários PF passam a ter 100 fichas para cada tipo de balde e usuários PJ 1.000 fichas para cada tipo de balde


### Removido

- Removidas políticas de limitação ENTRIES_READ_PARTICIPANT_INITIATOR e ENTRIES_READ_USER_INITIATOR;


## [1.7.2] - 2022-02-03

### Alterado

- Ajuste no texto das regras de contagem das políticas de baldes para considerar ordens de pagamento
- Inclusão do tamanho máximo da lista de chaves no CheckKeysRequest
- Restrição no formato de chave EMAIL para não permitir caractere '%'
- Eliminação do erro 404 do endpoint de consulta de estatísticas


## [1.7.1] - 2021-11-16

### Adicionado

- Novo tipo de contador em estatísticas para transações rejeitadas: REJECTED
- Política para controle de limites de acesso no endpoint de estatísticas: STATISTICS_READ


### Alterado

- Correções pontuais de nomenclatura


### Removido

- Eliminação do motivo ENTRY_INACTIVITY para operações de deleção de chaves


## [1.7.0] - 2021-10-29

### Adicionado

- Novo fluxo de reporte de infração
- Consulta de estatísticas por CPF/CNPJ


### Alterado

- Novo formato do PayerID


## [1.6.1] - 2021-10-13

### Adicionado

- Campo refundAmount no XML de exemplo de listagem de devoluções
- Campo InfractionReportId em devoluções
- Criada estrutura Person para unificar os tipos Owner e Claimer
- Ajuste do campo Name para 120 caracteres


### Alterado

- Aumento do nome em PF e PJ para 120 caracteres


## [1.6.0] - 2021-09-20

### Adicionado

- Categorias de baldes de A a F
- Tratamento diferenciado para controle de limites de PF e PJ


### Removido

- Política ENTRIES_READ


### Alterado

- Tamanho do balde na ENTRIES_UPDATE


## [1.5.0] - 2021-07-19

### Adicionado

- ID da PACS.004 na consulta de devolução
- Parâmetro de indicação para inclusão de indiretos nas consultas de devolução e relatos de infração
- Políticas de limites para iniciadores
- Balde para controle de atualização de chaves


### Alterado

- Novo formato do PayerID (aberto e não mais psedonimizado)


## [1.4.0] - 2021-06-26

### Adicionado

- Novo tipo de conta TRAN
- Definição de políticas de limitação para Devolução, listagens de infração e checkKeys


## [1.3.0] - 2021-06-11

### Adicionado

- Fluxo de devolução


## [1.2.0] - 2021-04-01

### Adicionado

- Alteração de nome de cliente na Entry
- Consulta de existência de chaves (CheckKeys)


## [1.1.0] - 2020-12-02

### Removido

- Tipo de infração AML_CTF
- Contadores de infração para os tipos REPORTED_AML_CFT e CONFIRMED_AML_CFT


### Adicionado

- UNAVAILABLE em FileStatus
- Novas políticas de limitação de requisições
- Seção sobre versionamento da API
- Parâmetro IncludeIndirectParticipants na operação de listClaims


### Alterado

- Simplificação das expressões regulares de nomes de NaturalPerson e LegalPerson


## [1.0.1] - 2020-10-20

### Adicionado

- campos CorrelationId e ResponseTime em todos Responses


### Alterado

- Regex para nomes de pessoas físicas passou a permitir apóstrofo (U+0027)
- Definição de SyncVerifierStart, para refletir como está implementado


## [1.0.0] - 2020-09-16

### Adicionado

- Seção com recomendações de desempenho
- URL de produção
- Possibilidade de cancelar reivindicação de posse pelo reivindicador com razão DEFAULT_OPERATION
- Tipo de erro InfractionReportTransactionNotSettled


### Alterado

- Atualizadas referências para manual de segurança


### Removido

- Tipo de erro RequestOnBehalfUnauthorized


## [1.0.0-RC6] - 2020-08-24

### Adicionado

- Endpoints de InfractionReport
- Campo OpeningDate em Entry.Account e Claim.ClaimerAccount
- Campo OpenClaimCreationDate em ExtendedEntry
- Campos CancelReason, CancelledBy, ConfirmReason em Claim
- Campos EntryCreationDate e KeyOwnershipDate em CompleteClaimResponse
- Campo RequestId em GetEntryByCidResponse


### Alterado

- Parâmetro ClaimStatus no Endpoint listClaims passou a ser multi-valor (array)
- A fórmula que calcula o erro de EntryLimitExceeded considerava Participant+Branch+AccountNumber,
passou a considerar Participant+Branch+AccountNumber+AccountType.


### Removido

- Endpoints de Disputas (substituído por InfractionReport)


## [1.0.0-RC5] - 2020-07-22

### Adicionado

- Contadores para avaliação de risco de fraude em GetEntryResponse
- Campo obrigatório OpeningDate em BrazilianAccount
- Campo HasMoreElements em ListClaimsResponse, ListCidSetEventsResponse
- Header obrigatório PI-RequestingParticipant para operações getEntry, getClaim e getCidSetFile
- Possibilidade de remover vínculo com razão FRAUD (correção da spec)
- Endpoints de disputas


### Alterado

- Campos CreationDate e KeyOwnershipDate de ExtendedEntry passaram do formato date para date-time
- Colocada restrição de caracteres para nomes de NaturalPerson e LegalPerson


### Removido

- Header PI-PayerAccountServicer para operação getEntry


## [1.0.0-RC4] - 2020-06-24

### Adicionado

- Campo Reason em ConfirmClaimRequest (correção da spec)
- Campo Participant em AcknowledgeClaimRequest, CancelClaimRequest, ConfirmClaimRequest, CompleteClaimRequest e DeleteEntryRequest
- Erro InternalServerError (spec omitia)
- Definições de idempotência para operações de acknowledgeClaim, confirmClaim e cancelClaim


### Alterado

- Campo SyncVerifier tornou-se ParticipantSyncVerifier em SyncVerification


### Removido

- Campo Reason de CompleteClaimRequest (correção da spec)
- Campo SyncVerifierLastModified de ExtendedSyncVerification


## [1.0.0-RC3] - 2020-05-29

### Adicionado

- Campo opcional correlationId a Problem
- Erro InvalidReason
- Possibilidade de confirmar reivindicação com razão USER_REQUESTED
- Parâmetro Id na operação getCidSetFile (correção da spec)


### Alterado

- Campo CompletionPeriodEnd deixou de ser preenchido para portabilidade


### Removido

- Campo SyncVerifierLastModified de CreateSyncVerificationRequest


## [1.0.0-RC2] - 2020-05-08

### Adicionado

- Endpoints para reconciliação
- Campo obrigatório RequestId em CreateEntryRequest e CompleteClaimResponse
- Erro RequestIdAlreadyUsed


### Alterado

- Tamanho válido do campo AccountNumber, de 4 a 10 para 1 a 20
- Tamanho válido do campo Branch, de 4 para 1 a 4
- Campo Branch tornou-se opcional
- Erro EntryLimitExceededForOwner substituído por EntryLimitExceeded


### Removido

- Campos CreatedEntryCid e DeleteEntryCid
- Dos componentes CreateEntryResponse, DeleteEntryResponse, UpdateEntryResponse, ConfirmClaimResponse e CompleteClaimResponse


## [1.RC1] - 2020-04-01

### Adicionado

- Endpoints para reivindicação de posse e portabilidade
- Novo tipo de chave EVP - Endereço Virtual de Pagamento
- Campo obrigatório Reason em CreateEntryRequest e DeleteEntryRequest
- Campo CreatedEntryCid em CreateEntryResponse
- Endpoint updateEntry


### Alterado

- Tamanho máximo de chave alterado de 72 para 77 caracteres
- Código de sucesso da remoção de vínculo mudou para 200, inclui agora DeleteEntryResponse no corpo
- Atualizada referência para versão 2.0 do Manual de Segurança PIX


## [1.RC0] - 2020-02-18
Primeiro release candidate da versão 1 da API.
