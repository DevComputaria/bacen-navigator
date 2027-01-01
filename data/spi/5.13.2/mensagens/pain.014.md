# pain.014 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/PAIN014.xlsx) · [YAML](pain.014.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `pain.014.001.10`

[XSD SPI 2.4](../xsd/pain.014.spi.2.4.xsd)

## pain.014

### Linha 2 · &lt;CdtrPmtActvtnReqStsRpt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;CdtrPmtActvtnReqStsRpt&gt; |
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
| Definição | Common characteristics for all individual transactions included in the message. |
| Comentários |  |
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
| Definição | Point to point reference, as assigned by the instructing party, and sent to the next party in the chain to unambiguously identify the message.<br><br>Usage: The instructing party has to make sure that MessageIdentification is unique per instructed party for a pre-agreed period. |
| Comentários | Identificação única de cada mensagem enviada |
| Regra para o Brasil | Deve ser preenchido no formato padrão Mxxxxxxxxkkkkkkkkkkkkkkkkkkkkkkk (32 caracteres). Considerando que:<br>- M : fixo (1 caractere); <br>- xxxxxxxx : ISPB do emissor da mensagem  (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br>- kkkkkkkkkkkkkkkkkkkkkkk : 23 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9&#93;{23};<br>O &lt;MsgId&gt; gerado por qualquer participante deve ser único, não podendo ser repetido em outra mensagem. |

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
| Comentários | Data e hora de criação da mensagem pelo participante durante o processo de emissão ao SPI, ou a data e hora de criação da mensagem pelo SPI durante o processo de emissão ao participante. |
| Regra para o Brasil | Deve ser preenchido no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z'). |

### Linha 6 · InitiatingParty &lt;InitgPty&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | InitiatingParty &lt;InitgPty&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Party initiating the creditor payment activation request. This can either be the creditor himself or the party that initiates the request on behalf of the creditor. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 7 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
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

### Linha 8 · OrganisationIdentification &lt;OrgId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | OrganisationIdentification &lt;OrgId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique and unambiguous way to identify an organisation. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 9 · Other &lt;Othr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Other &lt;Othr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique identification of an organisation, as assigned by an institution, using an identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 10 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | iniciadorDoAgendamento |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 14 caracteres numéricos |
| Definição | Identification assigned by an institution. |
| Comentários | Conjunto de elementos usado para informar quem é o iniciador do agendamento. |
| Regra para o Brasil | Campo obrigatório pela ISO 20022, mas sem utilidade nas instruções de pagamento referente à cobrança recorrente. Deve ser preenchido com '00000000000000' (14 zeros, sem pontos ou traços). |

### Linha 11 · OriginalGroupInformationAndStatus &lt;OrgnlGrpInfAndSts&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | OriginalGroupInformationAndStatus &lt;OrgnlGrpInfAndSts&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Original group information concerning the group of transactions, to which the status report message refers to. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 12 · OriginalMessageIdentification &lt;OrgnlMsgId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | OriginalMessageIdentification &lt;OrgnlMsgId&gt; |
| Nome no Brasil | idMensagemOriginal |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Point to point reference, as assigned by the original instructing party, to unambiguously identify the original message. |
| Comentários | Identificação da mensagem original. |
| Regra para o Brasil | O campo deve ser preenchido com o número fixo '0000000000000000000000000000000' (32 zeros, sem pontos ou traços). |

### Linha 13 · OriginalMessageNameIdentification &lt;OrgnlMsgNmId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | OriginalMessageNameIdentification &lt;OrgnlMsgNmId&gt; |
| Nome no Brasil | tipoMensagemOriginal |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Specifies the original message name identifier to which the message refers. |
| Comentários | Tipo de mensagem original. |
| Regra para o Brasil | O campo deve ser preenchido com o número fixo '00000000' (8 zeros, sem pontos ou traços). |

### Linha 14 · OriginalPaymentInformationAndStatus &lt;OrgnlPmtInfAndSts&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | OriginalPaymentInformationAndStatus &lt;OrgnlPmtInfAndSts&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..&#42;&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Information concerning the original payment information, to which the status report message refers. |
| Comentários |  |
| Regra para o Brasil | Para tipoPrioridadePagamento igual a PAGAGD: &#91;1..100&#93;. |

### Linha 15 · OriginalPaymentInformationIdentification &lt;OrgnlPmtInfId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | OriginalPaymentInformationIdentification &lt;OrgnlPmtInfId&gt; |
| Nome no Brasil | idConciliacaoRecebedorOriginal |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 35 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by the original sending party, to unambiguously identify the original payment information group. |
| Comentários | Identificação única da transação original. |
| Regra para o Brasil | O campo deve ser preenchido com o &lt;PmtInfId&gt; da pain.013 original. |

### Linha 16 · TransactionInformationAndStatus &lt;TxInfAndSts&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | TransactionInformationAndStatus &lt;TxInfAndSts&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides information on the original transactions to which the status report message refers. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 17 · OriginalEndToEndIdentification &lt;OrgnlEndToEndId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | OriginalEndToEndIdentification &lt;OrgnlEndToEndId&gt; |
| Nome no Brasil | idFimAFimOriginal |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by the original initiating party, to unambiguously identify the original transaction. |
| Comentários | Identificação única do evento. Esse número é usado em toda a cadeia de mensagens de uma instrução de pagamento. |
| Regra para o Brasil | Deve ser prenchido com o &lt;EndToEndId&gt; da pain.013 original. |

### Linha 18 · TransactionStatus &lt;TxSts&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | TransactionStatus &lt;TxSts&gt; |
| Nome no Brasil | situacaoDoAgendamento |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Specifies the status of a transaction, as published in an external payment transaction status code list. |
| Comentários | Especifica o status do agendamento do pagamento recorrente em um formato codificado. |
| Regra para o Brasil | Deve ser preenchido com uma das opções estabelecidas na tabela de domínios. |

### Linha 19 · StatusReasonInformation &lt;StsRsnInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | StatusReasonInformation &lt;StsRsnInf&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides detailed information on the status reason. |
| Comentários |  |
| Regra para o Brasil | Regra de prenchimento:<br>1) Se situacaoDoAgendamento for igual a 'ACSP',  o bloco de elementos StatusReasonInformation &lt;StsRsnInf&gt; não deve ser preenchido; <br>2) Se situacaoDoAgendamento for igual a 'RJCT',  o bloco de elementos StatusReasonInformation &lt;StsRsnInf&gt; dever ser preenchido. |

### Linha 20 · Reason &lt;Rsn&gt;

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

### Linha 21 · Proprietary &lt;Prtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Proprietary &lt;Prtry&gt; |
| Nome no Brasil | codigoDeErro |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Reason for the status, in a proprietary form. |
| Comentários | Conjunto de elementos que fornece informações detalhadas sobre o motivo do status, caso o status não seja positivo. |
| Regra para o Brasil | Deve ser preenchido com os códigos de erros estabelecidas na tabela de domínios. |

### Linha 22 · DebtorDecisionDateTime &lt;DbtrDcsnDtTm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | DebtorDecisionDateTime &lt;DbtrDcsnDtTm&gt; |
| Nome no Brasil | dataHoraAceitacaoOuRejeicaoDoAgendamento |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | DateTime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição | Date and time on when the debtor has accepted or rejected the request. |
| Comentários | Data e o horário da aceitação ou rejeição da instrução do pagamento referente à cobrança recorrente. |
| Regra para o Brasil | Campo obrigatório. <br>Deve ser preenchido com:<br><br>- A data e o horário da aceitação da instrução do pagamento referente à cobrança recorrente; ou<br>- A data e o horário da rejeição da instrução do pagamento referente à cobrança recorrente.<br><br>Formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z'). |

### Linha 23 · OriginalTransactionReference &lt;OrgnlTxRef&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | OriginalTransactionReference &lt;OrgnlTxRef&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Key elements used to identify the original transaction that is being referred to. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 24 · CreditorAgent &lt;CdtrAgt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | CreditorAgent &lt;CdtrAgt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Financial institution servicing an account for the creditor. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 25 · FinancialInstitutionIdentification &lt;FinInstnId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | FinancialInstitutionIdentification &lt;FinInstnId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique and unambiguous identification of a financial institution, as assigned under an internationally recognised or proprietary identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 26 · ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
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

### Linha 27 · MemberIdentification &lt;MmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | MemberIdentification &lt;MmbId&gt; |
| Nome no Brasil | participanteDoUsuarioRecebedor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Identification of a member of a clearing system. |
| Comentários | Conjunto de elementos usado para identificar o participante do usuário recebedor - participante no qual o usuário recebedor detém a conta transacional . Caso o participante do usuário recebedor seja participante indireto do SPI, a busca da identificação do seu liquidante no SPI será realizada por procedimento interno do SPI. |
| Regra para o Brasil | Deve ser preenchido com o ISPB do participante direto ou indireto do SPI, conforme o caso, no qual o usuário recebedor detém a conta transacional. <br><br>O campo &lt;CdtrAgt&gt; da pacs.008 deve conter o mesmo ISPB do participante do usuário recebedor da pain.013 que originou a ordem de pagamento referente à cobrança recorrente. |

### Linha 28 · Creditor &lt;Cdtr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Creditor &lt;Cdtr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Party to which an amount of money is due. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 29 · Identification &lt;Id&gt;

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

### Linha 30 · PrivateIdentification &lt;PrvtId&gt;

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

### Linha 31 · Other &lt;Othr&gt;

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

### Linha 32 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 8.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | cpfCnpjUsuarioRecebedor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 11 caracteres numéricos para CPF ou 14 caracteres alfanuméricos para CNPJ |
| Definição | Unique and unambiguous identification of a person. |
| Comentários | Identificação única do usuário recebedor. |
| Regra para o Brasil | Deve ser preenchido com CPF ou CNPJ do usuário recebedor. O CPF será utilizado com 11 dígitos e o CNPJ com 14 caracteres (ambos com dígitos verificadores). Deve ser informado sem pontos ou traços. <br><br>O campo &lt;Cdtr&gt; da pacs.008 deve conter o mesmo CPF ou CNPJ do usuário recebedor da pain.013 que originou a ordem de pagamento referente à cobrança recorrente. |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

### Linha 3 · ACSP

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;TxSts&gt; TransactionStatus |
| Código | ACSP |
| Nome | AcceptedSettlementInProcess |
| Descrição | All preceding checks such as technical validation and customer profile were successful and therefore the payment instruction has been accepted for execution. |
| Comentários | Instrução de pagamento aceita após as validações realizadas pelo participante do usuário pagador. |
| Fonte de referência | ExternalPaymentTransactionStatus1Code2 |

### Linha 4 · RJCT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;TxSts&gt; TransactionStatus |
| Código | RJCT |
| Nome | Rejected |
| Descrição | Payment instruction has been rejected. |
| Comentários | Instrução de pagamento rejeitada pelo participante do usuário pagador. |
| Fonte de referência |  |

### Linha 5 · AB10

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;StsRsnInf&gt; StatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | AB10 |
| Nome | ErrorInstructedAgent |
| Descrição | Transação interrompida devido a erro no participante do usuário pagador. |
| Comentários | Participante que preenche o Erro/Campo:  participante do usuário pagador |
| Fonte de referência | CodigoDeErroPain014Code |

### Linha 6 · AC05

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;StsRsnInf&gt; StatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | AC05 |
| Nome | ClosedDebtorAccountNumber |
| Descrição | Conta transacional do usuário pagador encerrada. |
| Comentários | Participante que preenche o Erro/Campo:  participante do usuário pagador |
| Fonte de referência |  |

### Linha 7 · AC06

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;StsRsnInf&gt; StatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | AC06 |
| Nome | BlockedAccount |
| Descrição | Conta transacional do usuário pagador encontra-se bloqueada. |
| Comentários | Participante que preenche o Erro/Campo:  participante do usuário pagador |
| Fonte de referência |  |

### Linha 8 · AM02

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;StsRsnInf&gt; StatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | AM02 |
| Nome | NotAllowedAmount |
| Descrição | Valor da cobrança ultrapassa o valor máximo estabelecido pelo usuário pagador. |
| Comentários | Participante que preenche o Erro/Campo:  participante do usuário pagador |
| Fonte de referência |  |

### Linha 9 · AM09

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;StsRsnInf&gt; StatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | AM09 |
| Nome | WrongAmount |
| Descrição | Valor da cobrança não corresponde ao valor estabelecido na recorrência. |
| Comentários | Participante que preenche o Erro/Campo:  participante do usuário pagador |
| Fonte de referência |  |

### Linha 10 · CRNC

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;StsRsnInf&gt; StatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | CRNC |
| Nome | CreditorIdentifierNotCorrespond |
| Descrição | CNPJ do usuário recebedor informado na pain.013 não corresponde com o dado de identificação contida na recorrência. |
| Comentários | Participante que preenche o Erro/Campo:   participante do usuário pagador |
| Fonte de referência |  |

### Linha 11 · DENC

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;StsRsnInf&gt; StatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | DENC |
| Nome | DebtorIdentifierNotCorrespond |
| Descrição | CPF/CNPJ do usuário pagador não corresponde ao dado contido na recorrência/autorização. |
| Comentários | Participante que preenche o Erro/Campo:  participante do usuário pagador |
| Fonte de referência |  |

### Linha 12 · DTED

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;StsRsnInf&gt; StatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | DTED |
| Nome | InvalidExpiryDate |
| Descrição | Divergência entre a data de vencimento informada e a periodicidade da recorrência e/ou as regras do produto. |
| Comentários | Participante que preenche o Erro/Campo:  participante do usuário pagador |
| Fonte de referência |  |

### Linha 13 · DTNT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;StsRsnInf&gt; StatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | DTNT |
| Nome | Novas tentativas de agendamento em desacordo com o limite de dias definido na regra de negócio |
| Descrição | Novas tentativas de agendamento pós vencimento em desacordo com o limite de dias definido na regra de negócio (a partir de D+8, considerando D0, a data do vencimento). |
| Comentários | Participante que preenche o Erro/Campo:  participante do usuário pagador |
| Fonte de referência |  |

### Linha 14 · FCD1

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;StsRsnInf&gt; StatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | FCD1 |
| Nome | FailureToComplyBusinessRuleDeadline1 |
| Descrição | Pain.013  recebida com mais de 10 dias de antecedência da data prevista para a liquidação,  em descumprimento às regras do negócio. |
| Comentários | Participante que preenche o Erro/Campo:   participante do usuário pagador |
| Fonte de referência |  |

### Linha 15 · FCD2

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;StsRsnInf&gt; StatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | FCD2 |
| Nome | FailureToComplyBusinessRuleDeadline2 |
| Descrição | Pain.013  recebida com menos de 2 dias de antecedência da data prevista para a liquidação,  em descumprimento às regras do negócio. |
| Comentários | Participante que preenche o Erro/Campo:   participante do usuário pagador |
| Fonte de referência |  |

### Linha 16 · GRER

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;StsRsnInf&gt; StatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | GRER |
| Nome | GenericReasonErrorCode |
| Descrição | Motivo do erro genérico/diverso, utilizado apenas quando não houver outro domínio aplicável. |
| Comentários | Participante que preenche o Erro/Campo:   participante do usuário pagador |
| Fonte de referência |  |

### Linha 17 · IRNT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;StsRsnInf&gt; StatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | IRNT |
| Nome | Cobrança recorrente não permite novas tentativas de agendamento |
| Descrição | Cobrança recorrente não permite novas tentativas de agendamento pós vencimento (idRecorrencia com característica que não permite novas tentativas). |
| Comentários | Participante que preenche o Erro/Campo:  participante do usuário pagador |
| Fonte de referência |  |

### Linha 18 · MIDI

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;StsRsnInf&gt; StatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | MIDI |
| Nome | MandateIdIncorrect |
| Descrição | idRecorrencia inexistente ou incorreto. |
| Comentários | Participante que preenche o Erro/Campo:  participante do usuário pagador |
| Fonte de referência |  |

### Linha 19 · MSUC

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;StsRsnInf&gt; StatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | MSUC |
| Nome | UnconfirmedMandateStatus |
| Descrição | statusRecorrencia diferente de "CFDB" (confirmado pelo usuário pagador). |
| Comentários | Participante que preenche o Erro/Campo:  participante do usuário pagador |
| Fonte de referência |  |

### Linha 20 · NIEC

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;StsRsnInf&gt; StatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | NIEC |
| Nome | Nova instrução de pagamento inválida, ordem de pagamento referente à instrução anterior ainda pendente de envio ao SPI. |
| Descrição | Nova instrução de pagamento inválida pois a mesma cobrança já possui ordem de pagamento agendada ainda pendente de envio ao SPI para liquidação. |
| Comentários | Participante que preenche o Erro/Campo:  participante do usuário pagador |
| Fonte de referência |  |

### Linha 21 · NIPA

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;StsRsnInf&gt; StatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | NIPA |
| Nome | Nova instrução de pagamento inválida, pagamento já foi efetivado. |
| Descrição | Nova instrução de pagamento inválida, pagamento já foi efetivado. |
| Comentários | Participante que preenche o Erro/Campo:  participante do usuário pagador |
| Fonte de referência |  |

### Linha 22 · NITX

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;StsRsnInf&gt; StatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | NITX |
| Nome | Nova instrução de pagamento não corresponde a uma cobrança recorrente gerada anteriormente. |
| Descrição | Nova instrução de pagamento não corresponde a uma cobrança recorrente gerada anteriormente (IdConciliacaoDoRecebedor diferentes). Utilizada somente para as finalidades de agendamento 'NTAG' e 'RIFL'. |
| Comentários | Participante que preenche o Erro/Campo:  participante do usuário pagador |
| Fonte de referência |  |

### Linha 23 · QUNT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;StsRsnInf&gt; StatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | QUNT |
| Nome | Quantidade de novas tentativas de agendamento excede o limite definido pela regra de negócio |
| Descrição | Quantidade de novas tentativas de agendamento pós vencimento excede o limite definido pela regra de negócio (mais de 3 tentativas em intervalo de 7 dias após o vencimento, considerando D0, a data do vencimento). |
| Comentários | Participante que preenche o Erro/Campo:  participante do usuário pagador |
| Fonte de referência |  |

### Linha 24 · UDEI

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;OrgnlPmtInfAndSts&gt; OriginalPaymentInformationAndStatus<br>        &lt;TxInfAndSts&gt; TransactionInformationAndStatus<br>                &lt;StsRsnInf&gt; StatusReasonInformation<br>                                &lt;Rsn&gt; Reason<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | UDEI |
| Nome | UltimateDebtorIdentifierIncorrect |
| Descrição | CPF/CNPJ do devedor incorreto. |
| Comentários | Participante que preenche o Erro/Campo:  participante do usuário pagador |
| Fonte de referência |  |

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | pain.014&#95;Erro&#95;msg.xml |
| 3 | pain.014&#95;Sucesso&#95;msg.xml |
