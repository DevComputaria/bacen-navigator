# pacs.002 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/PACS002.xlsx) · [YAML](pacs.002.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `pacs.002.001.10`

[XSD SPI 1.18](../xsd/pacs.002.spi.1.18.xsd)

## pacs.002

### Linha 2 · &lt;FIToFIPmtStsRpt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;FIToFIPmtStsRpt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 3 · GroupHeader &lt;GrpHdr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | GroupHeader &lt;GrpHdr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Set of characteristics shared by all individual transactions included in the status report message. |
| Comentários | Conjunto de elementos do cabeçalho da mensagem |
| Regra para o Brasil |  |

### Linha 4 · MessageIdentification &lt;MsgId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | MessageIdentification &lt;MsgId&gt; |
| Nome no Brasil | idMensagem |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Definition: Point to point reference, as assigned by the instructing party, and sent to the next party in the<br>chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure that MessageIdentification is unique per instructed party for a pre-agreed period. |
| Comentários | Identificação única de cada mensagem enviada |
| Regra para o Brasil | Deve ser preenchido no formato padrão Mxxxxxxxxkkkkkkkkkkkkkkkkkkkkkkk (32 caracteres; case sensitive, isso é, diferencia letras maiúsculas e minúsculas). Considerando que:<br>- M: fixo (1 caractere); <br>- xxxxxxxx: ISPB do emissor da mensagem  (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br>- kkkkkkkkkkkkkkkkkkkkkkk:  23 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9&#93;{23};<br>O participante direto do SPI deve garantir que o &lt;MsgId&gt; gerado por ele seja único, não se repetindo em qualquer outra mensagem enviada ao sistema. |

### Linha 5 · CreationDateTime &lt;CreDtTm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | CreationDateTime &lt;CreDtTm&gt; |
| Nome no Brasil | dataHoraCriacaoParaEmissao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | DateTime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição | Date and time at which the message was created. |
| Comentários | Data e hora de criação da mensagem pelo participante durante o processo de emissão ao sistema de liquidação, ou data e hora de criação da mensagem pelo sistema de liquidação durante o processo de emissão ao participante. |
| Regra para o Brasil | Deve ser preenchido no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z') |

### Linha 6 · TransactionInformationAndStatus &lt;TxInfAndSts&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | TransactionInformationAndStatus &lt;TxInfAndSts&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..&#42;&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Information concerning the original transactions, to which the status report message refers. |
| Comentários | Conjunto de elementos com Informações sobre as transações originais, às quais a mensagem do relatório de status se refere. |
| Regra para o Brasil | Campo Obrigatório. |

### Linha 7 · OriginalInstructionIdentification &lt;OrgnlInstrId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | OriginalInstructionIdentification &lt;OrgnlInstrId&gt; |
| Nome no Brasil | idInstrucaoOriginal |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by the original instructing party for the original instructed party, to unambiguously identify the original instruction. |
| Comentários | Identificação única da ordem de pagamento ou de sua devolução. |
| Regra para o Brasil | O campo deve ser preenchido com o:<br>-  idFimAFim (&lt;EndToEndId&gt;) da pacs.008 original, caso a resposta for originada de uma ordem de pagamento; ou                                                                                                                                                                           -  idOperacao (&lt;RtrId&gt;) da pacs.004 original, caso a resposta for originada de  uma devolução. |

### Linha 8 · OriginalEndToEndIdentification &lt;OrgnlEndToEndId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | OriginalEndToEndIdentification &lt;OrgnlEndToEndId&gt; |
| Nome no Brasil | idFimAFimOriginal |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Unambiguously identify the reported status. |
| Comentários | Identificação única do evento. Esse número é usado em toda a cadeia de mensagens de uma ordem de pagamento ou de sua devolução. |
| Regra para o Brasil | O campo deve ser preenchido com o idFimAFim (&lt;EndToEndId&gt;) da mensagem original (pacs.008 ou pacs.004). |

### Linha 9 · TransactionStatus &lt;TxSts&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | TransactionStatus &lt;TxSts&gt; |
| Nome no Brasil | situacaoDaTransacao |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Specifies the status of a transaction, in a coded form. |
| Comentários | Especifica o status de uma transação, em um formato codificado. |
| Regra para o Brasil | Deve ser preenchido com uma das opções estabelecidas na tabela de domínios. |

### Linha 10 · StatusReasonInformation &lt;StsRsnInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | StatusReasonInformation &lt;StsRsnInf&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;0..&#42;&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 11 · Reason &lt;Rsn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Reason &lt;Rsn&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 12 · Code &lt;Cd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Code &lt;Cd&gt; |
| Nome no Brasil | codigoDeErro |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Provides detailed information on the status reason. |
| Comentários | Conjunto de elementos que fornece informações detalhadas sobre o motivo do status, caso o status não seja positivo. |
| Regra para o Brasil | Campo opcional. Deve ser preenchido com os códigos de erros estabelecidas na tabela de domínios. |

### Linha 13 · AdditionalInformation &lt;AddtlInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | AdditionalInformation &lt;AddtlInf&gt; |
| Nome no Brasil | detalhamentoDoErro |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;0..&#42;&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 105 caracteres alfanuméricos |
| Definição | Further details on the status reason |
| Comentários | Informações complementares sobre o motivo do status |
| Regra para o Brasil | Campo opcional. Deve ser preenchido com informações adicionais sobre o erro ocorrido. |

### Linha 14 · EffectiveInterbankSettlementDate &lt;FctvIntrBkSttlmDt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | EffectiveInterbankSettlementDate &lt;FctvIntrBkSttlmDt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 15 · DateTime &lt;DtTm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | DateTime &lt;DtTm&gt; |
| Nome no Brasil | dataHoraLiquidacao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | DateTime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição | Date and time at which a transaction is completed and cleared, that is, payment is effected. |
| Comentários | Conjunto de elementos usado para informar a data e o horário da efetiva liquidação, caso ela tenha ocorrido. |
| Regra para o Brasil | Campo opcional usado somente pelo SPI  após efetiva liquidação da instrução de pagamento. Não deve ser preenchido pelos participantes. Data-hora no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z'). |

### Linha 16 · OriginalTransactionReference &lt;OrgnlTxRef&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | OriginalTransactionReference &lt;OrgnlTxRef&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 17 · InterbankSettlementDate &lt;IntrBkSttlmDt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | InterbankSettlementDate &lt;IntrBkSttlmDt&gt; |
| Nome no Brasil | dataContabil |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Date |
| Tamanho no Brasil | YYYY-MM-DD |
| Definição | Key elements used to identify the original transaction that is being referred to. |
| Comentários | Conjunto de Elementos usados para identificar a Data do Movimento Contábil |
| Regra para o Brasil | Campo opcional usado somente pelo SPI, para informar a data em que a instrução de pagamento foi contabilizada. Não deve ser preenchido pelos participantes. Data no formato padrão YYYY-MM-DD. |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

### Linha 3 · ACCC

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;TxSts&gt; TransactionStatus |
| Código | ACCC |
| Nome | AcceptedSettlementCompleted |
| Descrição | Settlement on the creditor's account has been completed. |
| Comentários | Notificação do SPI da conclusão da transação ao participante do usuário recebedor. |
| Fonte de referência | ExternalPaymentTransactionStatus1Code |

### Linha 4 · ACSC

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;TxSts&gt; TransactionStatus |
| Código | ACSC |
| Nome | AcceptedSettlementCompletedDebitorAccount |
| Descrição | Settlement completed.<br>Usage : this can be used by a Market Infrastructure reporting to Infrastructure Participant or an Account Servicer to Account Owner to report that the transaction account entry has been completed. |
| Comentários | Notificação do SPI da conclusão da transação ao participante do usuário pagador. |
| Fonte de referência |  |

### Linha 5 · ACSP

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;TxSts&gt; TransactionStatus |
| Código | ACSP |
| Nome | AcceptedSettlementInProcess |
| Descrição | All preceding checks such as technical validation and customer profile were successful and therefore the payment instruction has been accepted for execution. |
| Comentários | Ordem de pagamento aceita após as validações realizadas pelo participante do usuário recebedor. |
| Fonte de referência |  |

### Linha 6 · RJCT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;TxSts&gt; TransactionStatus |
| Código | RJCT |
| Nome | Rejected |
| Descrição | Payment instruction has been rejected. |
| Comentários | Ordem de pagamento/devolução rejeitada pelo SPI ou pelo participante do usuário recebedor por erro de negócio. |
| Fonte de referência |  |

### Linha 7 · AB03

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | AB03 |
| Nome | AbortedSettlementTimeout |
| Descrição | Settlement aborted due to timeout. |
| Comentários | Liquidação da transação interrompida devido a timeout no SPI.<br>Participante que gera o Erro: SPI |
| Fonte de referência | ExternalStatusReason1Code |

### Linha 8 · AB09

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | AB09 |
| Nome | ErrorCreditorAgent |
| Descrição | Transaction stopped due to error at the Creditor Agent. |
| Comentários | Transação interrompida devido a erro no participante do usuário recebedor.<br>Participante que gera o Erro: Participante do usuário recebedor |
| Fonte de referência |  |

### Linha 9 · AB11

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | AB11 |
| Nome | TimeoutDebtorAgent |
| Descrição | Transaction stopped due to timeout at the Debtor Agent. |
| Comentários | Timeout do participante emissor da ordem de pagamento.<br>Participante que gera o Erro: SPI |
| Fonte de referência |  |

### Linha 10 · AC03

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | AC03 |
| Nome | InvalidCreditorAccountNumber |
| Descrição | Creditor account number invalid or missing |
| Comentários | Número da agência e/ou conta transacional do usuário recebedor inexistente ou inválido.<br>Participante que gera o Erro: Participante do usuário recebedor |
| Fonte de referência |  |

### Linha 11 · AC06

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | AC06 |
| Nome | BlockedAccount |
| Descrição | Account specified is blocked, prohibiting posting of transactions against it. |
| Comentários | Conta transacional do usuário recebedor encontra-se bloqueada.<br>Participante que gera o Erro: Participante do usuário recebedor |
| Fonte de referência |  |

### Linha 12 · AC07

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | AC07 |
| Nome | ClosedCreditorAccountNumber |
| Descrição | Creditor account number closed |
| Comentários | Número da conta transacional do usuário recebedor encerrada.<br>Participante que gera o Erro: Participante do usuário recebedor |
| Fonte de referência |  |

### Linha 13 · AC14

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | AC14 |
| Nome | InvalidCreditorAccountType |
| Descrição | Creditor account type missing or invalid |
| Comentários | Tipo incorreto para a conta transacional do usuário recebedor.<br>Participante que gera o Erro: Participante do usuário recebedor |
| Fonte de referência |  |

### Linha 14 · AG01

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | AG01 |
| Nome | TransactionForbidden |
| Descrição | Transaction forbidden on this type of account (formerly NoAgreement) |
| Comentários | Transação relativa a ingresso de novos recursos em conta transacional destinados a exploração de loteria de apostas de quota fixa ilegais.<br><br>Participante que gera o Erro: Participante do usuário recebedor |
| Fonte de referência |  |

### Linha 15 · AG03

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | AG03 |
| Nome | TransactionNotSupported |
| Descrição | Transaction type not supported/authorized on this account |
| Comentários | Tipo de transação não é suportado/autorizado na conta transacional do usuário recebedor.<br>Exemplo: transferência para conta salário.<br>Participante que gera o Erro: Participante do usuário recebedor |
| Fonte de referência |  |

### Linha 16 · AG12

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | AG12 |
| Nome | NotAllowedBookTransfer |
| Descrição | Payment orders made by transferring funds from one account to another at the same financial institution (bank or payment institution) are not allowed. |
| Comentários | Não é permitida ordem de pagamento/devolução no SPI cujos recursos sejam transferidos de uma conta transacional para outra em uma mesma instituição participante ou entre participantes que utilizem o serviço de liquidação de um mesmo participante liquidante no SPI (booktransfer).<br>Participante que gera o Erro: SPI |
| Fonte de referência |  |

### Linha 17 · AG13

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | AG13 |
| Nome | ForbiddenReturnPayment |
| Descrição | Returned payments derived from previously returned transactions are not allowed. |
| Comentários | Não é permitido devolver a devolução de um pagamento instantâneo.<br>Participante que gera o Erro: SPI |
| Fonte de referência |  |

### Linha 18 · AGNT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | AGNT |
| Nome | IncorrectAgent |
| Descrição | Agent in the payment workflow is incorrect |
| Comentários | Participante direto não é liquidante do participante do usuário pagador.<br>Participante que gera o Erro: SPI |
| Fonte de referência |  |

### Linha 19 · AM01

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | AM01 |
| Nome | ZeroAmount |
| Descrição | Specified message amount is equal to zero |
| Comentários | Ordem de pagamento instantâneo com valor zero.<br>Participante que gera o Erro: SPI |
| Fonte de referência |  |

### Linha 20 · AM02

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | AM02 |
| Nome | NotAllowedAmount |
| Descrição | Specific transaction/message amount is greater than allowed maximum |
| Comentários | Ordem de pagamento/devolução em valor que faz superar o limite permitido para o tipo de conta transacional creditada.<br>Participante que gera o Erro: Participante do usuário recebedor |
| Fonte de referência |  |

### Linha 21 · AM04

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | AM04 |
| Nome | InsufficientFunds |
| Descrição | Amount of funds available to cover specified message amount is insufficient. |
| Comentários | Saldo insuficiente na conta PI do participante do usuário pagador.<br>Participante que gera o Erro: SPI |
| Fonte de referência |  |

### Linha 22 · AM09

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | AM09 |
| Nome | WrongAmount |
| Descrição | Amount received is not the amount agreed or expected |
| Comentários | Devolução de pagamento em valor que faz superar o valor da ordem de pagamento instantâneo correspondente.<br>Participante que gera o Erro: Participante do usuário recebedor |
| Fonte de referência |  |

### Linha 23 · AM12

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | AM12 |
| Nome | InvalidAmount |
| Descrição | Amount is invalid or missing |
| Comentários | Divergência entre a somatória dos valores do bloco valorDoDinheiroOuCompra e o campo valor.<br>Participante que gera o Erro: SPI |
| Fonte de referência |  |

### Linha 24 · AM18

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | AM18 |
| Nome | InvalidNumberOfTransactions |
| Descrição | Number of transactions is invalid or missing. Generic usage if cannot specify between group and payment information levels. |
| Comentários | Quantidade de transações inválida.<br>Participante que gera o Erro: SPI |
| Fonte de referência |  |

### Linha 25 · AM23

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | AM23 |
| Nome | AmountExceedsSettlementLimit |
| Descrição | Transaction amount exceeds settlement limit. |
| Comentários | Soma dos tributos informados resulta em valor inválido (superior ao valor da transação).<br>Participante que gera o Erro: SPI |
| Fonte de referência |  |

### Linha 26 · BE01

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | BE01 |
| Nome | InconsistenWithEndCustomer |
| Descrição | Identification of end customer is not consistent with associated account number. (formerly CreditorConsistency). |
| Comentários | CPF/CNPJ do usuário recebedor não é consistente com o titular da conta transacional especificada.<br>Participante que gera o Erro: Participante do usuário recebedor |
| Fonte de referência |  |

### Linha 27 · BE05

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | BE05 |
| Nome | UnrecognisedInitiatingParty |
| Descrição | Party who initiated the message is not recognised by the end customer |
| Comentários | CNPJ do iniciador de pagamento não se encontra cadastrado no arranjo Pix.<br>Participante que gera o Erro: SPI |
| Fonte de referência |  |

### Linha 28 · BE15

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | BE15 |
| Nome | InvalidIdentificationCode |
| Descrição | Identification code missing or invalid. |
| Comentários | Campo idConciliacaoRecebedor indevidamente não preenchido ou preenchido incorretamente.<br>Participante que gera o erro: Participante do usuário recebedor. |
| Fonte de referência |  |

### Linha 29 · BE17

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | BE17 |
| Nome | InvalidCreditorIdentificationCode |
| Descrição | Creditor or Ultimate Creditor identification code missing or invalid |
| Comentários | QR Code rejeitado pelo participante do usuário recebedor.<br>Participante que gera o Erro: Participante do usuário recebedor |
| Fonte de referência |  |

### Linha 30 · CH11

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | CH11 |
| Nome | CreditorIdentifierIncorrect |
| Descrição | Value in Creditor Identifier is incorrect |
| Comentários | CPF/CNPJ do usuário recebedor incorreto.<br>Participante que gera o Erro: Participante do usuário recebedor |
| Fonte de referência |  |

### Linha 31 · CH16

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | CH16 |
| Nome | ElementContentFormallyIncorrect |
| Descrição | Content is incorrect |
| Comentários | Preenchimento do conteúdo da mensagem incorreto ou incompatível com as regras de negócio.<br>Participante que gera o Erro: SPI |
| Fonte de referência |  |

### Linha 32 · CN01

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | CN01 |
| Nome | AuthorisationCancelled |
| Descrição | Authorisation is cancelled. |
| Comentários | Agendamento de pagamento recorrente cancelado com statusDoCancelamento igual a "ACCR (confirmado)". Participante que gera o Erro: Participante do usuário recebedor |
| Fonte de referência |  |

### Linha 33 · DS02

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | DS02 |
| Nome | OrderCancelled |
| Descrição | An authorized user has cancelled the order |
| Comentários | Ordem de pagamento rejeitada em função de configurações pré-estabelecidos pelos operadores da instituição no SPI-Web:<br>- bloqueio manual de envio de Pix; <br>- bloqueio automático de envio de Pix; ou<br>- atingimento do limite mínimo operacional da Conta PI.<br><br>Participante que gera o erro: SPI |
| Fonte de referência |  |

### Linha 34 · DS04

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | DS04 |
| Nome | OrderRejected |
| Descrição | The order was rejected by the bank side (for reasons concerning content) |
| Comentários | Ordem rejeitada pelo participante do usuário recebedor.<br>Participante que gera o Erro: Participante do usuário recebedor |
| Fonte de referência |  |

### Linha 35 · DS0G

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | DS0G |
| Nome | NotAllowedPayment |
| Descrição | Signer is not allowed to sign this operation type. |
| Comentários | Participante que assinou a mensagem não é autorizado a realizar a operação na conta PI debitada. No caso em que o participante que assinou a mensagem não é o titular da conta PI debitada nem é o liquidante no SPI do participante do usuário pagador.<br>Participante que gera o Erro: SPI |
| Fonte de referência |  |

### Linha 36 · DS27

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | DS27 |
| Nome | UserNotYetActivated |
| Descrição | The user is not yet activated |
| Comentários | Participante não se encontra cadastrado ou ainda não iniciou a operação no SPI.<br>Participante que gera o Erro: SPI |
| Fonte de referência |  |

### Linha 37 · DT02

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | DT02 |
| Nome | InvalidCreationDate |
| Descrição | Invalid creation date and time in Group Header (eg, historic date) |
| Comentários | Data e Hora do envio da mensagem inválida<br>Participante que gera o Erro: SPI |
| Fonte de referência |  |

### Linha 38 · DT05

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | DT05 |
| Nome | InvalidCutOffDate |
| Descrição | Associated message, payment information block or transaction was received after agreed processing cut-off date, i.e., date in the past. |
| Comentários | Transação extrapola o prazo máximo para devolução de pagamento instantâneo regulamentado pelo arranjo Pix.<br>Participante que gera o Erro: SPI |
| Fonte de referência |  |

### Linha 39 · DU03

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | DU03 |
| Nome | DuplicateTransaction |
| Descrição | Transaction is not unique. |
| Comentários | Ordem de pagamento rejeitada para evitar pagamento em duplicidade, quando a cobrança já tiver sido liquidada por outro arranjo de pagamento, por exemplo, boleto.<br> <br>Participante que gera o erro: Participante do usuário recebedor. |
| Fonte de referência |  |

### Linha 40 · DUPL

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | DUPL |
| Nome | DuplicatePayment |
| Descrição | Payment is a duplicate of another payment |
| Comentários | Pagamento efetuado em duplicidade nos casos em que as ordens de pagamento possuem IdConciliacaoDoRecebedor iguais para um mesmo usuário recebedor. É permitido que duas cobranças tenham o mesmo IdConciliacaoDoRecebedor desde que correspondam a usuários recebedores diferentes.<br>Participante que gera o erro: Participante do usuário recebedor. |
| Fonte de referência |  |

### Linha 41 · ED05

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | ED05 |
| Nome | SettlementFailed |
| Descrição | Settlement of the transaction has failed |
| Comentários | Erro no processamento do pagamento instantâneo  (erro genérico).<br>Participante que gera o Erro: SPI / Participante do usuário recebedor |
| Fonte de referência |  |

### Linha 42 · FF07

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | FF07 |
| Nome | InvalidPurpose |
| Descrição | Purpose is missing or invalid. |
| Comentários | Inconsistência entre a finalidade da transação e o preenchimento do bloco elementos Structured &lt;Strd&gt;.<br>Participante que gera o Erro: SPI |
| Fonte de referência |  |

### Linha 43 · FF08

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | FF08 |
| Nome | InvalidEndToEndId |
| Descrição | End to End Id missing or invalid |
| Comentários | Identificador da operação mal formatado.<br>Participante que gera o Erro: SPI |
| Fonte de referência |  |

### Linha 44 · FRAD

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | FRAD |
| Nome | FraudulentOrigin |
| Descrição | Cancellation requested following a transaction that was originated fraudulently. The use of the FraudulentOrigin code should be governed by jurisdictions. |
| Comentários | Ordem de pagamento rejeitada por fundada suspeita de fraude. <br>Participante que gera o erro: Participante do usuário recebedor |
| Fonte de referência |  |

### Linha 45 · INDT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | INDT |
| Nome | InvalidDetails |
| Descrição | Details is not valid for this field |
| Comentários | Conteúdo da mensagem incompatível com os parâmetros atribuídos à cobrança (QR Code) ou à instrução de pagamento (pain.013) que a originou. <br>Participante que gera o Erro: Participante do usuário recebedor. |
| Fonte de referência |  |

### Linha 46 · MD01

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | MD01 |
| Nome | NoMandate |
| Descrição | No Mandate |
| Comentários | ISPB do participante facilitador de serviço Pix Saque ou Pix Troco inexistente.<br>Participante que gera o Erro: SPI |
| Fonte de referência |  |

### Linha 47 · RC09

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | RC09 |
| Nome | InvalidDebtorClearingSystemMemberIdentifier |
| Descrição | Debtor ClearingSystemMember identifier is invalid or missing |
| Comentários | ISPB do participante do usuário pagador inválido ou inexistente.<br>Participante que gera o Erro: SPI |
| Fonte de referência |  |

### Linha 48 · RC10

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | RC10 |
| Nome | InvalidCreditorClearingSystemMemberIdentifier |
| Descrição | Creditor ClearingSystemMember identifier is invalid or missing |
| Comentários | ISPB do participante do usuário recebedor inválido ou inexistente. <br>Participante que gera o Erro: SPI |
| Fonte de referência |  |

### Linha 49 · RR04

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | RR04 |
| Nome | Regulatory Reason |
| Descrição | Regulatory Reason |
| Comentários | Ordem de pagamento em que o usuário pagador é sancionado por resolução do Conselho de Segurança das Nações Unidas (CSNU). Nos casos em que o usuário recebedor for o sancionado, a ordem de pagamento não deve ser rejeitada.<br>Participante que gera o Erro: Participante do usuário recebedor |
| Fonte de referência |  |

### Linha 50 · RR06

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | RR06 |
| Nome | TaxInformationInvalid |
| Descrição | Tax information missing, incomplete or invalid. |
| Comentários | O bloco de elementos somente poderá ser preenchido quando os campos cpfCnpjUsuarioPagador e cpfCnpjUsuarioRecebedor forem ambos Pessoa Jurídica (14 caracteres) e o campo formaDeIniciacao for igual a 'QRES', 'APES', 'MANU' ou 'DICT'.<br><br>Participante que gera o Erro: SPI |
| Fonte de referência |  |

### Linha 51 · SL02

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | SL02 |
| Nome | SpecificServiceOfferedByCreditorAgent |
| Descrição | Due to specific service offered by the Creditor Agent |
| Comentários | A transação referenciada na mensagem de devolução (pacs.004) original não está relacionada aos serviços de Pix Saque ou Pix Troco.<br>Participante que gera o Erro: Participante do usuário recebedor |
| Fonte de referência |  |

### Linha 52 · UPAY

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>        &lt;StsRsnInf&gt; StatusReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | UPAY |
| Nome | UnduePayment |
| Descrição | Payment is not justified |
| Comentários | Pagamento é indevido por ausência de recorrência válida/ativa. <br>Participante que gera o Erro: Participante do usuário recebedor |
| Fonte de referência |  |

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | pacs.002&#95;ERRO&#95;1&#95;msg.xml |
| 3 | pacs.002&#95;PSP&#95;1&#95;msg.xml |
| 4 | pacs.002&#95;PSP&#95;10&#95;msg.xml |
| 5 | pacs.002&#95;SPI&#95;1&#95;msg.xml |
| 6 | pacs.002&#95;SPI&#95;10&#95;msg.xml |
