# camt.029 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/CAMT029.xlsx) · [YAML](camt.029.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `camt.029.001.12`

[XSD SPI 1.2](../xsd/camt.029.spi.1.2.xsd)

## camt.029

### Linha 2 · &lt;RsltnOfInvstgtn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;RsltnOfInvstgtn&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 3 · Assignment &lt;Assgnmt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | Assignment &lt;Assgnmt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Identifies the assignment of an investigation case from an assigner to an assignee. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 4 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | idMensagemDoCancelamento |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Uniquely identifies the case assignment. |
| Comentários | Identificação da mensagem de resposta de cancelamento. |
| Regra para o Brasil | Deve ser preenchido no formato padrão "Mxxxxxxxxkkkkkkkkkkkkkkkkkkkkkkk" (32 caracteres; "case sensitive", isso é, diferencia letras maiúsculas e minúsculas). Considerando que:<br> -  'M':  fixo (1 caractere); <br> - 'xxxxxxxx':  ISPB do emissor da mensagem  (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br> - 'kkkkkkkkkkkkkkkkkkkkkkk':  23 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9{23}&#93;;<br><br>O participante direto do SPI deve garantir que o &lt;Id&gt; gerado por ele seja único, não se repetindo em qualquer outra mensagem enviada ao sistema. |

### Linha 5 · Assigner &lt;Assgnr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | Assigner &lt;Assgnr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Party who assigns the case. This is also the sender of the message. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 6 · Agent &lt;Agt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Agent &lt;Agt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Identification of a financial institution. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 7 · FinancialInstitutionIdentification &lt;FinInstnId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | FinancialInstitutionIdentification &lt;FinInstnId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique and unambiguous identification of a party.Unique and unambiguous identification of a financial institution, as assigned under na internationally recognised or proprietary identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 8 · ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Information used to identify a member within a clearing system. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 9 · MemberIdentification &lt;MmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | MemberIdentification &lt;MmbId&gt; |
| Nome no Brasil | participanteAtualizaSolicitacaoDoCancelamento |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Identification of a member of a clearing system. |
| Comentários | Identificação do participante que atualiza o status da solicitação de cancelamento. |
| Regra para o Brasil | Deve ser preenchido com o ISPB do participanteDestinatarioDoCancelamento da camt.055 original. |

### Linha 10 · Assignee &lt;Assgne&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | Assignee &lt;Assgne&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Party to which the case is assigned. This is also the receiver of the message. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 11 · Agent &lt;Agt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Agent &lt;Agt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Identification of a financial institution. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 12 · FinancialInstitutionIdentification &lt;FinInstnId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | FinancialInstitutionIdentification &lt;FinInstnId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique and unambiguous identification of a party.Unique and unambiguous identification of a financial institution, as assigned under na internationally recognised or proprietary identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 13 · ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Information used to identify a member within a clearing system. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 14 · MemberIdentification &lt;MmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | MemberIdentification &lt;MmbId&gt; |
| Nome no Brasil | participanteRecebeAtualizacaoDoCancelamento |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Identification of a member of a clearing system. |
| Comentários | Identificação do participante que recebe a atualização do status da solicitação de cancelamento. |
| Regra para o Brasil | Deve ser preenchido com o ISPB do participanteSolicitanteDoCancelamento da camt.055 original. |

### Linha 15 · CreationDateTime &lt;CreDtTm&gt;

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
| Definição | Date and time at which the assignment was created. |
| Comentários | Data e hora de criação da mensagem de resposta de cancelamento pelo participante durante o processo de emissão ao sistema de liquidação, ou data e hora de criação da mensagem pelo sistema de liquidação durante o processo de emissão ao participante. |
| Regra para o Brasil | Deve ser preenchido no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z'). |

### Linha 16 · Status &lt;Sts&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | Status &lt;Sts&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Indicates the status of the investigation. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 17 · Confirmation &lt;Conf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | Confirmation &lt;Conf&gt; |
| Nome no Brasil | statusDaSolicitacao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Specifies the status of the investigation, in a coded form. |
| Comentários | Informação do status da solicitação do cancelamento. |
| Regra para o Brasil | Deve ser preenchido com o código genérico 'INFO'. |

### Linha 18 · CancellationDetails &lt;CxlDtls&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | CancellationDetails &lt;CxlDtls&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the details of the underlying transactions being cancelled. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 19 · OriginalPaymentInformationAndStatus &lt;OrgnlPmtInfAndSts&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | OriginalPaymentInformationAndStatus &lt;OrgnlPmtInfAndSts&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides information on the original (group of) transactions, to which the cancellation status refers. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 20 · OriginalPaymentInformationCancellationIdentification &lt;OrgnlPmtInfCxlId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | OriginalPaymentInformationCancellationIdentification &lt;OrgnlPmtInfCxlId&gt; |
| Nome no Brasil | idCancelamentoAgendamentoOriginal |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 29 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by the original assigner, to unambiguously identify the original payment information cancellation request. |
| Comentários | Identificação única do cancelamento. |
| Regra para o Brasil | Deve ser preenchido com o idCancelamentoAgendamento da camt.055 original. |

### Linha 21 · OriginalPaymentInformationIdentification &lt;OrgnlPmtInfId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | OriginalPaymentInformationIdentification &lt;OrgnlPmtInfId&gt; |
| Nome no Brasil | idConciliacaoRecebedorOriginal |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 35 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by the original sending party, to unambiguously identify the original payment information group. |
| Comentários | Identificação única da transação. |
| Regra para o Brasil | Deve ser preenchido com o idConciliacaoRecebedor da pain.013 original. |

### Linha 22 · PaymentInformationCancellationStatus &lt;PmtInfCxlSts&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | PaymentInformationCancellationStatus &lt;PmtInfCxlSts&gt; |
| Nome no Brasil | statusDoCancelamento |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Specifies the status of a cancellation request, related to a payment information group. |
| Comentários | Define a situação da solicitação do cancelamento. |
| Regra para o Brasil | Deve ser preenchido com uma das opções estabelecida na tabela de domínios. |

### Linha 23 · CancellationStatusReasonInformation &lt;CxlStsRsnInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | CancellationStatusReasonInformation &lt;CxlStsRsnInf&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides detailed information on the cancellation status reason. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 24 · Reason &lt;Rsn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Reason &lt;Rsn&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the reason for the status report. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 25 · Proprietary &lt;Prtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Proprietary &lt;Prtry&gt; |
| Nome no Brasil | codigoDeRejeicaoDoCancelamento |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Reason for the status, in a proprietary form. |
| Comentários | Especifica os motivos da rejeição da solicitação do cancelamento. |
| Regra para o Brasil | Regra de preenchimento: <br><br>1) Se &lt;PmtInfCxlSts&gt; for igual a ACCR, o bloco &lt;CxlStsRsnInf&gt; não deve ser preenchido;<br>2) Se &lt;PmtInfCxlSts&gt; for igual a RJCR, o bloco &lt;CxlStsRsnInf&gt; deve ser preenchido com o código de rejeição do cancelamento. |

### Linha 26 · TransactionInformationAndStatus &lt;TxInfAndSts&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | TransactionInformationAndStatus &lt;TxInfAndSts&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Information concerning the original transactions, to which the cancellation request message refers. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 27 · OriginalEndToEndIdentification &lt;OrgnlEndToEndId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | OriginalEndToEndIdentification &lt;OrgnlEndToEndId&gt; |
| Nome no Brasil | idFimAFimOriginal |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by the original initiating party, to unambiguously identify the original transaction. |
| Comentários | Identificação única do evento. Esse número é usado em toda a cadeia de mensagens de uma instrução de pagamento. |
| Regra para o Brasil | Deve ser preenchido com o identificador idFimAFim da pain.013 original. |

### Linha 28 · &lt;SplmtryData&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;SplmtryData&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 29 · &lt;Envlp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Envlp&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 30 · CancellationProcessingDetails &lt;CxlPrcgDtls&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | CancellationProcessingDetails &lt;CxlPrcgDtls&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil | Regra de preenchimento: <br><br>1) Se statusDoCancelamento for igual a 'ACCR', o bloco de elementos &lt;CxlPrcgDtls&gt; deve ser preenchido com o código 'DHAC' e a data-hora da aceitação do cancelamento;<br>2) Se statusDoCancelamento for igual a 'RJCR', o bloco de elementos &lt;CxlPrcgDtls&gt; deve ser preenchido com o código 'DHRC' e a data-hora da rejeição do cancelamento. |

### Linha 31 · CancellationProcessingType &lt;CxlPrcgTp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | CancellationProcessingType &lt;CxlPrcgTp&gt; |
| Nome no Brasil | tipoAceitacaoOuRejeicao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição |  |
| Comentários |  |
| Regra para o Brasil | Deve ser preenchido com uma das opções estabelecida na Tabela de Domínios. |

### Linha 32 · ProcessingDateTime &lt;PrcgDtTm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | ProcessingDateTime &lt;PrcgDtTm&gt; |
| Nome no Brasil | dataHoraAceitacaoOuRejeicaoDoCancelamento |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | DateTime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição |  |
| Comentários |  |
| Regra para o Brasil | Deve ser preenchido com:<br><br>- A data e o horário da aceitação da solicitação de cancelamento; ou<br>- A data e o horário da rejeição da solicitação de cancelamento.<br><br>Formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z'). |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

### Linha 3 · INFO

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Sts&gt; Status<br>        &lt;Conf&gt; Confirmation |
| Código | INFO |
| Nome | AdditionalInformationSent |
| Descrição | Informações adicionais enviadas na mensagem |
| Comentários | ExternalInvestigationExecutionConfirmation1Code |
| Fonte de referência | ExternalInvestigationExecutionConfirmation1Code |

### Linha 4 · ACCR

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CxlDtls&gt; CancellationDetails<br>        &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>                &lt;PmtInfCxlSts&gt; PaymentInformationCancellationStatus |
| Código | ACCR |
| Nome | AcceptedCancellationRequest |
| Descrição | Solicitação de cancelamento aceita |
| Comentários |  |
| Fonte de referência | GroupCancellationStatus1Code |

### Linha 5 · RJCR

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CxlDtls&gt; CancellationDetails<br>        &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>                &lt;PmtInfCxlSts&gt; PaymentInformationCancellationStatus |
| Código | RJCR |
| Nome | RejectedCancellationRequest |
| Descrição | Solicitação de cancelamento rejeitada |
| Comentários |  |
| Fonte de referência |  |

### Linha 6 · AB09

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CxlDtls&gt; CancellationDetails<br>        &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>                &lt;CxlStsRsnInf&gt; CancellationStatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | AB09 |
| Nome | ErrorCreditorAgent |
| Descrição | Transação interrompida devido a erro no participante do usuário recebedor. |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário recebedor |
| Fonte de referência | ExternalPaymentCancellationRejection1Code |

### Linha 7 · AB10

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CxlDtls&gt; CancellationDetails<br>        &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>                &lt;CxlStsRsnInf&gt; CancellationStatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | AB10 |
| Nome | ErrorInstructedAgent |
| Descrição | Transação interrompida devido a erro no participante do usuário pagador. |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário pagador |
| Fonte de referência |  |

### Linha 8 · CH16

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CxlDtls&gt; CancellationDetails<br>        &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>                &lt;CxlStsRsnInf&gt; CancellationStatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | CH16 |
| Nome | ElementContentFormallyIncorrect |
| Descrição | idConciliacaoRecebedor não corresponde ao originalmente informado. |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário pagador/participante do usuário recebedor |
| Fonte de referência |  |

### Linha 9 · CRNC

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CxlDtls&gt; CancellationDetails<br>        &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>                &lt;CxlStsRsnInf&gt; CancellationStatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | CRNC |
| Nome | CreditorIdentifierNotCorrespond |
| Descrição | CPF/CNPJ do usuário recebedor não corresponde ao dado contido na recorrência/autorização. |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário pagador/participante do usuário recebedor |
| Fonte de referência |  |

### Linha 10 · DENC

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CxlDtls&gt; CancellationDetails<br>        &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>                &lt;CxlStsRsnInf&gt; CancellationStatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | DENC |
| Nome | DebtorIdentifierNotCorrespond |
| Descrição | CPF/CNPJ do usuário pagador não corresponde ao dado contido na recorrência/autorização. |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário recebedor / participante do usuário pagador |
| Fonte de referência |  |

### Linha 11 · FBRD

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CxlDtls&gt; CancellationDetails<br>        &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>                &lt;CxlStsRsnInf&gt; CancellationStatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | FBRD |
| Nome | FailureToComplyBusinessRuleDeadline |
| Descrição | Mensagem de solicitação do cancelamento (camt.055) não recebida pelo participante do usuário pagador no prazo adequado para sua operacionalização (até 22H:00 do dia anterior a data de liquidação). |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário pagador |
| Fonte de referência |  |

### Linha 12 · FF08

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CxlDtls&gt; CancellationDetails<br>        &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>                &lt;CxlStsRsnInf&gt; CancellationStatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | FF08 |
| Nome | InvalidEndToEndId |
| Descrição | idFimAFim não corresponde ao originalmente informado. |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário pagador / participante do usuário recebedor |
| Fonte de referência |  |

### Linha 13 · PRJL

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CxlDtls&gt; CancellationDetails<br>        &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>                &lt;CxlStsRsnInf&gt; CancellationStatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | PRJL |
| Nome | InvalidCancellationRequest |
| Descrição | Cancelamento de agendamento (camt.055) inválido, pagamento recorrente já foi concluído com sucesso no fluxo de liquidação. |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário recebedor / participante do usuário pagador |
| Fonte de referência |  |

### Linha 14 · DHAC

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;SplmtryData&gt; <br>        &lt;Envlp&gt; <br>                &lt;CxlPrcgDtls&gt; CancellationProcessingDetails<br>                                &lt;CxlPrcgTp&gt; CancellationProcessingType |
| Código | DHAC |
| Nome | data-hora de aceitação do cancelamento |
| Descrição | data-hora de aceitação do cancelamento |
| Comentários |  |
| Fonte de referência | CancellationProcessingTypeCodeCamt029 |

### Linha 15 · DHRC

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;SplmtryData&gt; <br>        &lt;Envlp&gt; <br>                &lt;CxlPrcgDtls&gt; CancellationProcessingDetails<br>                                &lt;CxlPrcgTp&gt; CancellationProcessingType |
| Código | DHRC |
| Nome | data-hora de rejeição do cancelamento |
| Descrição | data-hora de rejeição do cancelamento |
| Comentários |  |
| Fonte de referência |  |

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | camt.029&#95;ACEITA&#95;CANCELAMENTO&#95;msg.xml |
| 3 | camt.029&#95;PSP&#95;Pagador&#95;Rejeita&#95;Cancelamento.xml |
| 4 | camt.029&#95;PSP&#95;Recebedor&#95;Aceita&#95;Cancelamento.xml |
| 5 | camt.029&#95;REJEITA&#95;CANCELAMENTO&#95;msg.xml |
