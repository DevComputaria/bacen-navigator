O Diretório de Identificadores de Contas Transacionais - DICT - é o serviço do arranjo Pix que permite
buscar detalhes de contas transacionais com chaves de endereçamento mais convenientes para quem faz
um pagamento. Entre os tipos de chave atualmente disponíveis estão CPF, CNPJ, telefone, e-mail e EVP.
As informações retornadas pelo DICT permitem ao pagador confirmar a identidade do recebedor, proporcionando
uma experiência mais fácil e segura. Permitem também ao PSP do pagador criar a mensagem de instrução de
pagamento a ser enviada para o sistema de liquidação com os detalhes de conta do recebedor.

Para informações adicionais, consulte a [página do Pix](https://www.bcb.gov.br/estabilidadefinanceira/pagamentosinstantaneos).

# Segurança
## Autenticação
O DICT utiliza autenticação mútua TLS.

As definições de autenticação para essa API estão especificadas no
[manual de segurança do Pix](https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/Manual_de_Seguranca_PIX.pdf).

## Assinatura digital
Requisições que incluam ou alterem informações no DICT devem ser assinadas com
[XML Digital Signature](https://www.w3.org/2000/09/xmldsig) pelo participante que envia a requisição.
Requisições de consulta não precisam ser assinadas. Respostas retornadas pelo DICT serão assinadas digitalmente.
As assinaturas **devem** ser validadas pelos clientes da API.

A assinatura será colocada no elemento `Signature` das requisições e respostas.
O `Signature` será [envelopado](https://www.w3.org/TR/xmldsig-core1/#def-SignatureEnveloped) pelo XML que está
sendo assinado (assinatura é um elemento filho).

Para mais detalhes sobre a forma de construir a assinatura, consulte o
[manual de segurança do Pix](https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/Manual_de_Seguranca_PIX.pdf).

## Limitação de requisições

Para preservar a estabilidade do serviço, as operações da API do DICT estão sujeitas a políticas de
limitação de requisições. Especificamente para a operação de consulta de vínculo, há também
limitação de requisições com a finalidade de prevenir ataques de varredura de dados. O algoritmo
usado para implementar as políticas de limitação é o [token bucket](https://en.wikipedia.org/wiki/Token_bucket).

Uma política de limitação tem associado a ela um escopo, que pode ser o usuário final ou o participante.
Cada política possui uma taxa de reposição de "fichas", um tamanho de "balde" e uma regra de contagem.
A tabela abaixo define as políticas aplicáveis a cada operação da API.

|  Política                            | Escopo   | Operações                                                                                            | Taxa de reposição | Tamanho do balde |
|--------------------------------------|----------|------------------------------------------------------------------------------------------------------|-------------------|------------------|
| ENTRIES_READ_USER_ANTISCAN           | USER     | getEntry                                                                                             | (*)               |  (*)             |
| ENTRIES_READ_USER_ANTISCAN_V2        | USER     | getEntry                                                                                             | (*)               |  (*)             |
| ENTRIES_READ_PARTICIPANT_ANTISCAN    | PSP      | getEntry                                                                                             | (**)              |  (**)            |
| ENTRIES_STATISTICS_READ              | PSP      | getEntryStatistics                                                                                   | (**)              |  (**)            |
| ENTRIES_WRITE                        | PSP      | createEntry, deleteEntry                                                                             | 1200/min          |  36000           |
| ENTRIES_UPDATE                       | PSP      | updateEntry                                                                                          | 600/min           |  600             |
| CLAIMS_READ                          | PSP      | getClaim                                                                                             | 600/min           |  18000           |
| CLAIMS_WRITE                         | PSP      | createClaim, acknowledgeClaim, cancelClaim, confirmClaim, completeClaim                              | 1200/min          |  36000           |
| CLAIMS_LIST_WITH_ROLE                | PSP      | listClaims                                                                                           | 40/min            |  200             |
| CLAIMS_LIST_WITHOUT_ROLE             | PSP      | listClaims                                                                                           | 10/min            |  50              |
| SYNC_VERIFICATIONS_WRITE             | PSP      | createSyncVerification                                                                               | 10/min            |  50              |
| CIDS_FILES_WRITE                     | PSP      | createCidSetFile                                                                                     | 40/dia            |  200             |
| CIDS_FILES_READ                      | PSP      | getCidSetFile                                                                                        | 10/min            |  50              |
| CIDS_EVENTS_LIST                     | PSP      | listCidSetEvents                                                                                     | 20/min            |  100             |
| CIDS_ENTRIES_READ                    | PSP      | getEntryByCid                                                                                        | 1200/min          |  36000           |
| INFRACTION_REPORTS_READ              | PSP      | getInfractionReport                                                                                  | 600/min           |  18000           |
| INFRACTION_REPORTS_WRITE             | PSP      | createInfractionReport, acknowledgeInfractionReport, cancelInfractionReport, closeInfractionReport, updateInfractionReport   | 1200/min          |  36000           |
| INFRACTION_REPORTS_LIST_WITH_ROLE    | PSP      | listInfractionReports                                                                                | 40/min            |  200             |
| INFRACTION_REPORTS_LIST_WITHOUT_ROLE | PSP      | listInfractionReports                                                                                | 10/min            |  50              |
| KEYS_CHECK                           | PSP      | checkKeys                                                                                            | 70/min            |  70              |
| REFUNDS_READ                         | PSP      | getRefund                                                                                            | 1200/min          |  36000           |
| REFUNDS_WRITE                        | PSP      | createRefund, cancelRefund, closeRefund                                                              | 2400/min          |  72000           |
| REFUND_LIST_WITH_ROLE                | PSP      | listRefunds                                                                                          | 40/min            |  200             |
| REFUND_LIST_WITHOUT_ROLE             | PSP      | listRefunds                                                                                          | 10/min            |  50              |
| FRAUD_MARKERS_READ                   | PSP      | getFraudMarker                                                                                       | 600/min           |  18000           |
| FRAUD_MARKERS_WRITE                  | PSP      | createFraudMarker, cancelFraudMarker                                                                 | 1200/min          |  36000           |
| FRAUD_MARKERS_LIST                   | PSP      | listFraudMarkers                                                                                     | 600/min           |  18000           |
| PERSONS_STATISTICS_READ              | PSP      | getPersonStatistics                                                                                  | 12000/min         |  36000           |
| POLICIES_READ                        | PSP      | getBucketState                                                                                       | 60/min            |  200             |
| POLICIES_LIST                        | PSP      | listBucketStates                                                                                     | 6/min             |  20              |
| EVENT_LIST                           | PSP      | listEventNotifications                                                                               | 40/min            |  200             |


### Regras de contagem das políticas

- `ENTRIES_READ_USER_ANTISCAN`
  - Aplicável somente para chaves do tipo EMAIL e PHONE
  - status 200 ou 400: subtrai 1
  - status 404: subtrai 20
  - ordem de pagamento enviada
    - adiciona 1 para categoria Pessoa Física (PF)
    - adiciona 2 para categoria Pessoa Jurídica (PJ)

- `ENTRIES_READ_USER_ANTISCAN_V2`
  - Aplicável somente para chaves do tipo CPF, CNPJ e EVP
  - status 200 ou 400: subtrai 1
  - status 404: subtrai 20
  - ordem de pagamento enviada
    - adiciona 1 para categoria Pessoa Física (PF)
    - adiciona 2 para categoria Pessoa Jurídica (PJ)

  (*) O tamanho do balde das políticas ENTRIES_READ_USER_ANTISCAN e ENTRIES_READ_USER_ANTISCAN_V2 é categorizado de acordo com o tipo de
   usuário final realizando a consulta, Pessoa Física (PF) ou Pessoa Jurídica (PJ):
  |  Categoria   |  Taxa de reposição | Tamanho do balde |
  |--------------|--------------------|------------------|
  | PF           | 2/min              | 100              |
  | PJ           | 20/min             | 1.000            |

- `ENTRIES_READ_PARTICIPANT_ANTISCAN`
  - Aplicável para todos os tipos de chaves (EMAIL, PHONE, CPF, CNPJ e EVP)
  - status 200 ou 400: subtrai 1
  - status 404: subtrai 3
  - ordem de pagamento enviada: adiciona 1

  (**) O tamanho do balde nesta política depende da categoria em que se enquadra do participante. As seguintes categorias são possíveis:
  |  Categoria   | Taxa de reposição | Tamanho do balde |
  |--------------|-------------------|------------------|
  | A            | 25.000/min        | 50.000           |
  | B            | 20.000/min        | 40.000           |
  | C            | 15.000/min        | 30.000           |
  | D            | 8.000/min         | 16.000           |
  | E            | 2.500/min         | 5.000            |
  | F            | 250/min           | 500              |
  | G            | 25/min            | 250              |
  | H            | 2/min             | 50               |

- `CLAIMS_LIST_WITH_ROLE`
  - Aplicável quando há filtragem por doador/reivindicador
  - status diferente de 5XX: subtrai 1

- `CLAIMS_LIST_WITHOUT_ROLE`
  - Aplicável quando não há filtragem por doador/reivindicador
  - status diferente de 5XX: subtrai 1

- `REFUND_LIST_WITH_ROLE`
  - Aplicável quando há filtragem por requisitante/contestado
  - status diferente de 5XX: subtrai 1

- `REFUND_LIST_WITHOUT_ROLE`
  - Aplicável quando não há filtragem por requisitante/contestado
  - status diferente de 5XX: subtrai 1

- Demais políticas
  - status diferente de 5XX: subtrai 1

- Todas as políticas
  - status do grupo 5XX: não subtrai fichas

### Violação de limites

Caso o limite de uma política seja excedido, o que acontece quando a quantidade de fichas chega
a zero, será retornada uma resposta de erro com status `429`.

# Recomendações de desempenho

É altamente recomendável que as conexões HTTP para a comunicação com a API sejam reutilizadas, pois o custo de
estabelecimento de uma conexão mTLS é muito alto em termos de latência. O uso de um _pool_ de conexões HTTP
é uma alternativa efetiva para reutilização de conexões. A API retorna o header [`Keep-Alive`](https://tools.ietf.org/html/rfc2068#section-19.7.1.1)
com o parâmetro `timeout`. Nele é informado o tempo em segundos que o servidor esperará antes de fechar a conexão caso não ocorram
requisições adicionais.

É recomendável também que se utilize compressão. Para que as respostas da API utilizem compressão, adicione nas
requisições o header `Accept-Encoding: gzip`. O envio de requisições com compressão não é suportado.

# Evolução da API

As seguintes mudanças são esperadas e consideradas compatíveis:

- Adição de novos recursos na API.
- Adição de novos parâmetros opcionais a requisições.
- Adição de novos campos em respostas da API.
- Alteração da ordem de campos.
- Adição de novos elementos em enumerações

## Versionamento

A versão da API é composta por 4 elementos: _major_, _minor_, _patch_ e _release candidate_.

A versão que consta no _path_ da URL é o elemento _major_ da versão da API.

A evolução da versão se dá seguinte forma:

- *Major*: alterações incompatíveis, com quebra de contrato (v1.0.0 → v2.0.0)
- *Minor*: alterações compatíveis, sem quebra de contrato (v1.1.0 → v1.2.0)
- *Patch*: esclarecimentos às especificações, sem alterações funcionais (v1.1.1 → v1.1.2)
- *Release candidate*: versões de pré-lançamento de qualquer patch futuro, minor ou major (v1.0.0-rc1 → v1.0.0-rc2)

Não serão feitas mais que uma evolução _major_ em um período de 6 meses, ressalvado motivo de força maior.
Quando houver uma evolução _major_, a versão anterior ficará disponível por no mínimo 1 mês.

Alterações sem quebra de contrato e esclarecimentos às especificações podem ocorrer a qualquer momento.
Clientes devem estar preparados para lidar com essas mudanças sem quebrar.

## Histórico de Mudanças

Os pontos de alteração em relação a cada versão anterior estão disponíveis no [changelog](historico.md)

# Tratamento de erros

O DICT retorna códigos de status HTTP para indicar sucesso ou falhas das requisições.
Códigos 2xx indicam sucesso. Códigos 4xx indicam falhas causadas pelas informações
enviadas pelo cliente ou pelo estado atual das entidades. Códigos 5xx indicam problemas
no serviço no lado do DICT.

As respostas de erro incluem no corpo detalhes do erro seguindo o schema da RFC
[Problem Details for HTTP APIs](https://tools.ietf.org/html/rfc7807).
O campo `type` identifica o tipo de erro e no DICT segue o padrão:
`https://dict.pi.rsfn.net.br/api/v2/error/<TipoErro>`

Abaixo estão listados os tipos de erro do DICT.

<style>
  #error-definitions td:first-of-type {
    white-space: nowrap;
  }
</style>

<table id="error-definitions">
    <thead>
    <tr>
        <th>Tipo de erro</th>
        <th>Código</th>
        <th>Descrição</th>
    </tr>
    </thead>
    <tbody>
    <tr>
        <td colspan="3">
            <em>Geral</em>
        </td>
    </tr>
    <tr>
        <td>
            <code>Forbidden</code>
        </td>
        <td>403</td>
        <td>
            Requisição de participante autenticado viola alguma regra de autorização
        </td>
    </tr>
    <tr>
        <td>
            <code>BadRequest</code>
        </td>
        <td>400</td>
        <td>
            Requisição com formato inválido
        </td>
    </tr>
    <tr>
        <td>
            <code>NotFound</code>
        </td>
        <td>404</td>
        <td>
            Entidade não encontrada
        </td>
    </tr>
    <tr>
        <td>
            <code>ResourceConflict</code>
        </td>
        <td>409</td>
        <td>
            Este recurso está sendo processado por outra operação no momento. <br/>
            Indica-se que a requisição seja feita novamente em instantes.
        </td>
    </tr>
    <tr>
        <td>
            <code>Gone</code>
        </td>
        <td>410</td>
        <td>
            Recurso não está mais disponível
        </td>
    </tr>
    <tr>
        <td>
            <code>RateLimited</code>
        </td>
        <td>429</td>
        <td>
            Limite de requisições foi atingido <br/>
            Ver seção sobre <a href="#section/Seguranca/Limitacao-de-requisicoes">limitação de requisições</a>
        </td>
    </tr>
    <tr>
        <td>
            <code>InternalServerError</code>
        </td>
        <td>500</td>
        <td>
            Condição inesperada ao processar requisição.
        </td>
    </tr>
    <tr>
        <td>
            <code>ServiceUnavailable</code>
        </td>
        <td>503</td>
        <td>
            Serviço não está disponível no momento. <br/>
            Pode estar em manutenção ou fora da janela de funcionamento.
        </td>
    </tr>
    <tr>
        <td>
            <code>RequestSignatureInvalid</code>
        </td>
        <td>400</td>
        <td>
            Assinatura digital da requisição enviada é inválida.
        </td>
    </tr>
    <tr>
        <td>
            <code>RequestIdAlreadyUsed</code>
        </td>
        <td>400</td>
        <td>
            Requisição foi feita com mesmo `RequestId` de requisição <br/>
            feita anteriormente, mas com parâmetros diferentes.
        </td>
    </tr>
    <tr>
        <td>
            <code>InvalidReason</code>
        </td>
        <td>400</td>
        <td>
            Requisição foi feita com uma razão inválida para a operação
        </td>
    </tr>
    <tr>
        <td>
            <code>ParticipantInvalid</code>
        </td>
        <td>400</td>
        <td>
            O participante não pode participar na operação solicitada. <br/>
        </td>
    </tr>
    <tr>
        <td>
            <code>TaxIdNumberBlocked</code>
        </td>
        <td>400</td>
        <td>
            O CPF/CNPJ encontra-se bloqueado por ordem judicial.<br/>
        </td>
    </tr>
    <tr>
        <td>
            <code>UserOrAccountWithFraudRelatedRestriction</code>
        </td>
        <td>400</td>
        <td>
            Conta/usuário com restrição motivada por fundada suspeita de fraude em transações Pix.<br/>
        </td>
    </tr>
    <tr>
        <td>
            <code>DeprecatedResource</code>
        </td>
        <td>410</td>
        <td>
            Este recurso foi deprecado.
        </td>
    </tr>
    <tr>
        <td>
            <code>AccountTypeInvalid</code>
        </td>
        <td>400</td>
        <td>
            Requisição foi feita com um tipo de conta inválido para a operação. <br/>
        </td>
    </tr>
    <tr>
        <td colspan="3">
            <em>Vínculo</em>
        </td>
    </tr>
    <tr>
        <td>
            <code>EntryInvalid</code>
        </td>
        <td>400</td>
        <td>
            Existem campos inválidos ao tentar criar ou atualizar vínculo
        </td>
    </tr>
    <tr>
        <td>
            <code>EntryLimitExceeded</code>
        </td>
        <td>400</td>
        <td>
            Número de vínculos associados a conta transacional excedeu o limite máximo
        </td>
    </tr>
    <tr>
        <td>
            <code>EntryAlreadyExists</code>
        </td>
        <td>400</td>
        <td>
            Já existe vínculo para essa chave com o mesmo participante e dono
        </td>
    </tr>
    <tr>
        <td>
            <code>EntryCannotBeQueriedForBookTransfer</code>
        </td>
        <td>400</td>
        <td>
            Vínculo consultado está custodiado no mesmo PSP do usuário pagador para quem está sendo feita a consulta.
            Quando o pagador e o recebedor estão no mesmo PSP, não deve ser feita consulta ao DICT.
        </td>
    </tr>
    <tr>
        <td>
            <code>EntryKeyOwnedByDifferentPerson</code>
        </td>
        <td>400</td>
        <td>
            Já existe vínculo para essa chave mas ela é possuída por outra pessoa.<br/>
            Indica-se que seja feita uma reivindicação de posse.
        </td>
    </tr>
    <tr>
        <td>
            <code>EntryKeyInCustodyOfDifferentParticipant</code>
        </td>
        <td>400</td>
        <td>
            Já existe vínculo para essa chave com o mesmo dono, mas ela encontra-se associada
            a outro participante. Indica-se que seja feita uma reivindicação de portabilidade.
        </td>
    </tr>
    <tr>
        <td>
            <code>EntryLockedByClaim</code>
        </td>
        <td>400</td>
        <td>
            Existe uma reivindicação com status diferente de concluída ou cancelada para a chave
            do vínculo. Enquanto estiver nessa situação, o vínculo não pode ser excluído.
        </td>
    </tr>
    <tr>
        <td>
            <code>EntryTaxIdNumberByDifferentOwner</code>
        </td>
        <td>400</td>
        <td>
            CPF/CNPJ do vínculo diferente do CPF/CNPJ do dono da chave.
        </td>
    </tr>
    <tr>
        <td>
            <code>EntryBlocked</code>
        </td>
        <td>400</td>
        <td>
            O vínculo encontra-se bloqueado por ordem judicial e não pode ser consultado.
        </td>
    </tr>
    <tr>
        <td>
            <code>EntryWithFraudRelatedRestriction</code>
        </td>
        <td>400</td>
        <td>
            O vínculo encontra-se bloqueado devido à associação da conta/usuário com restrição motivada por fundada suspeita de fraude em transações Pix.
        </td>
    </tr>
    <tr>
        <td colspan="3">
            <em>Reivindicação</em>
        </td>
    </tr>
    <tr>
        <td>
            <code>ClaimInvalid</code>
        </td>
        <td>400</td>
        <td>
            Existem campos inválidos ao tentar criar ou atualizar reivindicação
        </td>
    </tr>
    <tr>
        <td>
            <code>ClaimTypeInconsistent</code>
        </td>
        <td>400</td>
        <td>
            Tipo de reivindicação pedida é inconsistente. Esse erro ocorre nas situações em que
            se tenta criar a) reivindicação de <em>posse</em>, mas vínculo existente tem como dona a mesma
            pessoa que reivindica ou b) reinvidicação de <em>portabilidade</em>, mas vínculo existente tem
            como dona pessoa diferente da que reivindica.
        </td>
    </tr>
    <tr>
        <td>
            <code>ClaimKeyNotFound</code>
        </td>
        <td>404</td>
        <td>
            Não existe vínculo registrado com a chave que está sendo reivindicada.
        </td>
    </tr>
    <tr>
        <td>
            <code>ClaimAlreadyExistsForKey</code>
        </td>
        <td>400</td>
        <td>
            Existe uma reivindicação com status diferente de concluída ou cancelada para a chave reivindicada.
            Nova reivindicação para a chave só pode ser criada se a atual foi concluída ou cancelada.
        </td>
    </tr>
    <tr>
        <td>
            <code>ClaimResultingEntryAlreadyExists</code>
        </td>
        <td>400</td>
        <td>
            Vínculo que resultaria ao processar reivindicação já existe, com mesma chave, participante e dono.
        </td>
    </tr>
    <tr>
        <td>
            <code>ClaimOperationInvalid</code>
        </td>
        <td>400</td>
        <td>
            Status atual da reivindicação não permite que operação seja feita.
        </td>
    </tr>
    <tr>
        <td>
            <code>ClaimResolutionPeriodNotEnded</code>
        </td>
        <td>400</td>
        <td>
            Para reivindicação de posse, PSP doador não pode <em>confirmar</em> antes do término do período resolução.
            Para portabilidade, PSP doador não pode <em>cancelar</em> por fim de prazo antes do término do período resolução.
        </td>
    </tr>
    <tr>
        <td>
            <code>ClaimCompletionPeriodNotEnded</code>
        </td>
        <td>400</td>
        <td>
            Para reivindicação de posse, se PSP reivindicador tenta encerrar antes do término do período encerramento.
        </td>
    </tr>
    <tr>
        <td colspan="3">
            <em>Notificação de infração</em>
        </td>
    </tr>
    <tr>
        <td>
            <code>InfractionReportInvalid</code>
        </td>
        <td>400</td>
        <td>
            Existem campos inválidos ao tentar criar ou atualizar a notificação de infração.
        </td>
    </tr>
    <tr>
        <td>
            <code>InfractionReportOperationInvalid</code>
        </td>
        <td>400</td>
        <td>
            Status atual da notificação de infração não permite que operação seja feita
            ou ela é vinculada a uma Recuperação de Valores e não pode ser cancelada por este endpoint.
        </td>
    </tr>
    <tr>
        <td>
            <code>InfractionReportTransactionNotFound</code>
        </td>
        <td>400</td>
        <td>
            A transação definida na notificação de infração não foi encontrada.
        </td>
    </tr>
    <tr>
        <td>
            <code>InfractionReportTransactionNotSettled</code>
        </td>
        <td>400</td>
        <td>
            A transação definida na notificação de infração não foi liquidada.
        </td>
    </tr>
    <tr>
        <td>
            <code>InfractionReportAlreadyBeingProcessedForTransaction</code>
        </td>
        <td>400</td>
        <td>
            Já existe uma notificação de infração em andamento para a transação informada.
        </td>
    </tr>
    <tr>
        <td>
            <code>InfractionReportAlreadyProcessedForTransaction</code>
        </td>
        <td>400</td>
        <td>
            Já existe uma notificação de infração fechado para a transação informada.
        </td>
    </tr>
    <tr>
        <td>
            <code>InfractionReportPeriodExpired</code>
        </td>
        <td>400</td>
        <td>
            O prazo para a notificação de infração sobre a transação expirou.
        </td>
    </tr>
    <tr>
        <td colspan="3">
            <em>Marcação de fraude</em>
        </td>
    </tr>
    <tr>
        <td>
            <code>FraudMarkerInvalid</code>
        </td>
        <td>400</td>
        <td>
            Existem campos inválidos ao tentar criar a marcação de fraude.
        </td>
    </tr>
    <tr>
        <td colspan="3">
            <em>Solicitação de Devolução</em>
        </td>
    </tr>
    <tr>
        <td>
            <code>RefundInvalid</code>
        </td>
        <td>400</td>
        <td>
            Existem campos inválidos ao tentar criar ou atualizar a solicitação de devolução.
        </td>
    </tr>
    <tr>
        <td>
            <code>RefundOperationInvalid</code>
        </td>
        <td>400</td>
        <td>
            Status atual da solicitação de devolução não permite que operação seja feita
            ou ela é vinculada a uma Recuperação de Valores e não pode ser cancelada por este endpoint.
        </td>
    </tr>
    <tr>
        <td>
            <code>RefundTransactionNotFound</code>
        </td>
        <td>400</td>
        <td>
            A transação definida na solicitação de devolução não foi encontrada.
        </td>
    </tr>
    <tr>
        <td>
            <code>RefundTransactionNotSettled</code>
        </td>
        <td>400</td>
        <td>
            A transação definida na solicitação de devolução não foi liquidada.
        </td>
    </tr>
    <tr>
        <td>
            <code>RefundTransactionInvalid</code>
        </td>
        <td>400</td>
        <td>
            A transação definida na solicitação de devolução é inválida (por ser igual à transação original ou por não possuir finalidade 'IPRT').
        </td>
    </tr>
    <tr>
        <td>
            <code>RefundAlreadyProcessedForTransaction</code>
        </td>
        <td>400</td>
        <td>
            Já existe uma solicitação de devolução processada para a transação informada.
        </td>
    </tr>
    <tr>
        <td>
            <code>RefundAlreadyBeingProcessedForTransaction</code>
        </td>
        <td>400</td>
        <td>
            Já existe uma solicitação de devolução em processamento para a transação informada.
        </td>
    </tr>
    <tr>
        <td>
            <code>RefundPeriodExpired</code>
        </td>
        <td>400</td>
        <td>
            O prazo para solicitar devolução para a transação expirou.
        </td>
    </tr>
    <tr>
        <td>
            <code>TransactionNotRefundable</code>
        </td>
        <td>400</td>
        <td>
            A transação informada na requisição não permite devolução.
        </td>
    </tr>
    <tr>
        <td>
            <code>RefundInfractionReportNotFound</code>
        </td>
        <td>400</td>
        <td>
            Uma notificação de infração correspondente à transação informada não foi encontrada.
        </td>
    </tr>
    <tr>
        <td>
            <code>TransactionRefundable</code>
        </td>
        <td>400</td>
        <td>
          Transação informada permite devolução.<br/>
        </td>
    </tr>
    <tr>
        <td>
            <code>TransactionTypeInvalid</code>
        </td>
        <td>400</td>
        <td>
          Transação informada tem um tipo inválido para a operação. Considere realizar uma PACS.008.<br/>
        </td>
    </tr>
    <tr>
        <td colspan="3">
            <em>Recuperação de Valores</em>
        </td>
    </tr>
    <tr>
        <td>
            <code>FundsRecoveryInvalid</code>
        </td>
        <td>400</td>
        <td>
            Existem campos inválidos ao tentar criar a recuperação de valores.
        </td>
    </tr>
    <tr>
        <td>
            <code>FundsRecoveryOperationInvalid</code>
        </td>
        <td>400</td>
        <td>
            Status atual da recuperação de valores não permite que operação seja feita.
        </td>
    </tr>
    <tr>
        <td>
            <code>FundsRecoveryTrackingGraphParameterInvalid</code>
        </td>
        <td>400</td>
        <td>
            Existem campos inválidos nos parâmetros de geração do grafo de rastreamento.
            Será retornada uma lista de <code>violation</code> contendo, para cada parâmetro inválido, o nome do parâmetro, o valor mínimo permitido (<code>minParameterValue</code>),
            o valor máximo permitido (<code>maxParameterValue</code>) e o valor informado na requisição.
        </td>
    </tr>
    <tr>
        <td>
            <code>FundsRecoveryTrackingTimeout</code>
        </td>
        <td>400</td>
        <td>
            Tempo limite para geração do grafo de rastreamento se esgotou.
        </td>
    </tr>
    <tr>
        <td>
            <code>FundsRecoveryTransactionNotIndexed</code>
        </td>
        <td>400</td>
        <td>
            A transação raiz da recuperação de valores não existe, ainda não foi indexada caso seja um booktransfer, ou não atende aos parâmetros do grafo de rastreio informados.
        </td>
    </tr>
    <tr>
        <td>
            <code>FundsRecoveryForTransactionAlreadyExists</code>
        </td>
        <td>400</td>
        <td>
            Já existe uma recuperação de valores com a mesma transação raiz.
        </td>
    </tr>
    <tr>
        <td>
            <code>FundsRecoveryTransactionNotEligible</code>
        </td>
        <td>400</td>
        <td>
            Transação raiz não é elegível para recuperação de valores. Possíveis motivos:
          <ul>
            <li>Transação raiz fora da janela de tempo</li>
            <li>Transação raiz não foi liquidada</li>
            <li>Transação raiz informada é uma devolução de camada subsequente (Finalidade IPRT) e não pode ser utilizada para abertura de Recuperação de Valores</li>
            <li>Transação raiz é uma transação de reembolso, mas foi utilizada para encerrar um reembolso com o motivo FALHA OPERACIONAL.</li>
         </ul>
        </td>
    </tr>
    <tr>
        <td>
            <code>FundsRecoveryPrioritizationInvalid</code> <span type="warning" class="sc-jtQUzJ jmDXKf"> Deprecated </span>
        </td>
        <td>400</td>
        <td>
            Lista de priorização na solicitação de bloqueio é inválida.
        </td>
    </tr>
    <tr>
        <td>
            <code>FundsRecoveryTransactionNotSettled</code>
        </td>
        <td>400</td>
        <td>
            A transação definida na recuperação de valores não foi liquidada.
        </td>
    </tr>
    </tbody>
</table>
