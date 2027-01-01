# camt.055 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/CAMT055.xlsx) · [YAML](camt.055.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `camt.055.001.11`

[XSD SPI 1.1](../xsd/camt.055.spi.1.1.xsd)

## camt.055

### Linha 2 · &lt;CstmrPmtCxlReq&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;CstmrPmtCxlReq&gt; |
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
| Comentários | Identificação única da mensagem de solicitação do cancelamento. |
| Regra para o Brasil | Deve ser preenchido no formato padrão "Mxxxxxxxxkkkkkkkkkkkkkkkkkkkkkkk" (32 caracteres; "case sensitive", isso é, diferencia letras maiúsculas e minúsculas). Considerando que:<br> -  "M":  fixo (1 caractere); <br> - "xxxxxxxx":  ISPB do emissor da mensagem  (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br> - "kkkkkkkkkkkkkkkkkkkkkkk":  23 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9{23}&#93;;<br><br>O participante direto do SPI deve garantir que o &lt;Id&gt; gerado por ele seja único, não se repetindo em qualquer outra mensagem enviada ao sistema. |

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
| Nome no Brasil | participanteSolicitanteDoCancelamento |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Identification of a member of a clearing system. |
| Comentários | Identificação do participante que solicita o cancelamento. |
| Regra para o Brasil | Deve ser preenchido com o ISPB do participante direto ou indireto do SPI, conforme o caso, no qual o usuário detém a conta transacional. Caso a iniciativa do cancelamento seja do usuário pagador ou do participante do usuário pagador, o campo deve ser preenchido com o ISPB do participante do usuário pagador, e caso a iniciativa do cancelamento seja do usuário recebedor ou do participante do usuário recebedor, o campo deve ser preenchido com o ISPB do participante de usuário recebedor. <br><br>Caso o participante que solicita o cancelamento seja participante indireto do SPI, a busca da identificação do seu liquidante será realizada por procedimento interno do SPI. |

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
| Nome no Brasil | participanteDestinatarioDoCancelamento |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Identification of a member of a clearing system. |
| Comentários | Identificação do participante que recebe a solicitação de cancelamento. |
| Regra para o Brasil | Deve ser preenchido com o ISPB do participante direto ou indireto do SPI, conforme o caso, no qual o usuário detém a conta transacional. Se o participanteSolicitanteDoCancelamento for o participante do usuário pagador, o campo participanteDestinatarioDoCancelamento deve ser preenchido com o ISPB do participante do usuário recebedor, e de forma análoga, se o participanteSolicitanteDoCancelamento for o participante do usuário recebedor, o campo  participanteDestinatarioDoCancelamento deve ser preenchido com o ISPB do participante do usuário pagador.<br><br>Caso o participante que recebe a solicitação de cancelamento seja participante indireto do SPI, a busca da identificação do seu liquidante será realizado por procedimento interno do SPI. |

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
| Comentários | Data e hora de criação da mensagem de solicitação de cancelamento pelo participante durante o processo de emissão ao sistema de liquidação, ou data e hora de criação da mensagem pelo sistema de liquidação durante o processo de emissão ao participante. |
| Regra para o Brasil | Deve ser preenchido no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z'). |

### Linha 16 · Underlying &lt;Undrlyg&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | Underlying &lt;Undrlyg&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Identifies the payment instruction to be cancelled. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 17 · OriginalPaymentInformationAndCancellation &lt;OrgnlPmtInfAndCxl&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | OriginalPaymentInformationAndCancellation &lt;OrgnlPmtInfAndCxl&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides information on the original (group of) transactions, to which the cancellation request refers. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 18 · PaymentCancellationIdentification &lt;PmtCxlId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | PaymentCancellationIdentification &lt;PmtCxlId&gt; |
| Nome no Brasil | idCancelamentoAgendamento |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 29 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by the assigner, to unambiguously identify the cancellation request. Usage: The cancellation request identification can be used for reconciliation or to link tasks relating to the cancellation request. |
| Comentários | Identificação único do cancelamento. Este campo será utilizado para controle de idempotência. |
| Regra para o Brasil | CAxxxxxxxxyyyyMMddkkkkkkkkkkk (29 caracteres; "case sensitive", isso é, diferencia letras maiúsculas e minúsculas), sendo:<br> - 'CA':  fixo (2 caracteres);<br> - 'xxxxxxxx':  ISPB do agente que envia a mensagem camt.055 (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br>- 'yyyyMMdd':  data de criação da mensagem camt.055 (8 caracteres numéricos &#91;0-9&#93;). Para a definição da respectiva data deve ser considerado o Horário de Brasília (BRT);<br> - 'kkkkkkkkkkk':  sequencial criado pelo agente que gerou a mensagem camt.055 (11 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9&#93;{11}). Deve ser único dentro de cada yyyyMMdd. |

### Linha 19 · OriginalPaymentInformationIdentification &lt;OrgnlPmtInfId&gt;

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
| Definição | Unique and unambiguous identifier of the original payment information block, as assigned by the original sending party. |
| Comentários | Identificação única da transação. |
| Regra para o Brasil | Deve ser preenchido com o identificador idConciliacaoRecebedor da pain.013 original. |

### Linha 20 · CancellationReasonInformation &lt;CxlRsnInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | CancellationReasonInformation &lt;CxlRsnInf&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Detailed information on the cancellation reason. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 21 · Originator &lt;Orgtr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Originator &lt;Orgtr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Party that issues the cancellation request. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 22 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique and unambiguous identification of a party. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 23 · PrivateIdentification &lt;PrvtId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | PrivateIdentification &lt;PrvtId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique and unambiguous identification of a person, for example a passport. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 24 · Other &lt;Othr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Other &lt;Othr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique identification of a person, as assigned by an institution, using an identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 25 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 8.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | cpfCnpjUsuarioSolicitanteDoCancelamento |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 11 caracteres numéricos para CPF ou 14 caracteres alfanuméricos para CNPJ |
| Definição | Unique and unambiguous identification of a person. |
| Comentários | Identificação do solicitante do cancelamento. |
| Regra para o Brasil | Deve ser preenchido com CPF ou CNPJ da parte que iniciou o cancelamento - usuário pagador, usuário recebedor, participante do usuário pagador ou participante do usuário recebedor. O CPF será utilizado com 11 dígitos e o CNPJ com 14 caracteres (ambos com dígitos verificadores). Deve ser informado sem pontos ou traços. |

### Linha 26 · Reason &lt;Rsn&gt;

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
| Definição | Specifies the reason for the cancellation. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 27 · Proprietary &lt;Prtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Proprietary &lt;Prtry&gt; |
| Nome no Brasil | motivoDoCancelamento |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Reason for the cancellation request, in a proprietary form. |
| Comentários | Especifica o motivo do cancelamento. |
| Regra para o Brasil | Deve ser preenchido com uma das opções estabelecidas na Tabela de Domínios. |

### Linha 28 · TransactionInformation &lt;TxInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | TransactionInformation &lt;TxInf&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Information concerning the original transactions, to which the cancellation request message refers. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 29 · OriginalEndToEndIdentification &lt;OrgnlEndToEndId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | OriginalEndToEndIdentification &lt;OrgnlEndToEndId&gt; |
| Nome no Brasil | idFimAFimOriginal |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by the original initiating party, to unambiguously identify the original transaction. |
| Comentários | Identificação única do evento. Esse número é usado em toda a cadeia de mensagens de uma instrução de pagamento. |
| Regra para o Brasil | Deve ser preenchido como o identificador idFimAFim da pain.013 original. |

### Linha 30 · &lt;SplmtryData&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;SplmtryData&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários | Conjunto de elementos usado para discriminar as datas-horas do processamento do cancelamento. |
| Regra para o Brasil |  |

### Linha 31 · &lt;Envlp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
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

### Linha 32 · &lt;CxlPrcgDtls&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;CxlPrcgDtls&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil | Regra de preenchimento:<br> <br>1) Caso o participanteSolicitanteDoCancelamento seja o participante do usuário recebedor, o bloco &lt;CltnPrcsngDtls&gt; deve ser preenchido com o código DHSR e a data-hora da solicitação do cancelamento encaminhada pelo participante do usuário recebedor;<br>2) Caso o participanteSolicitanteDoCancelamento seja o participante do usuário pagador, o bloco &lt;CltnPrcsngDtls&gt; deve ser preenchido com o código DHIP e a data-hora do cancelamento informado pelo participante do usuário pagador. |

### Linha 33 · CancellationProcessingType &lt;CxlPrcgTp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | CancellationProcessingType &lt;CxlPrcgTp&gt; |
| Nome no Brasil | tipoSolicitacaoOuInformacao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição |  |
| Comentários |  |
| Regra para o Brasil | Deve ser preenchido com uma das opções estabelecida na Tabela de Domínios. |

### Linha 34 · ProcessingDateTime &lt;PrcgDtTm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | ProcessingDateTime &lt;PrcgDtTm&gt; |
| Nome no Brasil | dataHoraDaSolicitacaoOuInformacao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | DateTime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição |  |
| Comentários |  |
| Regra para o Brasil | Deve ser preenchido com:<br><br>- A data e o horário da solicitação do cancelamento encaminhada pelo participante do usuário recebedor; ou<br>- A data e o horário do cancelamento informado pelo participante do usuário pagador.<br><br>Formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z'). |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

### Linha 3 · ACCT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Undrlyg&gt; Underlying<br>        &lt;OrgnlPmtInfAndCxl&gt; OriginalPaymentInformationAndCancellation<br>                &lt;CxlRsnInf&gt; CancellationReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | ACCT |
| Nome | Encerramento de conta transacional |
| Descrição | Cancelamento do agendamento decorrente de encerramento da conta transacional do usuário pagador ou do usuário recebedor |
| Comentários |  |
| Fonte de referência | ExternalCancellationReason1Code |

### Linha 4 · BLCK

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Undrlyg&gt; Underlying<br>        &lt;OrgnlPmtInfAndCxl&gt; OriginalPaymentInformationAndCancellation<br>                &lt;CxlRsnInf&gt; CancellationReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | BLCK |
| Nome | Bloqueio de conta transacional |
| Descrição | Cancelamento do agendamento decorrente de bloqueio da conta transacional do usuário pagador ou do usuário recebedor |
| Comentários |  |
| Fonte de referência |  |

### Linha 5 · CCLD

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Undrlyg&gt; Underlying<br>        &lt;OrgnlPmtInfAndCxl&gt; OriginalPaymentInformationAndCancellation<br>                &lt;CxlRsnInf&gt; CancellationReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | CCLD |
| Nome | Cancelamento da autorização para pagamentos periódicos |
| Descrição | Cancelamento do agendamento decorrente do cancelamento da autorização para pagamentos periódicos |
| Comentários | Deve ser utilizado somente pelo participante do usuário pagador |
| Fonte de referência |  |

### Linha 6 · FAIL

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Undrlyg&gt; Underlying<br>        &lt;OrgnlPmtInfAndCxl&gt; OriginalPaymentInformationAndCancellation<br>                &lt;CxlRsnInf&gt; CancellationReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | FAIL |
| Nome | Falha ou erro na liquidação |
| Descrição | Cancelamento do agendamento por falha ou erro no fluxo de liquidação |
| Comentários | Deve ser utilizado somente pelo participante do usuário pagador |
| Fonte de referência |  |

### Linha 7 · OTHR

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Undrlyg&gt; Underlying<br>        &lt;OrgnlPmtInfAndCxl&gt; OriginalPaymentInformationAndCancellation<br>                &lt;CxlRsnInf&gt; CancellationReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | OTHR |
| Nome | Cancelamento por outros motivos |
| Descrição | Cancelamento de agendamento solicitado pelo participante do usuário pagador ou pelo participante do usuário recebedor, decorrente de outros motivos |
| Comentários |  |
| Fonte de referência |  |

### Linha 8 · SLBD

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Undrlyg&gt; Underlying<br>        &lt;OrgnlPmtInfAndCxl&gt; OriginalPaymentInformationAndCancellation<br>                &lt;CxlRsnInf&gt; CancellationReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | SLBD |
| Nome | Solicitado pelo usuário pagador. |
| Descrição | Cancelamento de agendamento solicitado pelo usuário pagador |
| Comentários |  |
| Fonte de referência |  |

### Linha 9 · SLCR

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Undrlyg&gt; Underlying<br>        &lt;OrgnlPmtInfAndCxl&gt; OriginalPaymentInformationAndCancellation<br>                &lt;CxlRsnInf&gt; CancellationReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | SLCR |
| Nome | Solicitado pelo usuário recebedor. |
| Descrição | Cancelamento de agendamento solicitado pelo usuário recebedor |
| Comentários |  |
| Fonte de referência |  |

### Linha 10 · DHIP

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Undrlyg&gt; Underlying<br>        &lt;OrgnlPmtInfAndCxl&gt; OriginalPaymentInformationAndCancellation<br>                &lt;TxInf&gt; TransactionInformation<br>                                &lt;SplmtryData&gt; <br>                                                                &lt;Envlp&gt; <br>                                                                                                                                &lt;CxlPrcgDtls&gt; <br>                                                                                                                                                                                                                                                                &lt;CxlPrcgTp&gt; CancellationProcessingType |
| Código | DHIP |
| Nome | Cancelamento informado pelo participante do usuário pagador |
| Descrição | Data-hora do cancelamento informada pelo participante do usuário pagador. |
| Comentários |  |
| Fonte de referência | CancellationProcessingTypeCodeCamt055 |

### Linha 11 · DHSR

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Undrlyg&gt; Underlying<br>        &lt;OrgnlPmtInfAndCxl&gt; OriginalPaymentInformationAndCancellation<br>                &lt;TxInf&gt; TransactionInformation<br>                                &lt;SplmtryData&gt; <br>                                                                &lt;Envlp&gt; <br>                                                                                                                                &lt;CxlPrcgDtls&gt; <br>                                                                                                                                                                                                                                                                &lt;CxlPrcgTp&gt; CancellationProcessingType |
| Código | DHSR |
| Nome | Solicitação do cancelamento pelo participante do usuário recebedor |
| Descrição | Data-hora da solicitação do cancelamento pelo participante do usuário recebedor. |
| Comentários |  |
| Fonte de referência |  |

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | camt.055&#95;PSP&#95;Pagador&#95;Cancela&#95;Agendamento.xml |
| 3 | camt.055&#95;PSP&#95;Recebedor&#95;Solicita&#95;Cancelamento.xml |
| 4 | camt.055&#95;SOLIC&#95;PAGADOR&#95;msg.xml |
| 5 | camt.055&#95;SOLIC&#95;RECEBEDOR&#95;msg.xml |
