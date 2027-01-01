# pacs.004 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/PACS004.xlsx) · [YAML](pacs.004.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `pacs.004.001.09`

[XSD SPI 1.5](../xsd/pacs.004.spi.1.5.xsd)

## pacs.004

### Linha 2 · &lt;PmtRtr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;PmtRtr&gt; |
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

### Linha 6 · NumberOfTransactions &lt;NbOfTxs&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | NumberOfTransactions &lt;NbOfTxs&gt; |
| Nome no Brasil | quantidadeTransacoes |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 15 caracteres numéricos |
| Definição | Number of individual transactions contained in the message |
| Comentários | Quantidade de instruções de devolução (transações) incluídas na mensagem. |
| Regra para o Brasil | Campo obrigatório deve ser preenchido com o valor maior ou igual a "1"  (NbOfTxs &gt;=1). A definição do número máximo de transações por mensagem será definido a posteriori. |

### Linha 7 · SettlementInformation &lt;SttlmInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | SettlementInformation &lt;SttlmInf&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 8 · SettlementMethod &lt;SttlmMtd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | SettlementMethod &lt;SttlmMtd&gt; |
| Nome no Brasil | metodoLiquidacao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Method used to settle the (batch of) payment instructions. |
| Comentários | Conjunto de Elementos para indicar o Método usado para liquidar a devolução. |
| Regra para o Brasil | Campo obrigatório. Deve ser preenchido com a opção estabelecida na tabela de domínios. |

### Linha 9 · TransactionInformation &lt;TxInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | TransactionInformation &lt;TxInf&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..&#42;&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Information concerning the original transactions, to which the return message refers. |
| Comentários | Conjunto de elementos com Informações sobre as transações originais, às quais a mensagem de devolução  se refere. |
| Regra para o Brasil |  |

### Linha 10 · ReturnIdentification &lt;RtrId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | ReturnIdentification &lt;RtrId&gt; |
| Nome no Brasil | idOperacao |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by an instructing party for an instructed party, to unambiguously identify the returned transaction. |
| Comentários | Identificação única da devolução de transferência de recursos. |
| Regra para o Brasil | Deve ser preenchido no formato padrão DxxxxxxxxyyyyMMddHHmmkkkkkkkkkkk (32 caracteres), sendo:                                                                                                               <br>- D: fixo (1 caractere);<br>- xxxxxxxx:  identificação do agente que gerou o idOperacao (&lt;RtrId&gt;), podendo ser: o ISPB do participante direto ou o ISPB do participante indireto (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br>- yyyyMMddHHmm:  data, hora e minuto (12 caracteres) seguindo o horário UTC, da submissão da ordem de devolução ao sistema de liquidação. Aceita-se o preenchimento, pelo agente que gerou o idOperacao (&lt;RtrId&gt;), com uma tolerância máxima de 12 horas, para o futuro e para o passado, em relação ao horário efetivo de processamento da devolução pelo SPI;<br>- kkkkkkkkkkk:  sequencial criado pelo agente que gerou o idOperacao (&lt;RtrId&gt;) - 11 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9&#93;{11}. Deve ser único dentro de cada yyyyMMddHHmm.<br><br>Admite-se que o idOperacao (&lt;RtrId&gt;) seja gerado pelo participante direto ou pelo participante indireto. Ele deve ser único, não podendo ser repetido em qualquer outra operação enviada ao SPI. |

### Linha 11 · OriginalEndToEndIdentification &lt;OrgnlEndToEndId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | OriginalEndToEndIdentification &lt;OrgnlEndToEndId&gt; |
| Nome no Brasil | idFimAFim |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by the original initiating party, to unambiguously identify the original transaction. |
| Comentários | Identificação única do evento original (ordem de pagamento) utilizado em toda cadeia de processamento. |
| Regra para o Brasil | Campo Obrigatório. Deve ser preenchido com o idFimAFim (&lt;EndToEndId&gt;) da pacs.008 original. |

### Linha 12 · ReturnedInterbankSettlementAmount &lt;RtrdIntrBkSttlmAmt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | ReturnedInterbankSettlementAmount &lt;RtrdIntrBkSttlmAmt&gt; |
| Nome no Brasil | valor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Amount |
| Tamanho no Brasil | · Moeda: 3 caracteres  alfanuméricos e;                                                          · Valor:  Máximo 18 caracteres numéricos (2 casas decimais separados por ponto). |
| Definição | Amount of money moved between the instructing agent and the instructed agent.<br>Note: The decimal separator is a dot. |
| Comentários | Valor da devolução |
| Regra para o Brasil | O atributo Ccy é obrigatório e preenchido com "BRL". |

### Linha 13 · SettlementPriority &lt;SttlmPrty&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | SettlementPriority &lt;SttlmPrty&gt; |
| Nome no Brasil | prioridadePagamento |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Indicator of the urgency or order of importance that the instructing party would like the instructed party to apply to the processing of the settlement instruction. |
| Comentários | Indicador de liquidação prioritária ou não prioritária, na forma codificada. |
| Regra para o Brasil | Campo obrigatório. Deve ser preenchido com a opção estabelecida na tabela de domínios. |

### Linha 14 · ChargeBearer &lt;ChrgBr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | ChargeBearer &lt;ChrgBr&gt; |
| Nome no Brasil | participanteTarifado |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Specifies which party/parties will bear the charges associated with the processing of the payment transaction. |
| Comentários | Especifica qual parte / partes arcará(ão) com as cobranças associadas ao processamento da instrução de devolução. |
| Regra para o Brasil | Campo obrigatório. Deve ser preenchido com a opção estabelecida na tabela de domínios. |

### Linha 15 · ReturnReasonInformation &lt;RtrRsnInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | ReturnReasonInformation &lt;RtrRsnInf&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 16 · Reason &lt;Rsn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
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

### Linha 17 · Code &lt;Cd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Code &lt;Cd&gt; |
| Nome no Brasil | codigoDevolucao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Provides detailed information on the return reason. |
| Comentários | Conjunto de elementos que fornece informações detalhadas sobre o motivo da devolução. |
| Regra para o Brasil | Campo obrigatório. Deve ser preenchido com os códigos de erros estabelecidos na tabela de domínios. |

### Linha 18 · AdditionalInformation &lt;AddtlInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | AdditionalInformation &lt;AddtlInf&gt; |
| Nome no Brasil | motivoDevolucao |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 105 caracteres alfanuméricos |
| Definição | Further details on the return reason. |
| Comentários | Descrição adicional do motivo da devolução. |
| Regra para o Brasil | Campo opcional de texto livre até 105 caracteres. |

### Linha 19 · OriginalTransactionReference &lt;OrgnlTxRef&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | OriginalTransactionReference &lt;OrgnlTxRef&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 20 · RemittanceInformation &lt;RmtInf&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 21 · Unstructured &lt;Ustrd&gt;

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
| Comentários | Conjunto de elementos usado para envio de informações entre usuário pagador e usuário recebedor. |
| Regra para o Brasil | Campo opcional com preenchimento livre até 140 caracteres. Deve obrigatoriamente ser preenchido sempre que o usuário debitado acrescentar algum texto descritivo na ordem de devolução. |

### Linha 22 · DebtorAgent &lt;DbtrAgt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | DebtorAgent &lt;DbtrAgt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 23 · FinancialInstitutionIdentification &lt;FinInstnId&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 24 · ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 25 · MemberIdentification &lt;MmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | MemberIdentification &lt;MmbId&gt; |
| Nome no Brasil | participanteDoUsuarioPagador |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Financial institution servicing an account for the debtor.<br>Specifies the details to identify a financial institution |
| Comentários | Conjunto de elementos usado para identificar o participante emissor da ordem de devolução - participante no qual o usuário que comandou a devolução detém a conta transacional. Caso o participante emissor da ordem de devolução seja Participante Indireto do SPI, a busca da identificação do seu Liquidante será realizada por procedimento do SPI. |
| Regra para o Brasil | Deve ser preenchido com o ISPB do participante direto ou indireto do SPI, conforme o caso, no qual o usuário a ser debitado da ordem de devolução detém a conta transacional. |

### Linha 26 · CreditorAgent &lt;CdtrAgt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | CreditorAgent &lt;CdtrAgt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 27 · FinancialInstitutionIdentification &lt;FinInstnId&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 28 · ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 29 · MemberIdentification &lt;MmbId&gt;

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
| Definição | Financial institution servicing an account for the creditor.<br>Specifies the details to identify a financial institution |
| Comentários | Conjunto de elementos usado para identificar o participante destinatário da ordem de devolução - participante no qual o usuário que será creditado pela devolução detém a conta transacional. Caso o participante destinatário da ordem de devolução seja Participante Indireto do SPI, a busca da identificação do seu Liquidante será realizada por procedimento do SPI. |
| Regra para o Brasil | Deve ser preenchido com o ISPB do participante direto ou indireto do SPI, conforme o caso, no qual o usuário a ser creditado da ordem de devolução detém a conta transacional. |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

### Linha 3 · CLRG

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;SttlmInf&gt; SettlementInformation<br>        &lt;SttlmMtd&gt; SettlementMethod |
| Código | CLRG |
| Nome | ClearingSystem |
| Descrição | Settlement is done through a payment clearing system. |
| Comentários | Método de liquidação por intermédio do sistema de pagamentos instantâneos (SPI) |
| Fonte de referência | SettlementMethod1Code |

### Linha 4 · BRL

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInf&gt; TransactionInformation<br>        &lt;RtrdIntrBkSttlmAmt&gt; ReturnedInterbankSettlementAmount<br>                &lt;Ccy&gt; |
| Código | BRL |
| Nome | Brazilian Real |
| Descrição | Real (R$) |
| Comentários |  |
| Fonte de referência | ActiveCurrencyCode |

### Linha 5 · HIGH

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInf&gt; TransactionInformation<br>        &lt;SttlmPrty&gt; SettlementPriority |
| Código | HIGH |
| Nome | High |
| Descrição | Priority level is high. |
| Comentários | Liquidação Prioritária. Deve ser utilizado quando o usuário recebedor do pagamento original solicita o envio imediato da devolução. |
| Fonte de referência | Priority3Code |

### Linha 6 · NORM

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInf&gt; TransactionInformation<br>        &lt;SttlmPrty&gt; SettlementPriority |
| Código | NORM |
| Nome | Normal |
| Descrição | Priority level is normal. |
| Comentários | Liquidação Não Prioritária. Deve ser utilizado quando o usuário recebedor do pagamento original solicita que o envio da devolução seja postergado ou quando o PSP emissor da ordem de devolução necessita, justificadamente, atrasar a devolução dos valores do pagamento devido aos processos internos de prevenção à fraude. |
| Fonte de referência |  |

### Linha 7 · SLEV

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInf&gt; TransactionInformation<br>        &lt;ChrgBr&gt; ChargeBearer |
| Código | SLEV |
| Nome | FollowingServiceLevel |
| Descrição | Charges are to be applied following the rules agreed in the service level and/or scheme. |
| Comentários | As cobranças devem ser aplicadas de acordo com as regras acordadas no nível de serviço. |
| Fonte de referência | ChargeBearerType1Code |

### Linha 8 · BE08

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInf&gt; TransactionInformation<br>        &lt;RtrRsnInf&gt; ReturnReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | BE08 |
| Nome | BankError |
| Descrição | Returned as a result of a bank error. |
| Comentários | Devolução de pagamento iniciada pelo participante do usuário recebedor no âmbito do Mecanismo Especial de Devolução. Deve ser preenchido sempre que uma solicitação de devolução for iniciada pelo participante do usuário pagador com o motivo falha operacional do PSP do pagador ou sempre que a devolução for iniciada pelo participante do usuário recebedor por falha operacional em seus próprios sistemas. |
| Fonte de referência | ExternalReturnReason1Code |

### Linha 9 · FR01

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInf&gt; TransactionInformation<br>        &lt;RtrRsnInf&gt; ReturnReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | FR01 |
| Nome | Fraud |
| Descrição | Returned as a result of fraud. |
| Comentários | Devolução de pagamento, iniciada pelo participante do usuário recebedor no âmbito do Mecanismo Especial de Devolução, motivada por fundada suspeita de fraude. Deve ser preenchido sempre que uma solicitação de devolução for iniciada pelo participante do usuário pagador com o motivo fundada suspeita de fraude ou sempre que a devolução for iniciada pelo participante do usuário recebedor por fundada suspeita de fraude. |
| Fonte de referência |  |

### Linha 10 · MD06

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInf&gt; TransactionInformation<br>        &lt;RtrRsnInf&gt; ReturnReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | MD06 |
| Nome | RefundRequestByEndCustomer |
| Descrição | Return of funds requested by end customer |
| Comentários | Devolução de pagamento solicitado pelo usuário recebedor. |
| Fonte de referência |  |

### Linha 11 · SL02

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TxInf&gt; TransactionInformation<br>        &lt;RtrRsnInf&gt; ReturnReasonInformation<br>                &lt;Rsn&gt; Reason<br>                                &lt;Cd&gt; Code |
| Código | SL02 |
| Nome | SpecificServiceOfferedByCreditorAgent |
| Descrição | Due to specific service offered by the Creditor Agent |
| Comentários | Devolução de pagamento solicitada pelo usuário recebedor motivada por um erro na transação ou desacordo entre as partes relacionados ao Pix Saque ou ao Pix Troco. |
| Fonte de referência |  |

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | pacs.004&#95;SPI&#95;1&#95;msg.xml |
| 3 | pacs.004&#95;SPI&#95;10&#95;msg.xml |
