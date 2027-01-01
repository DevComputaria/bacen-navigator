# pain.013 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/PAIN013.xlsx) · [YAML](pain.013.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `pain.013.001.10`

[XSD SPI 2.2](../xsd/pain.013.spi.2.2.xsd)

## pain.013

### Linha 2 · &lt;CdtrPmtActvtnReq&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;CdtrPmtActvtnReq&gt; |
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
| Definição | Definition: Point to point reference, as assigned by the instructing party, and sent to the next party in the chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure that MessageIdentification is unique per instructed party for a pre-agreed period. |
| Comentários | Identificação única de cada mensagem enviada |
| Regra para o Brasil | Deve ser preenchido no formato padrão Mxxxxxxxxkkkkkkkkkkkkkkkkkkkkkkk (32 caracteres). Considerando que:<br>- M: fixo (1 caractere); <br>- xxxxxxxx: ISPB do emissor da mensagem  (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br>- kkkkkkkkkkkkkkkkkkkkkkk: 23 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9&#93;{23};<br>O &lt;MsgId&gt; gerado por qualquer participante deve ser único, não podendo ser repetido em outra mensagem. |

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

### Linha 6 · NumberOfTransactions &lt;NbOfTxs&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | NumberOfTransactions &lt;NbOfTxs&gt; |
| Nome no Brasil | quantidadeTransacoes |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Numeric |
| Tamanho no Brasil | Máximo 15 caracteres numéricos |
| Definição | Number of individual transactions contained in the message. |
| Comentários | Quantidade de instruções de cobrança recorrente incluídas na mensagem. |
| Regra para o Brasil | Deve ser preenchido com o valor igual ou maior que "1"  (NbOfTxs &gt;=1).   O número máximo permitido para tipoPrioridadePagamento igual a PAGAGD: 500. |

### Linha 7 · InitiatingParty &lt;InitgPty&gt;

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

### Linha 8 · Identification &lt;Id&gt;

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

### Linha 9 · OrganisationIdentification &lt;OrgId&gt;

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

### Linha 10 · Other &lt;Othr&gt;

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

### Linha 11 · Identification &lt;Id&gt;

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
| Definição | Party initiating the creditor payment activation request. This can either be the creditor himself. |
| Comentários | Conjunto de elementos usado para informar quem é o iniciador do agendamento. |
| Regra para o Brasil | Campo obrigatório pela ISO 20022, mas sem utilidade nas instruções de pagamento referente à cobrança recorrente. Deve ser preenchido com '00000000000000' (14 zeros, sem pontos ou traços). <br><br>O campo &lt;InitgPty&gt; da pacs.008 não deve ser preenchimento com esta informação. |

### Linha 12 · PaymentInformation &lt;PmtInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | PaymentInformation &lt;PmtInf&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;1..&#42;&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Set of characteristics that applies to the debit side of the payment transactions included in the creditor payment initiation. |
| Comentários |  |
| Regra para o Brasil | &#91;1..500&#93;. |

### Linha 13 · PaymentInformationIdentification &lt;PmtInfId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | PaymentInformationIdentification &lt;PmtInfId&gt; |
| Nome no Brasil | idConciliacaoRecebedor |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 35 caracteres alfanuméricos |
| Definição | Reference assigned by a sending party to unambiguously identify the payment information block within the message. |
| Comentários | Identificação única da transação. |
| Regra para o Brasil | Campo obrigatório. Deve conter entre 26 e 35 caracteres alfanuméricos (&#91;a-z&#124;A-Z&#124;0-9&#93;). <br><br>O campo &lt;TxId&gt; da pacs.008 deve ser igual ao identificador &lt;PmtInfId&gt; da pain.013 que originou a ordem de pagamento referente à cobrança recorrente. |

### Linha 14 · PaymentMethod &lt;PmtMtd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | PaymentMethod &lt;PmtMtd&gt; |
| Nome no Brasil | metodoDePagamento |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 3 caracteres alfanuméricos |
| Definição | Specifies the means of payment that will be used to move the amount of money. |
| Comentários | Método de pagamento. |
| Regra para o Brasil | Deve ser preenchido com o código 'TRF' estabelecido na tabela de domínios para o método de pagamento. |

### Linha 15 · RequestedExecutionDate &lt;ReqdExctnDt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | RequestedExecutionDate &lt;ReqdExctnDt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Date at which the initiating party requests the clearing agent to process the payment. If payment by cheque, the date when the cheque must be generated by the bank. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 16 · DateTime &lt;DtTm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | DateTime &lt;DtTm&gt; |
| Nome no Brasil | dataHoraRecebimentoPeloParticipanteDoUsuarioRecebedor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | DateTime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição | Specified date and time. |
| Comentários | Data e horário em que o participante do usuário recebedor recebe do usuário recebedor as informações da cobrança recorrente. |
| Regra para o Brasil | Campo opcional. Se a finalidadeDeAgendamento for igual a 'AGND', será obrigatório seu preenchimento com a data e horário em que o participante do usuário recebedor recebe do usuário recebedor as informações da cobrança recorrente, no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z'). Caso contrário, se a finalidadeDeAgendamento for igual a 'NTAG' ou 'RIFL', este campo não deverá ser preenchido. |

### Linha 17 · ExpiryDate &lt;XpryDt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | ExpiryDate &lt;XpryDt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Date by which the debtor must have accepted or rejected the request. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 18 · Date &lt;Dt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Date &lt;Dt&gt; |
| Nome no Brasil | dataDeVencimento |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Date |
| Tamanho no Brasil | YYYY-MM-DD |
| Definição | Specified date. |
| Comentários | Data de vencimento da cobrança recorrente informada pelo usuário recebedor. |
| Regra para o Brasil | Deve ser preenchido com a data de vencimento da cobrança recorrente, no formato padrão YYYY-MM-DD.<br><br>Para a definição da respectiva data deve ser considerado o Horário de Brasília (BRT). |

### Linha 19 · Debtor &lt;Dbtr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | Debtor &lt;Dbtr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Party that owes an amount of money to the (ultimate) creditor. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 20 · Identification &lt;Id&gt;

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

### Linha 21 · PrivateIdentification &lt;PrvtId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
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

### Linha 22 · Other &lt;Othr&gt;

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
| Definição | Unique identification of a person, as assigned by an institution, using an identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 23 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | cpfCnpjUsuarioPagador |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 11 caracteres numéricos para CPF ou 14 caracteres alfanuméricos para CNPJ |
| Definição | Unique and unambiguous identification of a person. |
| Comentários | Identificação única do usuário pagador. |
| Regra para o Brasil | Deve ser preenchido com CPF ou CNPJ do usuário pagador.O CPF será utilizado com 11 dígitos e o CNPJ com 14 caracteres (ambos com dígitos verificadores). Deve ser informado sem pontos ou traços. <br><br>O campo &lt;Dbtr&gt; da pacs.008 deve conter o mesmo CPF ou CNPJ do usuário pagador da pain.013 que originou a ordem de pagamento referente à cobrança recorrente. |

### Linha 24 · DebtorAgent &lt;DbtrAgt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | DebtorAgent &lt;DbtrAgt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Financial institution servicing an account for the debtor. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 25 · FinancialInstitutionIdentification &lt;FinInstnId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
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
| Nível | 4.0 |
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
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | MemberIdentification &lt;MmbId&gt; |
| Nome no Brasil | participanteDoUsuarioPagador |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Identification of a member of a clearing system. |
| Comentários | Conjunto de elementos usado para identificar o participante do usuário pagador - participante no qual o usuário pagador detém a conta transacional. Caso o participante do usuário pagador seja participante indireto do SPI, a busca da identificação do seu liquidante no SPI será realizada por procedimento interno do SPI. |
| Regra para o Brasil | Deve ser preenchido com o ISPB do participante direto ou indireto do SPI, conforme o caso, no qual o usuário pagador detém a conta transacional. <br><br>O campo &lt;DbtrAgt&gt; da pacs.008 deve conter o mesmo ISPB do participante do usuário pagador da pain.013 que originou a ordem de pagamento referente à cobrança recorrente. |

### Linha 28 · UltimateDebtor &lt;UltmtDbtr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | UltimateDebtor &lt;UltmtDbtr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Ultimate party that owes an amount of money to the (ultimate) creditor. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 29 · Name &lt;Nm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Name &lt;Nm&gt; |
| Nome no Brasil | nomeDevedor |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 140 caracteres alfanuméricos |
| Definição | Name by which a party is known and which is usually used to identify that party. |
| Comentários | Nome/razão social ou nome fantasia do devedor, registrados na forma da legislação em vigor. |
| Regra para o Brasil | Campo opcional. Caso o devedor seja diferente do usuário pagador, seu preenchimento é obrigatório. Caso contrário, não deve ser preenchido. |

### Linha 30 · Identification &lt;Id&gt;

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

### Linha 31 · PrivateIdentification &lt;PrvtId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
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

### Linha 32 · Other &lt;Othr&gt;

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
| Definição | Unique identification of a person, as assigned by an institution, using an identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 33 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | cpfCnpjDevedor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 11 caracteres numéricos para CPF ou 14 caracteres alfanuméricos para CNPJ |
| Definição | Unique and unambiguous identification of a person. |
| Comentários | Identificação única do devedor. |
| Regra para o Brasil | Campo opcional. Caso o devedor seja diferente do usuário pagador, seu preenchimento é obrigatório. Caso contrário, não deve ser preenchido. Deve ser preenchido com CPF ou CNPJ do devedor. O CPF será utilizado com 11 dígitos e o CNPJ com 14 caracteres (ambos com dígitos verificadores). |

### Linha 34 · CreditTransferTransaction &lt;CdtTrfTx&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | CreditTransferTransaction &lt;CdtTrfTx&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Payment processes required to transfer cash from the debtor to the creditor. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 35 · PaymentIdentification &lt;PmtId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | PaymentIdentification &lt;PmtId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Set of elements used to reference a payment instruction. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 36 · EndToEndIdentification &lt;EndToEndId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | EndToEndIdentification &lt;EndToEndId&gt; |
| Nome no Brasil | idFimAFim |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by the initiating party, to unambiguously identify the transaction. This identification is passed on, unchanged, throughout the entire end-to-end chain. |
| Comentários | Identificação única do evento. Esse número é usado em toda a cadeia de mensagens de uma instrução de pagamento. |
| Regra para o Brasil | Deve ser preenchido no formato padrão ExxxxxxxxyyyyMMddHHmmkkkkkkkkkkk (32 caracteres; case sensitive, isso é, diferencia letras maiúsculas e minúsculas), sendo:<br> - E:  fixo (1 caractere); <br> - xxxxxxxx:  identificação do agente que gerou o &lt;EndToEndId&gt;, podendo ser: o ISPB do participante direto recebedor ou o ISPB do participante indireto recebedor  (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br>- yyyyMMddHHmm:  data, hora e minuto (12 caracteres), seguindo o horário UTC, do momento previsto para o envio da ordem de pagamento referente à cobrança recorrente ao SPI. Aceita-se o preenchimento, pelo agente que gerou o &lt;EndToEndId&gt;, com uma tolerância máxima de 12 horas, para o futuro e para o passado, em relação ao horário efetivo de processamento da ordem de pagamento pelo SPI no momento da liquidação; <br>- kkkkkkkkkkk:  sequencial criado pelo agente que gerou o &lt;EndToEndId&gt;  (11 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9&#93;). Deve ser único dentro de cada yyyyMMddHHmm.<br>                               <br>O &lt;EndToEndId&gt; deve ser gerado pelo participante direto recebedor ou pelo participante indireto recebedor . Ele deve ser único, não podendo ser repetido em qualquer outra operação enviada ao SPI.<br><br>No caso do Pix automático, o participante recebedor deverá, no que tange a composição do &lt;EndToEndId&gt; utilizar a data para qual o Pix está sendo agendado e horário fixo 15H:00 UTC, que dará para o participante pagador a janela de efetivação de 00:00 e 23:59 do horário de Brasília.<br><br>O campo &lt;EndToEndId&gt; da pacs.008 deve conter o mesmo idFimAFim da pain.013 que originou a ordem de pagamento referente à cobrança recorrente. |

### Linha 37 · PaymentTypeInformation &lt;PmtTpInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | PaymentTypeInformation &lt;PmtTpInf&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Set of elements used to further specify the type of transaction. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 38 · InstructionPriority &lt;InstrPrty&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | InstructionPriority &lt;InstrPrty&gt; |
| Nome no Brasil | prioridadePagamento |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Indicator of the urgency or order of importance that the instructing party would like the instructed party to apply to the processing of the instruction. |
| Comentários | Conjunto de elementos usado para indicar a liquidação prioritária ou não prioritária. |
| Regra para o Brasil | Campo obrigatório. Deve ser preenchido com o código 'NORM' estabelecido na tabela de domínios para a PrioridadePagamento. <br><br>O campo &lt;InstrPrty&gt; da pacs.008 deve conter o mesmo código 'NORM' da pain.013 que originou a ordem de pagamento referente à cobrança recorrente. |

### Linha 39 · ServiceLevel &lt;SvcLvl&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | ServiceLevel &lt;SvcLvl&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Agreement under which or rules under which the transaction should be processed. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 40 · Proprietary &lt;Prtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Proprietary &lt;Prtry&gt; |
| Nome no Brasil | tipoPrioridadePagamento |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 6 caracteres alfanuméricos |
| Definição | Specifies a pre-agreed service or level of service between the parties, as a proprietary code. |
| Comentários | Conjunto de elementos usado para especificar o tipo de transação prioritária ou não prioritária. |
| Regra para o Brasil | Campo obrigatório. Deve ser preenchido com o código 'PAGAGD' estabelecido na tabela de domínios proprietários para o tipo PrioridadePagamento. <br><br>O campo &lt;SvcLvl&gt; da pacs.008 deve conter o mesmo código 'PAGAGD' da pain.013 que originou a ordem de pagamento referente à cobrança recorrente. |

### Linha 41 · LocalInstrument &lt;LclInstrm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | LocalInstrument &lt;LclInstrm&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | User community specific instrument. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 42 · Proprietary &lt;Prtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Proprietary &lt;Prtry&gt; |
| Nome no Brasil | formaDeIniciacao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Specifies the local instrument, as a proprietary code. |
| Comentários | Especifica a forma de iniciação do pagamento. |
| Regra para o Brasil | Deve ser preenchido com o código 'AUTO' estabelecido na tabela de domínios proprietários para a forma de iniciação do pagamento.  <br><br>O campo &lt;MndtRltdInf&gt; da pacs.008 deve conter o mesmo código 'AUTO' da pain.013 que originou a ordem de pagamento referente à cobrança recorrente. |

### Linha 43 · Amount &lt;Amt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Amount &lt;Amt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Amount of money to be moved between the debtor and creditor, before deduction of charges, expressed in the currency as ordered by the initiating party. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 44 · InstructedAmount &lt;InstdAmt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | InstructedAmount &lt;InstdAmt&gt; |
| Nome no Brasil | valor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Amount |
| Tamanho no Brasil | · Moeda: 3 caracteres  alfanuméricos e;         · Valor:  Máximo 18 caracteres numéricos (2 casas decimais separados por ponto) |
| Definição | Amount of money to be moved between the debtor and creditor, before deduction of charges, expressed in the currency as ordered by the initiating party. |
| Comentários | Valor do pagamento recorrente |
| Regra para o Brasil | O atributo Ccy é obrigatório e preenchido com "BRL". <br><br>O campo &lt;IntrBkSttlmAmt&gt; da pacs.008 deve ser igual ao valor contido no &lt;InstdAmt&gt; da pain.013 que originou a ordem de pagamento referente à cobrança recorrente. |

### Linha 45 · ChargeBearer &lt;ChrgBr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | ChargeBearer &lt;ChrgBr&gt; |
| Nome no Brasil | participanteTarifado |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Specifies which party/parties will bear the charges associated with the processing of the payment transaction. |
| Comentários | Especifica qual parte / partes arcará com as cobranças associadas ao processamento da instrução de pagamento. |
| Regra para o Brasil | Campo obrigatório. Deve ser preenchido com a opção estabelecida na tabela de domínios. <br><br>O campo &lt;ChrgBr&gt; da pacs.008 deve conter o mesmo código 'SLEV' da pain.013 que originou a ordem de pagamento referente à cobrança recorrente. |

### Linha 46 · MandateRelatedInformation &lt;MndtRltdInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | MandateRelatedInformation &lt;MndtRltdInf&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides further details of the mandate signed between the creditor and the debtor. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 47 · MandateIdentification &lt;MndtId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | MandateIdentification &lt;MndtId&gt; |
| Nome no Brasil | idRecorrencia |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 29 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by the creditor, to unambiguously identify the mandate. |
| Comentários | Identificação única da recorrência. |
| Regra para o Brasil | Deve ser preenchido com o identificador &lt;MndtId&gt; da Pain.012 Original. |

### Linha 48 · CreditorAgent &lt;CdtrAgt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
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

### Linha 49 · FinancialInstitutionIdentification &lt;FinInstnId&gt;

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
| Definição | Unique and unambiguous identification of a financial institution, as assigned under an internationally recognised or proprietary identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 50 · ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt;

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

### Linha 51 · MemberIdentification &lt;MmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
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

### Linha 52 · Creditor &lt;Cdtr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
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

### Linha 53 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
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

### Linha 54 · PrivateIdentification &lt;PrvtId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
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

### Linha 55 · Other &lt;Othr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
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

### Linha 56 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | cpfCnpjUsuarioRecebedor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 14 caracteres alfanuméricos |
| Definição | Unique and unambiguous identification of a person. |
| Comentários | Identificação única do usuário recebedor - pessoa que está recebendo os recursos por meio da instrução de pagamento recorrente. |
| Regra para o Brasil | Deve ser preenchido com o CNPJ do usuário recebedor. O CNPJ com 14 caracteres (ambos com dígitos verificadores). Deve ser informado sem pontos ou traços. <br><br> O campo &lt;Cdtr&gt; da pacs.008 deve conter o mesmo CNPJ do usuário recebedor da pain.013 que originou a ordem de pagamento referente à cobrança recorrente. |

### Linha 57 · CreditorAccount &lt;CdtrAcct&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | CreditorAccount &lt;CdtrAcct&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unambiguous identification of the account of the creditor to which a credit entry will be posted as a result of the payment transaction. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 58 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique and unambiguous identification for the account between the account owner and the account servicer. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 59 · Other &lt;Othr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Other &lt;Othr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique identification of an account, as assigned by the account servicer, using an identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 60 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | contaUsuarioRecebedor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Numeric |
| Tamanho no Brasil | Máximo 20 caracteres numéricos |
| Definição | Identification assigned by an institution. |
| Comentários | Número da conta transacional do usuário recebedor. |
| Regra para o Brasil | Campo obrigatório. Deve ser preenchido com o número da conta do usuário recebedor, com dígito verificador (se este existir), se houver valor alfanumérico, este deve ser convertido para 0. <br><br>O campo &lt;CdtrAcct&gt; da pacs.008 deve conter o mesmo número da conta transacional do usuário recebedor da pain.013 que originou a ordem de pagamento referente à cobrança recorrente. |

### Linha 61 · Issuer &lt;Issr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Issuer &lt;Issr&gt; |
| Nome no Brasil | agenciaUsuarioRecebedor |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Numeric |
| Tamanho no Brasil | Máximo 4 caracteres numéricos |
| Definição | Entity that assigns the identification. |
| Comentários | Agência do usuário recebedor. |
| Regra para o Brasil | Campo opcional. Preenchido caso a conta transacional esteja associada a uma agência. Número da agência deve ser informado sem dígito verificador. <br><br>O campo &lt;Issr&gt; da pacs.008 deve conter a mesma agência do usuário recebedor da pain.013 que originou a ordem de pagamento referente à cobrança recorrente. |

### Linha 62 · Type &lt;Tp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Type &lt;Tp&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the nature, or use of the account. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 63 · Code &lt;Cd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Code &lt;Cd&gt; |
| Nome no Brasil | tipoContaUsuarioRecebedor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Account type, in a coded form. |
| Comentários | Conjunto de elementos que especifica o tipo de conta transacional do usuário recebedor. |
| Regra para o Brasil | Deve ser preenchido com uma das opções estabelecidas na tabela de domínios para o tipo de conta transacional. <br><br>O campo &lt;Tp&gt; da pacs.008 deve conter o mesmo código para o tipo de conta transacional da pain.013 que originou a ordem de pagamento referente à cobrança recorrente. |

### Linha 64 · Purpose &lt;Purp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Purpose &lt;Purp&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Underlying reason for the payment transaction. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 65 · Proprietary &lt;Prtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Proprietary &lt;Prtry&gt; |
| Nome no Brasil | finalidadeDoAgendamento |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Purpose, in a proprietary form. |
| Comentários | Conjunto de elementos usado para identificar que se trata de um agendamento original ou de uma nova tentativa. |
| Regra para o Brasil | Deve ser preenchido com uma das opções da Tabela de Domínios - Prop.<br><br>O campo &lt;Purp&gt; da pacs.008 não deve ser preenchimento com este domínio. |

### Linha 66 · Tax &lt;Tax&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Tax &lt;Tax&gt; |
| Nome no Brasil | tributo |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides details on the tax. |
| Comentários |  |
| Regra para o Brasil | Bloco opcional. Deve ser preenchido sempre que o usuário recebedor enviar informações no âmbito do Split Payment.<br><br>- Se o campo devedor (cpfCnpjDevedor) estiver preenchido, o preenchimento do bloco só será permitido caso esse campo seja Pessoa Jurídica (CNPJ 14 caracteres alfanuméricos), independentemente da natureza do usuário pagador.<br> - Se o campo devedor (cpfCnpjDevedor) não estiver preenchido, o preenchimento do bloco só será permitido se o campo usuário pagador (cpfCnpjUsuarioPagador) for Pessoa Jurídica (CNPJ 14 caracteres alfanuméricos). |

### Linha 67 · ReferenceNumber &lt;RefNb&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | ReferenceNumber &lt;RefNb&gt; |
| Nome no Brasil | docFiscal |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 50 caracteres alfanuméricos |
| Definição | Tax reference information that is specific to a taxing agency. |
| Comentários | Documento Fiscal vinculada (Nfe e NFSe ou agregador). |
| Regra para o Brasil | Campo Opcional. Deve conter um único identificador fiscal, referente à NFe, NFSe ou documento fiscal agregador, quando aplicável. O valor informado deve corresponder ao documento fiscal (chave de acesso) utilizado para apuração dos tributos IBS e CBS associados à transação. São permitidos, até 50 caracteres alfanuméricos (&#91;a-z&#124;A-Z&#124;0-9&#93;), sendo vedado o uso de caracteres especiais. |

### Linha 68 · Record &lt;Rcrd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Record &lt;Rcrd&gt; |
| Nome no Brasil | registro |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;2..4&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Record of tax details. |
| Comentários |  |
| Regra para o Brasil | Quando houver envio das informações de Split Payment, devem ser enviados Records (&lt;Rcrd&gt;) para cada tipo de tributo (IBS e CBS), conforme o seguinte:<br>- para cada tipo de tributo, deve existir um Record com Category (&lt;Ctgy&gt;) = 'INF' (obrigatório), destinado ao valor informado pelo usuário recebedor.<br>- adicionalmente, para cada tipo de tributo, poderá existir um Record com Category (&lt;Ctgy&gt;) = 'COR', que deve ser preenchido se houver valor corrigido retornado pela Plataforma Pública.<br><br>O somatório dos valores dos tributos (IBS e CBS) deve ser maior ou igual a zero e não pode exceder o valor do campo "valor" (&lt;InstdAmt&gt;). Para cada tipo de tributo, o valor considerado no somatório é:<br>- o valor informado no campo &lt;TtlAmt&gt; do Record de Ctgy='COR', quando existir; ou<br>- o valor informado no campo &lt;TtlAmt&gt; do Record de Ctgy='INF', caso não exista Record de Ctgy='COR' para o tipo de tributo considerado. |

### Linha 69 · Type &lt;Tp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Type &lt;Tp&gt; |
| Nome no Brasil | tipoTributo |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | High level code to identify the type of tax details. |
| Comentários | Tipo de tributo em um formato codificado. |
| Regra para o Brasil | Campo obrigatório.  Deve conter uma das opções estabelecidas na tabela de domínios para o tipo de tributo. |

### Linha 70 · Category &lt;Ctgy&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Category &lt;Ctgy&gt; |
| Nome no Brasil | categoriaTributo |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 3 caracteres alfanuméricos |
| Definição | Specifies the tax code as published by the tax authority. |
| Comentários | Especifica a categoria do tipo de tributo conforme a origem do valor em um formato codificado. |
| Regra para o Brasil | Campo obrigatório. Deve conter uma das opções estabelecidas na tabela de domínio para a categoria do tributo. |

### Linha 71 · TaxAmount &lt;TaxAmt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | TaxAmount &lt;TaxAmt&gt; |
| Nome no Brasil | valorTributo |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Set of elements used to provide information on the amount of the tax record. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 72 · TotalAmount &lt;TtlAmt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | TotalAmount &lt;TtlAmt&gt; |
| Nome no Brasil | valorDoTributo |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Amount |
| Tamanho no Brasil | · Moeda: 3 caracteres  alfanuméricos e; · Valor:  Máximo 18 caracteres numéricos (2 casas decimais separados por ponto) |
| Definição | Total amount that is the result of the calculation of the tax for the record. |
| Comentários | Valor do tributo. |
| Regra para o Brasil | Campo obrigatório e preenchido com 'BRL'. Deve ser maior ou igual a zero e não pode exceder o valor do campo (&lt;InstdAmt&gt;). |

### Linha 73 · RemittanceInformation &lt;RmtInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | RemittanceInformation &lt;RmtInf&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Information supplied to enable the matching of an entry with the items that the transfer is intended to settle, such as commercial invoices in an accounts' receivable system. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 74 · Unstructured &lt;Ustrd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Unstructured &lt;Ustrd&gt; |
| Nome no Brasil | informacoesEntreUsuarios |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 140 caracteres alfanuméricos |
| Definição | Information supplied to enable the matching/reconciliation of an entry with the items that the payment is intended to settle, such as commercial invoices in an accounts' receivable system, in an unstructured form. |
| Comentários | Conjunto de elementos usado para envio de informações do usuário recebedor para o usuário pagador, no caso de pagamento no âmbito do Pix Automático. |
| Regra para o Brasil | Deve ser preenchido sempre que o usuário recebedor inserir alguma informação adicional em um pagamento recorrente.<br><br>O campo &lt;Ustrd&gt; da pacs.008 deve ser preenchido com a informação adicional do usuário recebedor da pain.013 que originou a ordem de pagamento referente à cobrança recorrente. |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

### Linha 3 · TRF

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PmtInf&gt; PaymentInformation<br>        &lt;PmtMtd&gt; PaymentMethod |
| Código | TRF |
| Nome | CreditTransfer |
| Descrição | Transfer of an amount of money in the books of the account servicer. |
| Comentários | Método de transferência dos recursos para realização do pagamento. |
| Fonte de referência | PaymentMethod7Code |

### Linha 4 · NORM

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PmtInf&gt; PaymentInformation<br>        &lt;CdtTrfTx&gt; CreditTransferTransaction<br>                &lt;PmtTpInf&gt; PaymentTypeInformation<br>                                &lt;InstrPrty&gt; InstructionPriority |
| Código | NORM |
| Nome | Normal |
| Descrição | Priority level is normal. |
| Comentários | Liquidação Não Prioritária. Deve ser utilizado quando o participante do usuário recebedor solicita o primeiro agendamento de uma cobrança recorrente, o agendamento de nova tentativa de pagamento pós vencimento ou reenvio da instrução de pagamento devido a falha na liquidação. |
| Fonte de referência | Priority2Code2 |

### Linha 5 · PAGAGD

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PmtInf&gt; PaymentInformation<br>        &lt;CdtTrfTx&gt; CreditTransferTransaction<br>                &lt;PmtTpInf&gt; PaymentTypeInformation<br>                                &lt;SvcLvl&gt; ServiceLevel<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | PAGAGD |
| Nome | Pagamento Agendado |
| Descrição | Pagamento agendado. |
| Comentários | Utilizado nas seguintes finalidades de agendamento: primeiro agendamento de uma cobrança,  agendamento de nova tentativa de agendamento pagamento pós vencimento ou reenvio da instrução de pagamento devido a falha na liquidação. |
| Fonte de referência | PrtrySvcLvlCode2 |

### Linha 6 · AUTO

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PmtInf&gt; PaymentInformation<br>        &lt;CdtTrfTx&gt; CreditTransferTransaction<br>                &lt;PmtTpInf&gt; PaymentTypeInformation<br>                                &lt;LclInstrm&gt; LocalInstrument<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | AUTO |
| Nome | Pix Automático |
| Descrição | Utilizado quando o pagamento for iniciado no âmbito do Pix Automático. |
| Comentários |  |
| Fonte de referência | PrtryLclInstrmCode2 |

### Linha 7 · BRL

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PmtInf&gt; PaymentInformation<br>        &lt;CdtTrfTx&gt; CreditTransferTransaction<br>                &lt;Amt&gt; Amount<br>                                &lt;InstdAmt&gt; InstructedAmount<br>                                                                &lt;Ccy&gt; |
| Código | BRL |
| Nome | Brazilian Real |
| Descrição | Real (R$) |
| Comentários |  |
| Fonte de referência | ActiveOrHistoricCurrencyCode |

### Linha 8 · SLEV

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PmtInf&gt; PaymentInformation<br>        &lt;CdtTrfTx&gt; CreditTransferTransaction<br>                &lt;ChrgBr&gt; ChargeBearer |
| Código | SLEV |
| Nome | FollowingServiceLevel |
| Descrição | Charges are to be applied following the rules agreed in the service level and/or scheme. |
| Comentários | As cobranças devem ser aplicadas de acordo com as regras acordadas no nível de serviço. |
| Fonte de referência | ChargeBearerType1Code |

### Linha 9 · CACC

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PmtInf&gt; PaymentInformation<br>        &lt;CdtTrfTx&gt; CreditTransferTransaction<br>                &lt;CdtrAcct&gt; CreditorAccount<br>                                &lt;Tp&gt; Type<br>                                                                &lt;Cd&gt; Code |
| Código | CACC |
| Nome | Current |
| Descrição | Account used to post debits and credits when no specific account has been nominated. |
| Comentários | Conta corrente de cliente ou conta de instituição participante direto do SPI para liquidação de obrigações e direitos próprios quando, nesse último caso, o cliente contraparte da transação não é outra instituição de pagamento ou financeira. |
| Fonte de referência | ExternalCashAccountType2Code |

### Linha 10 · SVGS

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PmtInf&gt; PaymentInformation<br>        &lt;CdtTrfTx&gt; CreditTransferTransaction<br>                &lt;CdtrAcct&gt; CreditorAccount<br>                                &lt;Tp&gt; Type<br>                                                                &lt;Cd&gt; Code |
| Código | SVGS |
| Nome | Savings |
| Descrição | Account used for savings. |
| Comentários | Conta de Poupança |
| Fonte de referência |  |

### Linha 11 · TRAN

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PmtInf&gt; PaymentInformation<br>        &lt;CdtTrfTx&gt; CreditTransferTransaction<br>                &lt;CdtrAcct&gt; CreditorAccount<br>                                &lt;Tp&gt; Type<br>                                                                &lt;Cd&gt; Code |
| Código | TRAN |
| Nome | TransactingAccount |
| Descrição | A transacting account is the most basic type of bank account that you can get. The main difference between transaction and cheque accounts is that you usually do not get a cheque book with your transacting account and neither are you offered an overdraft facility. |
| Comentários | Conta de Pagamento |
| Fonte de referência |  |

### Linha 12 · AGND

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PmtInf&gt; PaymentInformation<br>        &lt;CdtTrfTx&gt; CreditTransferTransaction<br>                &lt;Purp&gt; Purpose<br>                                &lt;Prtry&gt; Proprietary |
| Código | AGND |
| Nome | Agendamento |
| Descrição | Utilizado quando a pain.013 for referente ao agendamento da primeira tentativa de pagamento da cobrança. |
| Comentários |  |
| Fonte de referência | FinalidadeAgendamentoType |

### Linha 13 · NTAG

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PmtInf&gt; PaymentInformation<br>        &lt;CdtTrfTx&gt; CreditTransferTransaction<br>                &lt;Purp&gt; Purpose<br>                                &lt;Prtry&gt; Proprietary |
| Código | NTAG |
| Nome | Agendamento de nova tentativa de pagamento pós vencimento |
| Descrição | Utilizado quando a pain.013 for referente ao agendamento de uma nova tentativa de pagamento da cobrança pós vencimento. Deve ser utilizado somente se a recorrência vinculada à cobrança permitir novas tentativas de pagamento pós vencimento. |
| Comentários |  |
| Fonte de referência |  |

### Linha 14 · RIFL

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PmtInf&gt; PaymentInformation<br>        &lt;CdtTrfTx&gt; CreditTransferTransaction<br>                &lt;Purp&gt; Purpose<br>                                &lt;Prtry&gt; Proprietary |
| Código | RIFL |
| Nome | Reenvio da instrução de pagamento devido a erro na liquidação |
| Descrição | Utilizado quando a pain.013 for referente ao reenvio da instrução de pagamento devido a erro no fluxo de liquidação da instrução de pagamento original. |
| Comentários |  |
| Fonte de referência |  |

### Linha 15 · CBSSPLIT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PmtInf&gt; PaymentInformation<br>        &lt;CdtTrfTx&gt; CreditTransferTransaction<br>                &lt;Tax&gt; Tax<br>                                &lt;Rcrd&gt; Record<br>                                                                &lt;Tp&gt; Type |
| Código | CBSSPLIT |
| Nome | Identificador CBS para Split |
| Descrição | Utilizado para informação do tipo de tributo CBS |
| Comentários | Contribuição Social sobre Bens e Serviços (CBS) |
| Fonte de referência | ProprietaryTaxTypeCode |

### Linha 16 · IBSSPLIT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PmtInf&gt; PaymentInformation<br>        &lt;CdtTrfTx&gt; CreditTransferTransaction<br>                &lt;Tax&gt; Tax<br>                                &lt;Rcrd&gt; Record<br>                                                                &lt;Tp&gt; Type |
| Código | IBSSPLIT |
| Nome | Identificador IBS para Split |
| Descrição | Utilizado para informação do tipo de tributo IBS |
| Comentários | Imposto sobre Bens e Serviços (IBS) |
| Fonte de referência |  |

### Linha 17 · COR

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PmtInf&gt; PaymentInformation<br>        &lt;CdtTrfTx&gt; CreditTransferTransaction<br>                &lt;Tax&gt; Tax<br>                                &lt;Rcrd&gt; Record<br>                                                                &lt;Ctgy&gt; Category |
| Código | COR |
| Nome | Tributo Corrigido |
| Descrição | Utilizado para especificar a categoria de valor do tipo de tributo quando se tratar de valor corrigido retornado pela Plataforma Pública. |
| Comentários |  |
| Fonte de referência | ProprietaryTaxCategoryCode |

### Linha 18 · INF

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PmtInf&gt; PaymentInformation<br>        &lt;CdtTrfTx&gt; CreditTransferTransaction<br>                &lt;Tax&gt; Tax<br>                                &lt;Rcrd&gt; Record<br>                                                                &lt;Ctgy&gt; Category |
| Código | INF |
| Nome | Tributo Informado |
| Descrição | Utilizado para especificar a categoria de valor do tipo de tributo quando o valor corresponde ao inicialmente declarado pelo recebedor ou pelo pagador. |
| Comentários |  |
| Fonte de referência |  |

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | pain.013&#95;Agendamento de nova tentativa de pagamento pós vencimento.xml |
| 3 | pain.013&#95;Agendamento&#95;instrução de pagamento periódicos.xml |
| 4 | pain.013&#95;Reenvio da instrução de pagamento devido a falha na liquidação.xml |
| 5 | pain.013&#95;SplitPayment.xml |
