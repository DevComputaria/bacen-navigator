# camt.054 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/CAMT054.xlsx) · [YAML](camt.054.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `camt.054.001.08`

[XSD SPI 1.16](../xsd/camt.054.spi.1.16.xsd)

## camt.054

### Linha 2 · &lt;BkToCstmrDbtCdtNtfctn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;BkToCstmrDbtCdtNtfctn&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários | Código da mensagem |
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
| Definição |  |
| Comentários | Cabeçalho |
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
| Definição | Definition: Point to point reference, as assigned by the instructing party, and sent to the next party in the chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure that MessageIdentification is unique per instructed party<br>for a pre-agreed period. |
| Comentários | Identificação única de cada mensagem enviada |
| Regra para o Brasil | Deve ser preenchido no formato padrão Mxxxxxxxxkkkkkkkkkkkkkkkkkkkkkkk (32 caracteres; case sensitive, isso é, diferencia letras maiúsculas e minúsculas). Considerando que:<br>- M: fixo (1 caractere); <br>- xxxxxxxx: ISPB do emissor da mensagem  (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br>- kkkkkkkkkkkkkkkkkkkkkkk: 23 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9{23}&#93;;<br>O participante direto do SPI deve garantir que o &lt;MsgId&gt; gerado por ele seja único, não se repetindo em qualquer outra mensagem enviada ao sistema. |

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
| Comentários | Data e hora de criação da mensagem pelo sistema de liquidação durante o processo de emissão ao participante. |
| Regra para o Brasil | Deve ser preenchido no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z') |

### Linha 6 · Notification &lt;Ntfctn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | Notification &lt;Ntfctn&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;1..&#42;&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Notifies debit and credit entries for the account. |
| Comentários | Informa sobre os lançamentos a crédito e a débito na conta PI. |
| Regra para o Brasil |  |

### Linha 7 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | idMensagemOriginal |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by the account servicer, to unambiguously identify the account notification. |
| Comentários | Identificação da notificação de detalhamento do lançamento |
| Regra para o Brasil | Preenchido com o idMensagem (&lt;MsgId&gt;) da camt.060 original. |

### Linha 8 · Account &lt;Acct&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | Account &lt;Acct&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unambiguous identification of the account to which credit and debit entries are made. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 9 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique and unambiguous identification for the account between the account owner and the account servicer. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 10 · Other &lt;Othr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Other &lt;Othr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique identification of an account, as assigned by the account servicer, using na identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 11 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | participanteDireto |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Identification assigned by an institution. |
| Comentários | Conjunto de elementos usados para identificar o participante direto do SPI que está solicitando a consulta. |
| Regra para o Brasil | Preenchido com ISPB do participante direto do SPI solicitante da consulta. |

### Linha 12 · Entry &lt;Ntry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | Entry &lt;Ntry&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies an entry in the debit credit notification. |
| Comentários | Conjunto de elementos usado para especificar os lançamentos. |
| Regra para o Brasil | Bloco de elementos obrigatório. |

### Linha 13 · Amount &lt;Amt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Amount &lt;Amt&gt; |
| Nome no Brasil | valor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Amount |
| Tamanho no Brasil | · Moeda: 3 caracteres  alfanuméricos e;        · Valor:  Máximo 18 caracteres numéricos (2 casas decimais separados por ponto) |
| Definição | Amount of money in the cash entry. |
| Comentários | Valor do lançamento. |
| Regra para o Brasil | O atributo Ccy é obrigatório e preenchido com "BRL" |

### Linha 14 · CreditDebitIndicator &lt;CdtDbtInd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | CreditDebitIndicator &lt;CdtDbtInd&gt; |
| Nome no Brasil | creditoOuDebito |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Indicates whether the entry is a credit or a debit entry |
| Comentários | Lançamento à crédito ou lançamento à débito. |
| Regra para o Brasil | Preenchido com as opções estabelecidas na tabela de domínios. |

### Linha 15 · Status &lt;Sts&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Status &lt;Sts&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Status of an entry on the books of the account servicer. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 16 · Code &lt;Cd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Code &lt;Cd&gt; |
| Nome no Brasil | situacaoDaTransacao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Entry status, in a coded form. |
| Comentários | Status do lançamento. |
| Regra para o Brasil | Preenchido com as opções estabelecidas na tabela de domínios. |

### Linha 17 · BookingDate &lt;BookgDt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | BookingDate &lt;BookgDt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Date and time when an entry is posted to an account on the account servicer's books. Usage: Booking date is the expected booking date, unless the status is booked, in which case it is theactual booking date. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 18 · Date &lt;Dt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Date &lt;Dt&gt; |
| Nome no Brasil | dataContabil |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Date |
| Tamanho no Brasil | YYYY-MM-DD |
| Definição | Specified date. |
| Comentários | Data da contabilização da transação. |
| Regra para o Brasil | Campo opcional. Preenchido somente se a transação foi liquidada e contabilizada, com a referida data no formato padrão YYYY-MM-DD. |

### Linha 19 · ValueDate &lt;ValDt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | ValueDate &lt;ValDt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Date and time at which assets become available to the account owner in case of a credit entry, or cease to be available to the account owner in case of a debit entry. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 20 · DateTime &lt;DtTm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | DateTime &lt;DtTm&gt; |
| Nome no Brasil | dataHoraSituacao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | DateTime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição | Specified date and time. |
| Comentários | Data e hora da situação de um lançamento processado pelo SPI. |
| Regra para o Brasil | Data e hora no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z').Corresponde ao momento em que o pagamento foi liquidado pelo SPI ou rejeitado por uma regra de negócio, ou ao momento do registro na Conta PI de uma operação de provimento de liquidez. |

### Linha 21 · BankTransactionCode &lt;BkTxCd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | BankTransactionCode &lt;BkTxCd&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Set of elements used to fully identify the type of underlying transaction resulting in an entry. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 22 · Domain &lt;Domn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Domain &lt;Domn&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Set of elements used to provide the domain, the family and the sub-family of the bank transaction code, in a structured and hierarchical format. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 23 · Code &lt;Cd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Code &lt;Cd&gt; |
| Nome no Brasil | dominio |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Specifies the business area of the underlying transaction. |
| Comentários | Conjunto de elementos usados para identificar o tipo de transação relativo ao respectivo lançamento de forma codificada. |
| Regra para o Brasil | Preenchido com as opções estabelecidas na tabela de domínios. |

### Linha 24 · Family &lt;Fmly&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Family &lt;Fmly&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the family and the sub-family of the bank transaction code, within a specific domain, in a structured and hierarchical format. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 25 · Code &lt;Cd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Code &lt;Cd&gt; |
| Nome no Brasil | familia |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Specifies the family within a domain. |
| Comentários | Conjunto de elementos usados para identificar o tipo de transação relativo ao respectivo lançamento de forma codificada. |
| Regra para o Brasil | Preenchido com as opções estabelecidas na tabela de domínios. |

### Linha 26 · SubFamilyCode &lt;SubFmlyCd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | SubFamilyCode &lt;SubFmlyCd&gt; |
| Nome no Brasil | subfamilia |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Specifies the sub-product family within a specific family. |
| Comentários | Conjunto de elementos usados para identificar o tipo de transação relativo ao respectivo lançamento de forma codificada. |
| Regra para o Brasil | Preenchido com as opções estabelecidas na tabela de domínios. |

### Linha 27 · AdditionalInformationIndicator &lt;AddtlInfInd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | AdditionalInformationIndicator &lt;AddtlInfInd&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Indicates whether the underlying transaction details are provided through a separate emessage, as in the case of aggregate bookings. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 28 · MessageNameIdentification &lt;MsgNmId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | MessageNameIdentification &lt;MsgNmId&gt; |
| Nome no Brasil | nomeMensagemOrigem |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 35 caracteres alfanuméricos |
| Definição | Specifies the message name identifier of the message that will be used to provide additional details. |
| Comentários | Identificação do código da mensagem de origem. |
| Regra para o Brasil | Preenchido com o código da mensagem que originou o lançamento. Por exemplo, PACS008, LPI0001, SEL1009. |

### Linha 29 · EntryDetails &lt;NtryDtls&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | EntryDetails &lt;NtryDtls&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides details on the entry. |
| Comentários | Detalhes do lançamento |
| Regra para o Brasil |  |

### Linha 30 · TransactionDetails &lt;TxDtls&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | TransactionDetails &lt;TxDtls&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides information on the underlying transaction(s). |
| Comentários | Detalhes do lançamento |
| Regra para o Brasil |  |

### Linha 31 · References &lt;Refs&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | References &lt;Refs&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides the identification of the underlying transaction. |
| Comentários | Detalhes do lançamento |
| Regra para o Brasil |  |

### Linha 32 · InstructionIdentification &lt;InstrId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | InstructionIdentification &lt;InstrId&gt; |
| Nome no Brasil | idInstrucao |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by an instructing party for an instructed party, to unambiguously identify the instruction. |
| Comentários | Identificação única da instrução da devolução. |
| Regra para o Brasil | Se estiver preenchido, conterá o idOperacao (&lt;RtrId&gt;) ou o idTransacaoRaizContestacao (&lt;InstrId&gt;) constante da transação consultada. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 33 · EndToEndIdentification &lt;EndToEndId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | EndToEndIdentification &lt;EndToEndId&gt; |
| Nome no Brasil | IdFimAFim |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by the initiating party, to unambiguously identify the transaction. This identification is passed on, unchanged, throughout the entire end-to-end chain. |
| Comentários | Identificação do pagamento, da devolução e do aporte/retirada e linha de redesconto no SPI utilizado em toda cadeia de processamento. |
| Regra para o Brasil | Preenchido com uma das seguintes opções:<br>-  idFimAFim (&lt;EndToEndId&gt;) quando o lançamento envolver um pagamento;<br>-  idFimAFim (&lt;OrgnlEndToEndId&gt;) quando o lançamento for uma devolução; ou,<br>- Identificador gerado pelo SPI nas movimentações envolvendo: <br>    - Aportes e retiradas, solicitados ao STR, ou<br>    - Linhas de redesconto, solicitadas ao Selic, <br>    No formato padrão L00038166yyyyMMddHHmmkkkkkkkkkkk (32 caracteres), sendo:<br>        - L  fixo (1 caractere); <br>        - 00038166  fixo (8 caracteres numéricos &#91;0-9&#93;); identificação do Banco Central do Brasil;<br>        - yyyyMMddHHmm  data, hora e minuto (12 caracteres), seguindo o horário UTC, de processamento da operação pelo SPI; e<br>        - kkkkkkkkkkk  sequencial gerado pelo SPI. |

### Linha 34 · TransactionIdentification &lt;TxId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | TransactionIdentification &lt;TxId&gt; |
| Nome no Brasil | idConciliacaoRecebedor |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 35 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by the first instructing agent, to unambiguously identify the transaction that is passed on, unchanged, throughout the entire interbank chain. |
| Comentários | Identificação única da transação. Utilizado para que o participante recebedor/participante do usuário recebedor possa conciliar o pagamento recebido com o QR Code gerado. |
| Regra para o Brasil | Se estiver preenchido, conterá o idConciliacaoRecebedor (&lt;TxId&gt;) constante da transação consultada. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 35 · ClearingSystemReference &lt;ClrSysRef&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | ClearingSystemReference &lt;ClrSysRef&gt; |
| Nome no Brasil | numeroControleSTR |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 20 caracteres alfanuméricos |
| Definição | Unique reference, as assigned by a clearing system, to unambiguously identify the instruction. |
| Comentários | Identificação única do aporte/retirada e linha de redesconto no SPI. |
| Regra para o Brasil | Se estiver preenchido, conterá o número de controle gerado no STR nas transações de aporte/retirada e linha de redesconto no SPI. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 36 · Proprietary &lt;Prtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Proprietary &lt;Prtry&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Proprietary reference related to the underlying transaction. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 37 · Type &lt;Tp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Type &lt;Tp&gt; |
| Nome no Brasil | tipoPrioridade |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | Máximo 35 caracteres alfanuméricos |
| Definição | Identifies the type of reference reported. |
| Comentários | Conjunto de elementos usado para especificar o tipo de transação prioritária ou não prioritária. |
| Regra para o Brasil | Preenchido com o texto "ServiceLevel". |

### Linha 38 · Reference &lt;Ref&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Reference &lt;Ref&gt; |
| Nome no Brasil | tipoPrioridadePagamento |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | Máximo 35 caracteres alfanuméricos |
| Definição | Proprietary reference specification related to the underlying transaction. |
| Comentários | Conjunto de elementos usado para especificar o tipo de transação prioritária ou não prioritária. |
| Regra para o Brasil | Se estiver preenchido, conterá o tipoPrioridadePagamento (&lt;SvcLvl&gt;&lt;Prtry&gt;) constante da ordem de pagamento consultada. Para regras, vide as opções estabelecidas na tabela de domínios. |

### Linha 39 · RelatedParties &lt;RltdPties&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | RelatedParties &lt;RltdPties&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Set of elements used to identify the parties related to the underlying transaction. |
| Comentários | Conjunto de elementos usados para identificar as partes envolvidas relacionadas à transação. |
| Regra para o Brasil | Conjunto de elementos de identificação dos usuários envolvidos e contas transacionais somente preenchidos no caso de transações de pagamento (pacs.008). |

### Linha 40 · InitiatingParty &lt;InitgPty&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | InitiatingParty &lt;InitgPty&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 41 · Party &lt;Pty&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Party &lt;Pty&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 42 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 8.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 43 · OrganisationIdentification &lt;OrgId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 9.0 |
| Nome do Elemento &lt;XML Tag&gt; | OrganisationIdentification &lt;OrgId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 44 · Other &lt;Othr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 10.0 |
| Nome do Elemento &lt;XML Tag&gt; | Other &lt;Othr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 45 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 11.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | cnpjIniciadorPagamento |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 14 caracteres alfanuméricos |
| Definição | Party that initiated the payment that is reported in the entry. |
| Comentários | Conjunto de elementos usado para identificar quem foi o iniciador de pagamento relativo a transação. |
| Regra para o Brasil | Se estiver preenchido, conterá o cnpjIniciadorPagamento (&lt;InitgPty&gt;) constante da transação consultada. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 46 · Debtor &lt;Dbtr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Debtor &lt;Dbtr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 47 · Party &lt;Pty&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Party &lt;Pty&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 48 · Name &lt;Nm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 8.0 |
| Nome do Elemento &lt;XML Tag&gt; | Name &lt;Nm&gt; |
| Nome no Brasil | nomeUsuarioPagador |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 140 caracteres alfanuméricos |
| Definição | Party that owes an amount of money to the (ultimate) creditor. |
| Comentários | Nome/razão social ou nome fantasia do usuário pagador, registrados na forma da legislação em vigor - pessoa física ou jurídica que está enviando os recursos por meio da ordem de pagamento. |
| Regra para o Brasil | Se estiver preenchido, conterá o nomeUsuarioPagador (&lt;Dbtr&gt;&lt;Nm&gt;) constante da transação consultada. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 49 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 8.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 50 · PrivateIdentification &lt;PrvtId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 9.0 |
| Nome do Elemento &lt;XML Tag&gt; | PrivateIdentification &lt;PrvtId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 51 · Other &lt;Othr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 10.0 |
| Nome do Elemento &lt;XML Tag&gt; | Other &lt;Othr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 52 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 11.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | cpfCnpjUsuarioPagador |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 11 caracteres numéricos para CPF ou 14 caracteres alfanuméricos para CNPJ |
| Definição | Party that owes an amount of money to the (ultimate) creditor. |
| Comentários | Identificação única do usuário pagador. |
| Regra para o Brasil | Se estiver preenchido, conterá o cpfCnpjUsuarioPagador (&lt;Dbtr&gt;&lt;Id&gt;) constante da transação consultada. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 53 · DebtorAccount &lt;DbtrAcct&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | DebtorAccount &lt;DbtrAcct&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 54 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 55 · Other &lt;Othr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 8.0 |
| Nome do Elemento &lt;XML Tag&gt; | Other &lt;Othr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 56 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 9.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | contaUsuarioPagador |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 20 caracteres alfanuméricos |
| Definição | Unambiguous identification of the account of the debtor to which a debit entry will be made as a result of the transaction. |
| Comentários | Número da conta transacional do usuário pagador. |
| Regra para o Brasil | Se estiver preenchido, conterá a contaUsuarioPagador (&lt;DbtrAcct&gt;&lt;Id&gt;) constante da transação consultada. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 57 · Issuer &lt;Issr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 9.0 |
| Nome do Elemento &lt;XML Tag&gt; | Issuer &lt;Issr&gt; |
| Nome no Brasil | agenciaUsuarioPagador |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Numeric |
| Tamanho no Brasil | Máximo 4 caracteres numéricos |
| Definição | Entity that assigns the identification. |
| Comentários | Agência do usuário pagador. |
| Regra para o Brasil | Se estiver preenchido, conterá a agenciaUsuarioPagador (&lt;DbtrAcct&gt;&lt;Issr&gt;) constante da transação consultada. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 58 · Type &lt;Tp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Type &lt;Tp&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 59 · Code &lt;Cd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 8.0 |
| Nome do Elemento &lt;XML Tag&gt; | Code &lt;Cd&gt; |
| Nome no Brasil | tipoContaUsuarioPagador |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Account type, in a coded form. |
| Comentários | Especifica o tipo de conta transacional do usuário pagador. |
| Regra para o Brasil | Se estiver preenchido, conterá o tipoContaUsuarioPagador (&lt;DbtrAcct&gt;&lt;Tp&gt;&lt;Cd&gt;) constante da transação consultada. Para regras, vide as opções estabelecidas na tabela de domínios. |

### Linha 60 · Creditor &lt;Cdtr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Creditor &lt;Cdtr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 61 · Party &lt;Pty&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Party &lt;Pty&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 62 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 8.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 63 · PrivateIdentification &lt;PrvtId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 9.0 |
| Nome do Elemento &lt;XML Tag&gt; | PrivateIdentification &lt;PrvtId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 64 · Other &lt;Othr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 10.0 |
| Nome do Elemento &lt;XML Tag&gt; | Other &lt;Othr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 65 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 11.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | cpfCnpjUsuarioRecebedor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 11 caracteres numéricos para CPF ou 14 caracteres alfanuméricos para CNPJ |
| Definição | Party to which an amount of money is due. |
| Comentários | Identificação única do usuário recebedor. |
| Regra para o Brasil | Se estiver preenchido, conterá o cpfCnpjUsuarioRecebedor (&lt;Cdtr&gt;&lt;Id&gt;) constante da transação consultada. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 66 · CreditorAccount &lt;CdtrAcct&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | CreditorAccount &lt;CdtrAcct&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 67 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 68 · Other &lt;Othr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 8.0 |
| Nome do Elemento &lt;XML Tag&gt; | Other &lt;Othr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 69 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 9.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | contaUsuarioRecebedor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 20 caracteres alfanuméricos |
| Definição | Unambiguous identification of the account of the creditor to which a credit entry has been posted as a result of the payment transaction. |
| Comentários | Número da conta transacional usuário recebedor. |
| Regra para o Brasil | Se estiver preenchido, conterá a contaUsuarioRecebedor (&lt;CdtrAcct&gt;&lt;Id&gt;) constante da transação consultada. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 70 · Issuer &lt;Issr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 9.0 |
| Nome do Elemento &lt;XML Tag&gt; | Issuer &lt;Issr&gt; |
| Nome no Brasil | agenciaUsuarioRecebedor |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Numeric |
| Tamanho no Brasil | Máximo 4 caracteres numéricos |
| Definição | Entity that assigns the identification. |
| Comentários | Agência do usuário recebedor. |
| Regra para o Brasil | Se estiver preenchido, conterá a agenciaUsuarioRecebedor (&lt;CdtrAcct&gt;&lt;Issr&gt;) constante da transação consultada. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 71 · Type &lt;Tp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Type &lt;Tp&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 72 · Code &lt;Cd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 8.0 |
| Nome do Elemento &lt;XML Tag&gt; | Code &lt;Cd&gt; |
| Nome no Brasil | tipoContaUsuarioRecebedor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Account type, in a coded form. |
| Comentários | Especifica o tipo de conta transacional do usuário recebedor. |
| Regra para o Brasil | Se estiver preenchido, conterá o tipoContaUsuarioRecebedor (&lt;CdtrAcct&gt;&lt;Tp&gt;&lt;Cd&gt;) constante da transação consultada. Para regras, vide as opções estabelecidas na tabela de domínios. |

### Linha 73 · Proxy &lt;Prxy&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Proxy &lt;Prxy&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 74 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 8.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | idContaTransacional |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 77 caracteres alfanuméricos com caracteres especiais |
| Definição | Identification used to indicate the account identification under another specified name. |
| Comentários | Conjunto de elementos usado para identificar a conta transacional por meio de chave de endereçamento do usuário recebedor |
| Regra para o Brasil | Se estiver preenchido, conterá o idContaTransacional (&lt;Prxy&gt;&lt;Id&gt;) constante da transação consultada. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 75 · RelatedAgents &lt;RltdAgts&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | RelatedAgents &lt;RltdAgts&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Set of elements used to identify the agents related to the underlying transaction. |
| Comentários | Conjunto de elementos utilizados para identificar os agentes da transação. |
| Regra para o Brasil | Bloco de elementos obrigatório. |

### Linha 76 · DebtorAgent &lt;DbtrAgt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | DebtorAgent &lt;DbtrAgt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 77 · FinancialInstitutionIdentification &lt;FinInstnId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | FinancialInstitutionIdentification &lt;FinInstnId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 78 · ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 8.0 |
| Nome do Elemento &lt;XML Tag&gt; | ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 79 · MemberIdentification &lt;MmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 9.0 |
| Nome do Elemento &lt;XML Tag&gt; | MemberIdentification &lt;MmbId&gt; |
| Nome no Brasil | participanteDoUsuarioPagador |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Financial institution servicing an account for the debtor. |
| Comentários | Conjunto de elementos usado para identificar o participante do usuário pagador - participante no qual o usuário pagador detém a conta transacional. |
| Regra para o Brasil | Se estiver preenchido, conterá o participanteDoUsuarioPagador (&lt;DbtrAgt&gt;&lt;MmbId&gt;) constante da transação consultada. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 80 · CreditorAgent &lt;CdtrAgt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | CreditorAgent &lt;CdtrAgt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 81 · FinancialInstitutionIdentification &lt;FinInstnId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | FinancialInstitutionIdentification &lt;FinInstnId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 82 · ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 8.0 |
| Nome do Elemento &lt;XML Tag&gt; | ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 83 · MemberIdentification &lt;MmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 9.0 |
| Nome do Elemento &lt;XML Tag&gt; | MemberIdentification &lt;MmbId&gt; |
| Nome no Brasil | participanteDoUsuarioRecebedor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Financial institution servicing an account for the creditor. |
| Comentários | Conjunto de elementos usado para identificar o participante do usuário recebedor - participante no qual o usuário recebedor detém a conta transacional. |
| Regra para o Brasil | Se estiver preenchido, conterá o participanteDoUsuarioRecebedor (&lt;CdtrAgt&gt;&lt;MmbId&gt;) constante da transação consultada. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 84 · Proprietary &lt;Prtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Proprietary &lt;Prtry&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 85 · Type &lt;Tp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Type &lt;Tp&gt; |
| Nome no Brasil | tipoAgente |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | Máximo 35 caracteres alfanuméricos |
| Definição | Proprietary agent related to the underlying transaction. |
| Comentários | Identificação do sistema em que se encontra a instituição contraparte do lançamento. |
| Regra para o Brasil | Preenchido com uma das opções da tabela de domínios. |

### Linha 86 · Agent &lt;Agt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Agent &lt;Agt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 87 · FinancialInstitutionIdentification &lt;FinInstnId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 8.0 |
| Nome do Elemento &lt;XML Tag&gt; | FinancialInstitutionIdentification &lt;FinInstnId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 88 · ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 9.0 |
| Nome do Elemento &lt;XML Tag&gt; | ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 89 · MemberIdentification &lt;MmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 10.0 |
| Nome do Elemento &lt;XML Tag&gt; | MemberIdentification &lt;MmbId&gt; |
| Nome no Brasil | ISPBOrigemLancamento |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Identification of a member of a clearing system. |
| Comentários | Conjunto de elementos usado para identificar a instituição relacionada ao lançamento. |
| Regra para o Brasil | Se estiver preenchido, conterá uma das seguintes opções: <br><br>- ISPB da contraparte relacionada ao aporte/retirada na Conta PI, sempre que o lançamento detalhado for um aporte ou uma retirada da Conta PI via STR; ou<br>- ISPB do Banco Central do Brasil, "00038166", no caso de lançamento da linha de redesconto. |

### Linha 90 · LocalInstrument &lt;LclInstrm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | LocalInstrument &lt;LclInstrm&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | User community specific instrument. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 91 · Proprietary &lt;Prtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Proprietary &lt;Prtry&gt; |
| Nome no Brasil | formaDeIniciacao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Specifies the local instrument, as a proprietary code. |
| Comentários | Conjunto de elementos usado para identificar a forma de iniciação do pagamento. |
| Regra para o Brasil | Se estiver preenchido, conterá a formaDeIniciacao (&lt;MndtRltdInf&gt;&lt;Prtry&gt;) constante da transação consultada. Para regras, vide as opções estabelecidas na tabela de domínios. |

### Linha 92 · Purpose &lt;Purp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Purpose &lt;Purp&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 93 · Code &lt;Cd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Code &lt;Cd&gt; |
| Nome no Brasil | finalidadeDaTransacao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Underlying reason for the payment transaction.<br>Usage: Purpose is used by the end-customers, that is initiating party, (ultimate) debtor, (ultimate) creditor to provide information concerning the nature of the payment. Purpose is a content element, which is not used for processing by any of the agents involved in the payment chain. |
| Comentários | Finalidade da transação de forma codificada. |
| Regra para o Brasil | Se estiver preenchido, conterá a finalidadeDaTransacao (&lt;Purp&gt;&lt;Cd&gt;) constante da transação consultada. Para regras, vide as opções estabelecidas na tabela de domínios. |

### Linha 94 · RemittanceInformation &lt;RmtInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | RemittanceInformation &lt;RmtInf&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 95 · Unstructured &lt;Ustrd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Unstructured &lt;Ustrd&gt; |
| Nome no Brasil | informacoesEntreUsuarios |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 140 caracteres alfanuméricos |
| Definição | Information supplied to enable the matching/reconciliation of an entry with the items that the payment is intended to settle, such as commercial invoices in an accounts' receivable system, in na unstructured form. |
| Comentários | Conjunto de elementos usado para envio de informações: <br>1) do usuário recebedor para o usuário pagador, no caso de pagamento no âmbito do Pix Automático, ou <br>2) do usuário pagador para o usuário recebedor, nos demais pagamentos. |
| Regra para o Brasil | Se estiver preenchido, conterá o informacoesEntreUsuarios (&lt;RmtInf&gt;&lt;Ustrd&gt;) constante da transação consultada. |

### Linha 96 · Structured &lt;Strd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Structured &lt;Strd&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Information supplied to enable the matching/reconciliation of an entry with the items that the payment is intended to settle, such as commercial invoices in an accounts' receivable system, in a structured form. |
| Comentários | Conjunto de elementos estruturados usado para envio de informações do pagador para o recebedor. |
| Regra para o Brasil | Bloco de elementos opcional. Preenchido, caso as informações estejam disponíveis na transação consultada. |

### Linha 97 · ReferredDocumentInformation &lt;RfrdDocInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | ReferredDocumentInformation &lt;RfrdDocInf&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides the identification and the content of the referred document. |
| Comentários | Conjunto de elementos usado para discriminar a modalidade do agente de saque e identificar o facilitador de serviço de saque. |
| Regra para o Brasil |  |

### Linha 98 · Type &lt;Tp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 8.0 |
| Nome do Elemento &lt;XML Tag&gt; | Type &lt;Tp&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the type of referred document. |
| Comentários | Conjunto de elementos usado para discriminar a modalidade do agente de saque e identificar o facilitador de serviço de saque. |
| Regra para o Brasil |  |

### Linha 99 · CodeOrProprietary &lt;CdOrPrtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 9.0 |
| Nome do Elemento &lt;XML Tag&gt; | CodeOrProprietary &lt;CdOrPrtry&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides the type details of the referred document. |
| Comentários | Conjunto de elementos usado para discriminar a modalidade do agente de saque e identificar o facilitador de serviço de saque. |
| Regra para o Brasil |  |

### Linha 100 · Proprietary &lt;Prtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 10.0 |
| Nome do Elemento &lt;XML Tag&gt; | Proprietary &lt;Prtry&gt; |
| Nome no Brasil | modalidadeAgente |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 5 caracteres alfanuméricos |
| Definição | Proprietary identification of the type of the remittance document. |
| Comentários | Modalidades do agente de forma codificada. |
| Regra para o Brasil | Se estiver preenchido, conterá o modalidadeAgente (&lt;RfrdDocInf&gt;&lt;Prtry&gt;) constante da transação consultada. Para regras, vide as opções estabelecidas na tabela de domínios. |

### Linha 101 · Issuer &lt;Issr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 9.0 |
| Nome do Elemento &lt;XML Tag&gt; | Issuer &lt;Issr&gt; |
| Nome no Brasil | facilitadorDoServicoDeSaque |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Identification of the issuer of the reference document type. |
| Comentários | Identificação do facilitador de serviço de saque (FSS) |
| Regra para o Brasil | Se estiver preenchido, conterá o ISPB do participante do SPI facilitador de serviço de Pix Saque ou Pix Troco constante da transação consultada. |

### Linha 102 · ReferredDocumentAmount &lt;RfrdDocAmt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | ReferredDocumentAmount &lt;RfrdDocAmt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides details on the amounts of the referred document. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 103 · AdjustmentAmountAndReason &lt;AdjstmntAmtAndRsn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 8.0 |
| Nome do Elemento &lt;XML Tag&gt; | AdjustmentAmountAndReason &lt;AdjstmntAmtAndRsn&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..2&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies detailed information on the amount and reason of the document adjustment. |
| Comentários | Conjunto de elementos usado para discriminar os valores do pagamento. |
| Regra para o Brasil | Regra de preenchimento:                                                                                                                                                  <br>- Se finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'GSCB', será obrigatório o preenchimento de dois blocos de elementos (&lt;AdjstmntAmtAndRsn&gt;) distintos, um com o valor da compra e o código 'VLCP' e outro com o valor do dinheiro em espécie e o código 'VLDN'; e<br>- Se  finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'OTHR', será obrigatório o preenchimento de um bloco de elementos (&lt;AdjstmntAmtAndRsn&gt;), com o valor do dinheiro em espécie e o código 'VLDN'. |

### Linha 104 · Amount &lt;Amt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 9.0 |
| Nome do Elemento &lt;XML Tag&gt; | Amount &lt;Amt&gt; |
| Nome no Brasil | valorDoDinheiroOuCompra |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Amount |
| Tamanho no Brasil | · Moeda: 3 caracteres  alfanuméricos e; · Valor:  Máximo 18 caracteres numéricos (2 casas decimais separados por ponto) |
| Definição | Amount of money of the document adjustment. |
| Comentários | Valor da compra / Valor do recurso em espécie disponibilizado. |
| Regra para o Brasil | Se estiver preenchido, conterá o valorDoDinheiroOuCompra  (&lt;AdjstmntAmtAndRsn&gt;&lt;Amt&gt;) constante da transação consultada.<br><br>O atributo Ccy é obrigatório e preenchido com "BRL". |

### Linha 105 · Reason &lt;Rsn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 9.0 |
| Nome do Elemento &lt;XML Tag&gt; | Reason &lt;Rsn&gt; |
| Nome no Brasil | tipoDinheiroOuCompra |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Specifies the reason for the adjustment. |
| Comentários | Tipos de valores discriminados de forma codificada |
| Regra para o Brasil | Se estiver preenchido, conterá o tipoDinheiroOuCompra (&lt;AdjstmntAmtAndRsn&gt;&lt;Rsn&gt;) constante da transação consultada. Para regras, vide as opções estabelecidas na tabela de domínios. |

### Linha 106 · RelatedDates &lt;RltdDts&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | RelatedDates &lt;RltdDts&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Set of elements used to identify the dates related to the underlying transactions. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 107 · AcceptanceDateTime &lt;AccptncDtTm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | AcceptanceDateTime &lt;AccptncDtTm&gt; |
| Nome no Brasil | dataHoraRecebimentoPeloParticipanteDoUsuarioPagador |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | DateTime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição | Point in time when the payment order from the initiating party meets the processing conditions of the account servicing agent. This means that the account servicing agent has received the payment order and has applied checks such as authorisation, availability of funds. |
| Comentários | - Data e o horário de recebimento pelo participante do usuário pagador, da solicitação de ordem de pagamento instantâneo do usuário pagador; ou<br>- Data e o horário de recebimento pelo participante do usuário pagador, da solicitação de instrução de pagamento periódico decorrente da pain.013 ou do serviço de iniciação de transação de pagamento. |
| Regra para o Brasil | Se estiver preenchido, conterá a dataHoraRecebimentoPeloParticipanteDoUsuarioPagador (&lt;AccptncDtTm&gt;) constante da transação consultada. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 108 · Tax &lt;Tax&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Tax &lt;Tax&gt; |
| Nome no Brasil | tributo |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides details on the tax. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 109 · ReferenceNumber &lt;RefNb&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | ReferenceNumber &lt;RefNb&gt; |
| Nome no Brasil | docFiscal |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 50 caracteres alfanuméricos |
| Definição | Tax reference information that is specific to a taxing agency. |
| Comentários | Documento Fiscal vinculada (Nfe e NFSe ou agregador). |
| Regra para o Brasil | Se estiver preenchido, conterá o docFiscal (&lt;RefNb&gt;) constante da transação consultada. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 110 · Record &lt;Rcrd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Record &lt;Rcrd&gt; |
| Nome no Brasil | registro |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;2..2&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Record of tax details. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 111 · Type &lt;Tp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Type &lt;Tp&gt; |
| Nome no Brasil | tipoTributo |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | High level code to identify the type of tax details. |
| Comentários | Tipo de tributo em um formato codificado. |
| Regra para o Brasil | Se estiver preenchido, conterá o tipoTributo (&lt;Tax&gt;&lt;Rcrd&gt;&lt;Tp&gt;) constante da transação consultada. Para regras, vide as opções estabelecidas na tabela de domínios. |

### Linha 112 · Category &lt;Ctgy&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Category &lt;Ctgy&gt; |
| Nome no Brasil | categoriaTributo |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 3 caracteres alfanuméricos |
| Definição | Specifies the tax code as published by the tax authority. |
| Comentários | Especifica a categoria do tipo de tributo conforme a origem do valor em um formato codificado. |
| Regra para o Brasil | Se estiver preenchido, conterá a categoriaTributo (&lt;Tax&gt;&lt;Rcrd&gt;&lt;Ctgy&gt;) constante da transação consultada. Para regras, vide as opções estabelecidas na tabela de domínios. |

### Linha 113 · TaxAmount &lt;TaxAmt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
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

### Linha 114 · TotalAmount &lt;TtlAmt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 8.0 |
| Nome do Elemento &lt;XML Tag&gt; | TotalAmount &lt;TtlAmt&gt; |
| Nome no Brasil | valorDoTributo |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Amount |
| Tamanho no Brasil | · Moeda: 3 caracteres  alfanuméricos e; · Valor:  Máximo 18 caracteres numéricos (2 casas decimais separados por ponto). |
| Definição | Total amount that is the result of the calculation of the tax for the record. |
| Comentários | Valor do tributo. |
| Regra para o Brasil | Se estiver preenchido, conterá o valorDoTributo(&lt;TaxAmt&gt;&lt;TtlAmt&gt;) constante da transação consultada. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 115 · ReturnInformation &lt;RtrInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | ReturnInformation &lt;RtrInf&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 116 · Reason &lt;Rsn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Reason &lt;Rsn&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 117 · Code &lt;Cd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Code &lt;Cd&gt; |
| Nome no Brasil | codigoDevolucao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Reason for the return, as published in an external reason code list. |
| Comentários | Motivo da devolução em um formato codificada. |
| Regra para o Brasil | Se estiver preenchido, conterá o codigoDevolucao (&lt;RtrRsnInf&gt;&lt;Cd&gt;) constante da pacs.004 consultada. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 118 · AdditionalInformation &lt;AddtlInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | AdditionalInformation &lt;AddtlInf&gt; |
| Nome no Brasil | motivoDevolucao |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 105 caracteres alfanuméricos |
| Definição | Further details on the return reason. |
| Comentários | Descrição do motivo da devolução não-prevista na tabela de domínios. |
| Regra para o Brasil | Se estiver preenchido, conterá o motivoDevolucao (&lt;RtrRsnInf&gt;&lt;AddtlInf&gt;) constante da pacs.004 consultada. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 119 · AdditionalTransactionInformation &lt;AddtlTxInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | AdditionalTransactionInformation &lt;AddtlTxInf&gt; |
| Nome no Brasil | prioridadePagamento |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Further details of the transaction. |
| Comentários | Informação de liquidação prioritária ou não-prioritária em um formato codificado. |
| Regra para o Brasil | Se estiver preenchido, conterá o prioridadePagamento (&lt;InstrPrty&gt;) constante da transação consultada. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 120 · AdditionalEntryInformation &lt;AddtlNtryInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | AdditionalEntryInformation &lt;AddtlNtryInf&gt; |
| Nome no Brasil | codigoDeErro |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Further details of the entry. |
| Comentários | Status de uma ordem de pagamento em um formato codificado. |
| Regra para o Brasil | Se estiver preenchido, conterá o codigoDeErro (&lt;StsRsnInf&gt;&lt;Cd&gt;) da pacs.002 consultada, apenas quando a situaçãoDaTransação (&lt;TxSts&gt;) for igual a 'RJCT'. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 121 · AdditionalNotificationInformation &lt;AddtlNtfctnInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | AdditionalNotificationInformation &lt;AddtlNtfctnInf&gt; |
| Nome no Brasil | detalhamentoDoErro |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 105 caracteres alfanuméricos |
| Definição | Further details of the account notification. |
| Comentários | Informações complementares sobre o status de uma ordem de pagamento. |
| Regra para o Brasil | Se estiver preenchido, conterá o detalhamentoDoErro (&lt;StsRsnInf&gt;&lt;AddtlInf&gt;) da pacs.002 consultada, apenas quando a situaçãoDaTransação (&lt;TxSts&gt;) for igual a 'RJCT'. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

### Linha 3 · BRL

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;Amt&gt; Amount<br>                                &lt;Ccy&gt; |
| Código | BRL |
| Nome | Brazilian Real |
| Descrição | Real (R$) |
| Comentários |  |
| Fonte de referência | ActiveOrHistoricCurrencyCode |

### Linha 4 · CRDT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;CdtDbtInd&gt; CreditDebitIndicator |
| Código | CRDT |
| Nome | Credit |
| Descrição | Operation is an increase. |
| Comentários | Lançamento à crédito |
| Fonte de referência | CreditDebitCode |

### Linha 5 · DBIT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;CdtDbtInd&gt; CreditDebitIndicator |
| Código | DBIT |
| Nome | Debit |
| Descrição | Operation is a decrease. |
| Comentários | Lançamento à débito |
| Fonte de referência |  |

### Linha 6 · BOOK

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;Sts&gt; Status<br>                                &lt;Cd&gt; Code |
| Código | BOOK |
| Nome | Booked |
| Descrição | Booked means that the transfer of money has been completed between account servicer and account owner.<br>Usage: Status Booked does not necessarily imply finality of money as this depends on other factors such as the payment system used, the completion of the end-to-end transaction and the terms agreed between account servicer and owner. Status Booked is the only status that can be reversed. |
| Comentários | Transação liquidada e contabilizada |
| Fonte de referência | ExternalEntryStatus1Code |

### Linha 7 · INFO

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;Sts&gt; Status<br>                                &lt;Cd&gt; Code |
| Código | INFO |
| Nome | Information |
| Descrição | Entry is only provided for information, and no booking on the account owner's account in the account servicer's ledger has been performed. |
| Comentários | Transação não liquidada. Registro somente para informação. |
| Fonte de referência |  |

### Linha 8 · CAMT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;BkTxCd&gt; BankTransactionCode<br>                                &lt;Domn&gt; Domain<br>                                                                &lt;Cd&gt; Code |
| Código | CAMT |
| Nome | Cash Management |
| Descrição | The Cash Management domain provides the bank transaction codes for cash management activities that relate to own account management, i.e. cash concentration, zero-balancing or topping of accounts or pooling activities. The underlying objective of these techniques is the coverage of funds deficits in one area with surpluses in another. |
| Comentários | Aporte/retirada e linha de redesconto no SPI |
| Fonte de referência | ExternalBankTransactionDomain1Code |

### Linha 9 · PMNT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;BkTxCd&gt; BankTransactionCode<br>                                &lt;Domn&gt; Domain<br>                                                                &lt;Cd&gt; Code |
| Código | PMNT |
| Nome | Payments |
| Descrição | The Payments domain provides the bank transaction codes for all payment activities that relate to transfer of funds between parties. |
| Comentários | Pagamentos |
| Fonte de referência |  |

### Linha 10 · IRCT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;BkTxCd&gt; BankTransactionCode<br>                                &lt;Domn&gt; Domain<br>                                                                &lt;Fmly&gt; Family<br>                                                                                                                                &lt;Cd&gt; Code |
| Código | IRCT |
| Nome | Issued Real-Time Credit Transfer |
| Descrição | Payable Real Time Credit Transfers are instructions to transfer an amount of money by the account owner to a creditor in Real Time (within a pre-agreed number of seconds). The payable credit transfers are related to instructions sent by the account owner. |
| Comentários | Transferência de crédito a pagar em tempo real (lançamento à débito na conta PI). |
| Fonte de referência | ExternalBankTransactionFamily1Code |

### Linha 11 · MCOP

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;BkTxCd&gt; BankTransactionCode<br>                                &lt;Domn&gt; Domain<br>                                                                &lt;Fmly&gt; Family<br>                                                                                                                                &lt;Cd&gt; Code |
| Código | MCOP |
| Nome | Miscellaneous Credit Operations |
| Descrição | Generic code for Cash Management |
| Comentários | Aporte em conta PI a partir de conta reserva bancária (RB), conta de liquidação (CL) ou conta correspondente a moeda eletrônica (CCME), bem como mediante operação da linha de redesconto no SPI solicitada ao Selic. |
| Fonte de referência |  |

### Linha 12 · MDOP

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;BkTxCd&gt; BankTransactionCode<br>                                &lt;Domn&gt; Domain<br>                                                                &lt;Fmly&gt; Family<br>                                                                                                                                &lt;Cd&gt; Code |
| Código | MDOP |
| Nome | Miscellaneous Debit Operations |
| Descrição | Generic code for Cash Management |
| Comentários | Retirada (saque) em conta PI a crédito em conta reserva bancária (RB), conta de liquidação (CL) ou conta correspondente a moeda eletrônica (CCME), bem como para pagamento de operação da linha de redesconto no SPI solicitada ao Selic. |
| Fonte de referência |  |

### Linha 13 · RRCT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;BkTxCd&gt; BankTransactionCode<br>                                &lt;Domn&gt; Domain<br>                                                                &lt;Fmly&gt; Family<br>                                                                                                                                &lt;Cd&gt; Code |
| Código | RRCT |
| Nome | Received Real-Time Credit Transfers |
| Descrição | Receivable Real Time Credit Transfers are instructions to receive an amount of money from a debtor by the account owner in Real Time (within a pre-agreed number of seconds). The receivable credit transfers are related to transactions received by the account owner. |
| Comentários | Transferência de crédito a receber em tempo real (lançamento à crédito na conta PI). |
| Fonte de referência |  |

### Linha 14 · DMCT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;BkTxCd&gt; BankTransactionCode<br>                                &lt;Domn&gt; Domain<br>                                                                &lt;Fmly&gt; Family<br>                                                                                                                                &lt;SubFmlyCd&gt; SubFamilyCode |
| Código | DMCT |
| Nome | Domestic Credit Transfer |
| Descrição | Transaction is a in-country domestic currency credit transfer |
| Comentários | Transferência de crédito doméstica |
| Fonte de referência | ExternalBankTransactionSubFamily1Code |

### Linha 15 · NTAV

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;BkTxCd&gt; BankTransactionCode<br>                                &lt;Domn&gt; Domain<br>                                                                &lt;Fmly&gt; Family<br>                                                                                                                                &lt;SubFmlyCd&gt; SubFamilyCode |
| Código | NTAV |
| Nome | Not available |
| Descrição | The ?Not Available? Sub-Family is used to cater for the Bank Transaction Code mandatory field, when no further details are available for the Bank Transaction Code, e.g. a received credit transfer is reported but no Sub-Family is available in the information provided in the transaction. |
| Comentários | A subfamília 'Not available' deve ser utilizada somente quando o domínio estiver preenchido com 'CAMT' e a família com 'MDOP' ou 'MCOP'. |
| Fonte de referência |  |

### Linha 16 · RRTN

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;BkTxCd&gt; BankTransactionCode<br>                                &lt;Domn&gt; Domain<br>                                                                &lt;Fmly&gt; Family<br>                                                                                                                                &lt;SubFmlyCd&gt; SubFamilyCode |
| Código | RRTN |
| Nome | Reversal due to Payment Return |
| Descrição | Transaction is related to the return of a credit transfer transaction (which may be related to a double processing, the debit of an incorrect account, or return of the credit transfer) |
| Comentários | Devolução de um pagamento |
| Fonte de referência |  |

### Linha 17 · ServiceLevel

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;Refs&gt; References<br>                                                                                                                                &lt;Prtry&gt; Proprietary<br>                                                                                                                                                                                                                                                                &lt;Tp&gt; Type |
| Código | ServiceLevel |
| Nome |  |
| Descrição |  |
| Comentários |  |
| Fonte de referência | ProprietaryReferenceTpCode |

### Linha 18 · PAGAGD

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;Refs&gt; References<br>                                                                                                                                &lt;Prtry&gt; Proprietary<br>                                                                                                                                                                                                                                                                &lt;Ref&gt; Reference |
| Código | PAGAGD |
| Nome | Pagamento Agendado |
| Descrição | Pagamento agendado. |
| Comentários |  |
| Fonte de referência | ProprietaryReferenceRefCode |

### Linha 19 · PAGFRD

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;Refs&gt; References<br>                                                                                                                                &lt;Prtry&gt; Proprietary<br>                                                                                                                                                                                                                                                                &lt;Ref&gt; Reference |
| Código | PAGFRD |
| Nome | Pagamento com Suspeita de Fraude |
| Descrição | Pagamento sob análise antifraude. |
| Comentários |  |
| Fonte de referência |  |

### Linha 20 · PAGPRI

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;Refs&gt; References<br>                                                                                                                                &lt;Prtry&gt; Proprietary<br>                                                                                                                                                                                                                                                                &lt;Ref&gt; Reference |
| Código | PAGPRI |
| Nome | Pagamento Prioritário |
| Descrição | Pagamento prioritário. |
| Comentários |  |
| Fonte de referência |  |

### Linha 21 · CACC

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;RltdPties&gt; RelatedParties<br>                                                                                                                                &lt;DbtrAcct&gt; DebtorAccount<br>                                                                                                                                                                                                                                                                &lt;Tp&gt; Type<br>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                &lt;Cd&gt; Code |
| Código | CACC |
| Nome | Current |
| Descrição | Account used to post debits and credits when no specific account has been nominated. |
| Comentários | Conta corrente de cliente. |
| Fonte de referência | ExternalCashAccountType1Code |

### Linha 22 · OTHR

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;RltdPties&gt; RelatedParties<br>                                                                                                                                &lt;DbtrAcct&gt; DebtorAccount<br>                                                                                                                                                                                                                                                                &lt;Tp&gt; Type<br>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                &lt;Cd&gt; Code |
| Código | OTHR |
| Nome | OtherAccount |
| Descrição | Account not otherwise specified. |
| Comentários | Conta transacional do Tipo PI - utilizada pelos participantes diretos do SPI para pagamentos e recebimentos de obrigações e direitos próprios. |
| Fonte de referência |  |

### Linha 23 · SLRY

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;RltdPties&gt; RelatedParties<br>                                                                                                                                &lt;DbtrAcct&gt; DebtorAccount<br>                                                                                                                                                                                                                                                                &lt;Tp&gt; Type<br>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                &lt;Cd&gt; Code |
| Código | SLRY |
| Nome | Salary |
| Descrição | Accounts used for salary payments. |
| Comentários | Conta-Salário. Para uso exclusivo da Secretaria do Tesouro Nacional (STN) e apenas quando se tratar de &lt;CdtrAcct&gt;. |
| Fonte de referência |  |

### Linha 24 · SVGS

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;RltdPties&gt; RelatedParties<br>                                                                                                                                &lt;DbtrAcct&gt; DebtorAccount<br>                                                                                                                                                                                                                                                                &lt;Tp&gt; Type<br>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                &lt;Cd&gt; Code |
| Código | SVGS |
| Nome | Savings |
| Descrição | Account used for savings. |
| Comentários | Conta de Poupança. |
| Fonte de referência |  |

### Linha 25 · TRAN

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;RltdPties&gt; RelatedParties<br>                                                                                                                                &lt;DbtrAcct&gt; DebtorAccount<br>                                                                                                                                                                                                                                                                &lt;Tp&gt; Type<br>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                &lt;Cd&gt; Code |
| Código | TRAN |
| Nome | TransactingAccount |
| Descrição | A transacting account is the most basic type of bank account that you can get. The main difference between transaction and cheque accounts is that you usually do not get a cheque book with your transacting account and neither are you offered an overdraft facility. |
| Comentários | Conta de Pagamento. |
| Fonte de referência |  |

### Linha 26 · ContraparteSelic

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;RltdAgts&gt; RelatedAgents<br>                                                                                                                                &lt;Prtry&gt; Proprietary<br>                                                                                                                                                                                                                                                                &lt;Tp&gt; Type |
| Código | ContraparteSelic |
| Nome | Contraparte no Selic |
| Descrição | Utilizado quando o lançamento detalhado for uma linha de redesconto. |
| Comentários |  |
| Fonte de referência | ProprietaryAgentTpCode |

### Linha 27 · ContraparteSTR

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;RltdAgts&gt; RelatedAgents<br>                                                                                                                                &lt;Prtry&gt; Proprietary<br>                                                                                                                                                                                                                                                                &lt;Tp&gt; Type |
| Código | ContraparteSTR |
| Nome | Contraparte no STR |
| Descrição | Utilizado quando o lançamento detalhado for um aporte ou uma retirada da Conta PI. |
| Comentários |  |
| Fonte de referência |  |

### Linha 28 · APDN

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;LclInstrm&gt; LocalInstrument<br>                                                                                                                                &lt;Prtry&gt; Proprietary |
| Código | APDN |
| Nome | Pix por aproximação dinâmico |
| Descrição | Utilizado quando o Pix for iniciado por aproximação a partir de informações geradas para um QR code dinâmico. |
| Comentários |  |
| Fonte de referência | LocalInstrumentPrtryCode |

### Linha 29 · APES

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;LclInstrm&gt; LocalInstrument<br>                                                                                                                                &lt;Prtry&gt; Proprietary |
| Código | APES |
| Nome | Pix por aproximação estático |
| Descrição | Utilizado quando o pagamento for iniciado por aproximação a partir de informações geradas para um QR Code estático. |
| Comentários |  |
| Fonte de referência |  |

### Linha 30 · AUTO

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;LclInstrm&gt; LocalInstrument<br>                                                                                                                                &lt;Prtry&gt; Proprietary |
| Código | AUTO |
| Nome | Pix Automático |
| Descrição | Utilizado quando o pagamento for iniciado no âmbito do Pix Automático. |
| Comentários |  |
| Fonte de referência |  |

### Linha 31 · DICT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;LclInstrm&gt; LocalInstrument<br>                                                                                                                                &lt;Prtry&gt; Proprietary |
| Código | DICT |
| Nome | Inserção manual de chave Pix |
| Descrição | Utilizado quando o pagamento for iniciado por meio de inserção manual de chave Pix. |
| Comentários |  |
| Fonte de referência |  |

### Linha 32 · INIC

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;LclInstrm&gt; LocalInstrument<br>                                                                                                                                &lt;Prtry&gt; Proprietary |
| Código | INIC |
| Nome | Iniciado por meio de serviço de iniciação de transação de pagamento |
| Descrição | Pix iniciado por meio de serviço de iniciação de transação de pagamento, nos casos em que o participante possui todas as informações do usuário recebedor |
| Comentários |  |
| Fonte de referência |  |

### Linha 33 · MANU

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;LclInstrm&gt; LocalInstrument<br>                                                                                                                                &lt;Prtry&gt; Proprietary |
| Código | MANU |
| Nome | Inserção manual de dados da conta transacional |
| Descrição | Utilizado quando o pagamento for iniciado por meio de inserção manual dos dados da conta. |
| Comentários |  |
| Fonte de referência |  |

### Linha 34 · QRDN

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;LclInstrm&gt; LocalInstrument<br>                                                                                                                                &lt;Prtry&gt; Proprietary |
| Código | QRDN |
| Nome | QR code dinâmico |
| Descrição | Utilizado quando o pagamento for iniciado por meio de leitura de QR code dinâmico. |
| Comentários |  |
| Fonte de referência |  |

### Linha 35 · QRES

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;LclInstrm&gt; LocalInstrument<br>                                                                                                                                &lt;Prtry&gt; Proprietary |
| Código | QRES |
| Nome | QR code estático |
| Descrição | Utilizado quando o pagamento for iniciado por meio de leitura de QR code estático. |
| Comentários |  |
| Fonte de referência |  |

### Linha 36 · GSCB

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;Purp&gt; Purpose<br>                                                                                                                                &lt;Cd&gt; Code |
| Código | GSCB |
| Nome | PurchaseSaleOfGoodsAndServicesWithCashBack |
| Descrição | Transaction is related to purchase and sale of goods and services with cash back. |
| Comentários | Pix Troco. |
| Fonte de referência | ExternalPurpose1Code |

### Linha 37 · IPAY

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;Purp&gt; Purpose<br>                                                                                                                                &lt;Cd&gt; Code |
| Código | IPAY |
| Nome | InstantPayments |
| Descrição | Transaction in which the amount is available to the payee immediately. |
| Comentários | Compra ou transferência. |
| Fonte de referência |  |

### Linha 38 · IPRT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;Purp&gt; Purpose<br>                                                                                                                                &lt;Cd&gt; Code |
| Código | IPRT |
| Nome | InstantPaymentsReturn |
| Descrição | Transaction in which the Return of the amount is fully or partial returned. |
| Comentários | Devolução total ou parcial ao usuário pagador no âmbito do MED 2.0 (Mecanismo Especial de Devolução), quando essa devolução ocorrer a partir da conta transacional (Conta PI, conta de depósito ou conta de pagamento pré-paga) do PSP do usuário que participou da cadeia de distribuição dos recursos da transação original . |
| Fonte de referência |  |

### Linha 39 · OTHR

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;Purp&gt; Purpose<br>                                                                                                                                &lt;Cd&gt; Code |
| Código | OTHR |
| Nome | Other |
| Descrição | Other payment purpose. |
| Comentários | Pix Saque. |
| Fonte de referência |  |

### Linha 40 · REFU

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;Purp&gt; Purpose<br>                                                                                                                                &lt;Cd&gt; Code |
| Código | REFU |
| Nome | Refund |
| Descrição | Transaction is the payment of a refund |
| Comentários | Reembolso total ou parcial ao participante do usuário pagador no âmbito do MED (Mecanismo Especial de Devolução) para o Pix Automático pela utilização de recursos próprios para ressarcimento do usuário pagador. |
| Fonte de referência |  |

### Linha 41 · AGFSS

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;RmtInf&gt; RemittanceInformation<br>                                                                                                                                &lt;Strd&gt; Structured<br>                                                                                                                                                                                                                                                                &lt;RfrdDocInf&gt; ReferredDocumentInformation<br>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                &lt;Tp&gt; Type<br>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                &lt;CdOrPrtry&gt; CodeOrProprietary<br>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                &lt;Prtry&gt; Proprietary |
| Código | AGFSS |
| Nome | Agente Facilitador de Serviço de Saque |
| Descrição | Pix Saque ou Pix Troco com ressarcimento de custos operacionais (RCO) de participante facilitador de serviço de saque (FSS) que facilita diretamente o serviço de saque. |
| Comentários |  |
| Fonte de referência | ModalidadeAgenteCode |

### Linha 42 · AGTEC

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;RmtInf&gt; RemittanceInformation<br>                                                                                                                                &lt;Strd&gt; Structured<br>                                                                                                                                                                                                                                                                &lt;RfrdDocInf&gt; ReferredDocumentInformation<br>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                &lt;Tp&gt; Type<br>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                &lt;CdOrPrtry&gt; CodeOrProprietary<br>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                &lt;Prtry&gt; Proprietary |
| Código | AGTEC |
| Nome | Agente Estabelecimento Comercial |
| Descrição | Pix Saque ou Pix Troco com ressarcimento de custos operacionais (RCO) de agente de saque que é um estabelecimento comercial. |
| Comentários |  |
| Fonte de referência |  |

### Linha 43 · AGTOT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;RmtInf&gt; RemittanceInformation<br>                                                                                                                                &lt;Strd&gt; Structured<br>                                                                                                                                                                                                                                                                &lt;RfrdDocInf&gt; ReferredDocumentInformation<br>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                &lt;Tp&gt; Type<br>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                &lt;CdOrPrtry&gt; CodeOrProprietary<br>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                &lt;Prtry&gt; Proprietary |
| Código | AGTOT |
| Nome | Agente Outra Espécie de Pessoa Jurídica ou Correspondente no País |
| Descrição | Pix Saque ou Pix Troco com ressarcimento de custos operacionais (RCO) de agente de saque que é outra espécie de pessoa jurídica ou correspondente no País |
| Comentários |  |
| Fonte de referência |  |

### Linha 44 · VLCP

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;RmtInf&gt; RemittanceInformation<br>                                                                                                                                &lt;Strd&gt; Structured<br>                                                                                                                                                                                                                                                                &lt;RfrdDocAmt&gt; ReferredDocumentAmount<br>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                &lt;AdjstmntAmtAndRsn&gt; AdjustmentAmountAndReason<br>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                &lt;Rsn&gt; Reason |
| Código | VLCP |
| Nome | Valor da compra |
| Descrição | Valor da compra nas transações do tipo Pix Troco. |
| Comentários |  |
| Fonte de referência | RsnAmtCode |

### Linha 45 · VLDN

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;RmtInf&gt; RemittanceInformation<br>                                                                                                                                &lt;Strd&gt; Structured<br>                                                                                                                                                                                                                                                                &lt;RfrdDocAmt&gt; ReferredDocumentAmount<br>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                &lt;AdjstmntAmtAndRsn&gt; AdjustmentAmountAndReason<br>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                &lt;Rsn&gt; Reason |
| Código | VLDN |
| Nome | Valor do recurso em espécie disponibilizado |
| Descrição | Recurso em espécie disponibilizado ao usuário pagador. |
| Comentários |  |
| Fonte de referência |  |

### Linha 46 · CBSSPLIT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;Tax&gt; Tax<br>                                                                                                                                &lt;Rcrd&gt; Record<br>                                                                                                                                                                                                                                                                &lt;Tp&gt; Type |
| Código | CBSSPLIT |
| Nome | Identificador CBS para Split |
| Descrição | Utilizado para informação do tipo de tributo CBS |
| Comentários | Contribuição Social sobre Bens e Serviços (CBS) |
| Fonte de referência | ProprietaryTaxTypeCode |

### Linha 47 · IBSSPLIT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;Tax&gt; Tax<br>                                                                                                                                &lt;Rcrd&gt; Record<br>                                                                                                                                                                                                                                                                &lt;Tp&gt; Type |
| Código | IBSSPLIT |
| Nome | Identificador IBS para Split |
| Descrição | Utilizado para informação do tipo de tributo IBS |
| Comentários | Imposto sobre Bens e Serviços (IBS) |
| Fonte de referência |  |

### Linha 48 · INF

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;Tax&gt; Tax<br>                                                                                                                                &lt;Rcrd&gt; Record<br>                                                                                                                                                                                                                                                                &lt;Ctgy&gt; Category |
| Código | INF |
| Nome | Tributo Informado |
| Descrição | Utilizado para especificar a categoria de valor do tipo de tributo quando o valor corresponde ao inicialmente declarado pelo recebedor ou pelo pagador. |
| Comentários |  |
| Fonte de referência | ProprietaryTaxCategory1Code |

### Linha 49 · BE08

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;RtrInf&gt; ReturnInformation<br>                                                                                                                                &lt;Rsn&gt; Reason<br>                                                                                                                                                                                                                                                                &lt;Cd&gt; Code |
| Código | BE08 |
| Nome | BankError |
| Descrição | Returned as a result of a bank error. |
| Comentários | Devolução de pagamento iniciada pelo participante do usuário recebedor no âmbito do Mecanismo Especial de Devolução. Deve ser preenchido sempre que uma solicitação de devolução for iniciada pelo participante do usuário pagador com o motivo falha operacional do PSP do pagador ou sempre que a devolução for iniciada pelo participante do usuário recebedor por falha operacional em seus próprios sistemas. |
| Fonte de referência | ExternalReturnReason1Code |

### Linha 50 · FR01

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;RtrInf&gt; ReturnInformation<br>                                                                                                                                &lt;Rsn&gt; Reason<br>                                                                                                                                                                                                                                                                &lt;Cd&gt; Code |
| Código | FR01 |
| Nome | Fraud |
| Descrição | Returned as a result of fraud. |
| Comentários | Devolução de pagamento, iniciada pelo participante do usuário recebedor no âmbito do Mecanismo Especial de Devolução, motivada por fundada suspeita de fraude. Deve ser preenchido sempre que uma solicitação de devolução for iniciada pelo participante do usuário pagador com o motivo fundada suspeita de fraude ou sempre que a devolução for iniciada pelo participante do usuário recebedor por fundada suspeita de fraude. |
| Fonte de referência |  |

### Linha 51 · MD06

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;RtrInf&gt; ReturnInformation<br>                                                                                                                                &lt;Rsn&gt; Reason<br>                                                                                                                                                                                                                                                                &lt;Cd&gt; Code |
| Código | MD06 |
| Nome | RefundRequestByEndCustomer |
| Descrição | Return of funds requested by end customer |
| Comentários | Devolução de pagamento solicitado pelo usuário recebedor. |
| Fonte de referência |  |

### Linha 52 · SL02

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;RtrInf&gt; ReturnInformation<br>                                                                                                                                &lt;Rsn&gt; Reason<br>                                                                                                                                                                                                                                                                &lt;Cd&gt; Code |
| Código | SL02 |
| Nome | SpecificServiceOfferedByCreditorAgent |
| Descrição | Due to specific service offered by the Creditor Agent |
| Comentários | Devolução de pagamento solicitada pelo usuário recebedor motivada por um erro na transação ou desacordo entre as partes relacionados ao Pix Saque ou ao Pix Troco. |
| Fonte de referência |  |

### Linha 53 · HIGH

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;AddtlTxInf&gt; AdditionalTransactionInformation |
| Código | HIGH |
| Nome | High |
| Descrição | Priority level is high. |
| Comentários | Liquidação Prioritária. Deve ser utilizado quando o usuário pagador solicita o envio imediato do pagamento. É necessário salientar que, nesta situação, o SPI considerará o tempo de validação reportado pelo emissor da ordem de pagamento instantâneo, referente à diferença entre o horário de envio da ordem ao SPI e o horário do recebimento da solicitação do usuário pagador, para efeitos de timeout. |
| Fonte de referência | Priority2Code |

### Linha 54 · NORM

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Ntfctn&gt; Notification<br>        &lt;Ntry&gt; Entry<br>                &lt;NtryDtls&gt; EntryDetails<br>                                &lt;TxDtls&gt; TransactionDetails<br>                                                                &lt;AddtlTxInf&gt; AdditionalTransactionInformation |
| Código | NORM |
| Nome | Normal |
| Descrição | Priority level is normal. |
| Comentários | Liquidação Não Prioritária. Deve ser utilizado quando o usuário pagador faz um Pix Agendado ou quando o tempo máximo para autorização de iniciação da transação pelo participante do usuário pagador é ampliado, nos casos de transações com suspeita de fraude. É necessário salientar que, nesta situação, o SPI desconsiderará o tempo de validação reportado pelo emissor do pagamento para efeitos de timeout. |
| Fonte de referência |  |

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | camt.054&#95;det&#95;lancamento&#95;aporte&#95;msg.xml |
| 3 | camt.054&#95;det&#95;lancamento&#95;dinheiro&#95;especie&#95;msg.xml |
| 4 | camt.054&#95;det&#95;lancamento&#95;msg.xml |
