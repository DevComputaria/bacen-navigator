# camt.052 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/CAMT052.xlsx) · [YAML](camt.052.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `camt.052.001.08`

[XSD SPI 1.3](../xsd/camt.052.spi.1.3.xsd)

## camt.052

### Linha 2 · &lt;BkToCstmrAcctRpt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;BkToCstmrAcctRpt&gt; |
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
| Regra para o Brasil | Deve ser preenchido no formato padrão Mxxxxxxxxkkkkkkkkkkkkkkkkkkkkkkk (32 caracteres; case sensitive, isso é, diferencia letras maiúsculas e minúsculas). Considerando que:<br>- M: fixo (1 caractere); <br>- xxxxxxxx:  ISPB do emissor da mensagem  (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br>- kkkkkkkkkkkkkkkkkkkkkkk:  23 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9{23}&#93;;<br>O participante direto do SPI deve garantir que o &lt;MsgId&gt; gerado por ele seja único, não se repetindo em qualquer outra mensagem enviada ao sistema. |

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

### Linha 6 · Report &lt;Rpt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | Report &lt;Rpt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;1..&#42;&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Reports on a cash account. |
| Comentários | Informações sobre o relatório de lançamentos. |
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
| Definição | Unique identification, as assigned by the account servicer, to unambiguously identify the account report. |
| Comentários | Identificação do relatório. |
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
| Regra para o Brasil | Preenchido com o ISPB do participante direto do SPI solicitante da consulta. |

### Linha 12 · TransactionsSummary &lt;TxsSummry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | TransactionsSummary &lt;TxsSummry&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides summary information on entries. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 13 · TotalEntries &lt;TtlNtries&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | TotalEntries &lt;TtlNtries&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the total number and sum of debit and credit entries. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 14 · NumberOfEntries &lt;NbOfNtries&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | NumberOfEntries &lt;NbOfNtries&gt; |
| Nome no Brasil | quantidadeLancamentos |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 15 caracteres numéricos |
| Definição | Number of individual entries included in the report. |
| Comentários | Especifica a quantidade de registros do arquivo. |
| Regra para o Brasil | No caso de não haver lançamentos no período solicitado, o campo quantidadeLancamentos (&lt;NbOfNtries&gt;) será preenchido com o valor "0" (zero). |

### Linha 15 · AdditionalReportInformation &lt;AddtlRptInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | AdditionalReportInformation &lt;AddtlRptInf&gt; |
| Nome no Brasil | hashArquivoGerado |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 500 caracteres alfanuméricos |
| Definição | Further details of the account report. |
| Comentários | Nome do arquivo gerado com a relação dos lançamentos. |
| Regra para o Brasil | Campo obrigatório. Preenchido com o nome do arquivo gerado com a relação de lançamentos. O nome do arquivo equivale ao HASH do seu conteúdo, devendo, dessa forma ser utilizado para a verificação de sua autenticidade. |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

Sem registros de domínio nesta aba.

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | camt.052&#95;msg.xml |
| 3 | DemonstRCO.csv |
| 4 | TotalRCO.csv |

## arquivo Demonstrativo RCO CSV

### Linha 2 · ReportingPeriod &lt;RptgPrd&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | ReportingPeriod &lt;RptgPrd&gt; |
| Nome no Brasil | periodoReferencia |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Date |
| Tamanho no Brasil | YYYY-MM |
| Definição | Ano e mês do período de referência do demonstrativo. |

### Linha 3 · DebtorAgent &lt;DbtrAgt&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | DebtorAgent &lt;DbtrAgt&gt; |
| Nome no Brasil | participanteDoUsuarioPagador |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Código ISPB identificador do participante direto ou indireto do SPI que é o provedor de conta transacional do usuário pagador (sacador). |

### Linha 4 · DebtorFinancialInstitutionIdentification &lt;DbtrFinInstnId&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | DebtorFinancialInstitutionIdentification &lt;DbtrFinInstnId&gt; |
| Nome no Brasil | liquidanteDoParticipanteDoUsuarioPagador |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Código ISPB identificador do liquidante do participante provedor de conta transacional do usuário pagador (sacador), caso o provedor de conta seja participante indireto no SPI, ou o ISPB do próprio provedor de conta caso este seja participante direto no SPI. |

### Linha 5 · Issuer &lt;Issr&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | Issuer &lt;Issr&gt; |
| Nome no Brasil | facilitadorDoServicoDeSaque |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Código ISPB do facilitador do serviço de saque que mantém relação contratual para a facilitação desses serviços com o agente de saque |

### Linha 6 · IssuerAgent &lt;IssrAgt&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | IssuerAgent &lt;IssrAgt&gt; |
| Nome no Brasil | liquidanteDoFacilitadorDoServicoDeSaque |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Código ISPB do liquidante no SPI do facilitador de serviço de saque que mantém relação contratual para a facilitação desses serviços com o agente de saque, caso o facilitador de serviço seja participante indireto no SPI, ou o ISPB do próprio facilitador de serviço caso este seja participante direto no SPI. |

### Linha 7 · CreditorAgent &lt;CdtrAgt&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | CreditorAgent &lt;CdtrAgt&gt; |
| Nome no Brasil | participanteDoUsuarioRecebedor |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Código ISPB do participante recebedor do agente de saque. |

### Linha 8 · CreditorFinancialInstitutionIdentification &lt;CdtrFinInstnId&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | CreditorFinancialInstitutionIdentification &lt;CdtrFinInstnId&gt; |
| Nome no Brasil | liquidanteDoParticipanteDoUsuarioRecebedor |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Código ISPB do liquidante no SPI do participante recebedor do agente de saque, caso o prestador de serviço seja participante indireto no SPI, ou o ISPB do próprio  participante recebedor do agente de saque caso este seja participante direto no SPI. |

### Linha 9 · NumberOfTransactionsTypeAGFSS &lt;NbOfTxsTpAGFSS&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | NumberOfTransactionsTypeAGFSS &lt;NbOfTxsTpAGFSS&gt; |
| Nome no Brasil | quantidadeSaquesModAGFSS |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Text |
| Tamanho no Brasil | Máximo 15 caracteres numéricos |
| Definição | Quantidade agregada de Pix com finalidade de saque ou de troco, quando o facilitador de serviço de saque facilita diretamente o serviço. |

### Linha 10 · AmountTypeAGFSS &lt;AmtTpAGFSS&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | AmountTypeAGFSS &lt;AmtTpAGFSS&gt; |
| Nome no Brasil | valorTotalModAGFSS |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Amount |
| Tamanho no Brasil | Valor:  Máximo 18 caracteres numéricos (2 casas decimais separados por ponto) |
| Definição | Valor financeiro agregado do ressarcimento de custos operacionais incidente sobre Pix com finalidade de saque ou de troco, quando o facilitador de serviço de saque facilita diretamente o serviço. |

### Linha 11 · NumberOfTransactionsTypeAGTEC &lt;NbOfTxsTpAGTEC&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | NumberOfTransactionsTypeAGTEC &lt;NbOfTxsTpAGTEC&gt; |
| Nome no Brasil | quantidadeSaquesModAGTEC |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Text |
| Tamanho no Brasil | Máximo 15 caracteres numéricos |
| Definição | Quantidade agregada de Pix com finalidade de saque ou de troco, quando o agente de saque for estabelecimento comercial. |

### Linha 12 · AmountTypeAGTEC &lt;AmtTpAGTEC&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | AmountTypeAGTEC &lt;AmtTpAGTEC&gt; |
| Nome no Brasil | valorTotalModAGTECFss |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Amount |
| Tamanho no Brasil | Valor:  Máximo 18 caracteres numéricos (2 casas decimais separados por ponto) |
| Definição | Valor financeiro agregado do ressarcimento de custos operacionais incidente sobre Pix com finalidade de saque ou de troco quando o agente de saque for estabelecimento comercial, para ressarcir o facilitador de serviço de saque. |

### Linha 13 · AmountTypeAGTECRec &lt;AmtTpAGTECRec&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | AmountTypeAGTECRec &lt;AmtTpAGTECRec&gt; |
| Nome no Brasil | valorTotalModAGTECRec |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Amount |
| Tamanho no Brasil | Valor:  Máximo 18 caracteres numéricos (2 casas decimais separados por ponto) |
| Definição | Valor financeiro agregado do ressarcimento de custos operacionais incidente sobre Pix com finalidade de saque ou de troco, quando o agente de saque for estabelecimento comercial, para ressarcir o participante do Pix provedor de conta transacional do agente de saque. |

### Linha 14 · NumberOfTransactionsTypeAGTOT &lt;NbOfTxsTpAGTOT&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | NumberOfTransactionsTypeAGTOT &lt;NbOfTxsTpAGTOT&gt; |
| Nome no Brasil | quantidadeSaquesModAGTOT |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Text |
| Tamanho no Brasil | Máximo 15 caracteres numéricos |
| Definição | Quantidade agregada de Pix com finalidade de saque ou de troco, quando o agente de saque for outra espécie de pessoa jurídica que tenha como atividade principal ou secundária a prestação de serviços auxiliares a serviços financeiros ou afins ou correspondente no País |

### Linha 15 · AmountTypeAGTOT &lt;AmtTpAGTOT&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | AmountTypeAGTOT &lt;AmtTpAGTOT&gt; |
| Nome no Brasil | valorTotalModAGTOT |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Amount |
| Tamanho no Brasil | Valor:  Máximo 18 caracteres numéricos (2 casas decimais separados por ponto) |
| Definição | Valor financeiro agregado do ressarcimento de custos operacionais incidente sobre Pix com finalidade de saque ou de troco, quando o agente de saque for outra espécie de pessoa jurídica que tenha como atividade principal ou secundária a prestação de serviços auxiliares a serviços financeiros ou afins ou correspondente no País. |

### Linha 16 · Sem identificação

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 |  |
| Nome no Brasil |  |
| Mult. Brasil |  |
| Type |  |
| Tamanho no Brasil |  |
| Definição |  |

### Linha 17 · Considerações sobre o formato do arquivo:<br>Padrão CSV (Comma Separated Values), conforme RFC 4180. Definição:			 https://www.ietf.org/rfc/rfc4180.txt<br>Identificação dos campos na primeira linha, conforme item 3 da RFC 4180

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | Considerações sobre o formato do arquivo:<br>Padrão CSV (Comma Separated Values), conforme RFC 4180. Definição:			 https://www.ietf.org/rfc/rfc4180.txt<br>Identificação dos campos na primeira linha, conforme item 3 da RFC 4180 |
| Nome no Brasil |  |
| Mult. Brasil |  |
| Type |  |
| Tamanho no Brasil |  |
| Definição |  |

## arquivo rel. lançamentos CSV

### Linha 2 · Account Identification &lt;AcctId&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | Account Identification &lt;AcctId&gt; |
| Nome no Brasil | participanteDireto |
| Mult. Brasil | &#91;0..1&#93; |
| Type | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Preenchido com o ISPB do participante direto do SPI que está solicitando a consulta. |

### Linha 3 · Amount &lt;Amt&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | Amount &lt;Amt&gt; |
| Nome no Brasil | valor |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Amount |
| Tamanho no Brasil | Valor:  Máximo 18 caracteres numéricos (2 casas decimais separados por ponto) |
| Definição | Valor do lançamento. |

### Linha 4 · CreditDebitIndicator &lt;CdtDbtInd&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | CreditDebitIndicator &lt;CdtDbtInd&gt; |
| Nome no Brasil | creditoOuDebito |
| Mult. Brasil | &#91;1..1&#93; |
| Type | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Lançamento à crédito (CRDT) ou lançamento à débito (DBIT). |

### Linha 5 · StatusCode &lt;StsCd&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | StatusCode &lt;StsCd&gt; |
| Nome no Brasil | situacaoDaTransacao |
| Mult. Brasil | &#91;1..1&#93; |
| Type | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Status do lançamento. Será preenchido com uma das seguintes opções:<br><br>a - 'BOOK', quando a transação for  liquidada e contabilizada; ou<br><br>b - 'INFO', quando a transação for não liquidada. Registro somente para informação. |

### Linha 6 · BookingDate &lt;BookgDt&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | BookingDate &lt;BookgDt&gt; |
| Nome no Brasil | dataContabil |
| Mult. Brasil | &#91;0..1&#93; |
| Type | Datetime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição | Data da contabilização do pagamento instantâneo ou da remuneração da Conta PI que se encontram liquidados. |

### Linha 7 · ValueDate &lt;ValDt&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | ValueDate &lt;ValDt&gt; |
| Nome no Brasil | dataHoraSituacao |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Datetime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição | Data e o horário em que o pagamento foi liquidado pelo SPI ou rejeitado por uma regra de negócio, ou relativa ao momento do registro na Conta PI de uma operação de provimento de liquidez ou de remuneração da Conta PI. |

### Linha 8 · InstructionIdentification &lt;InstrId&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | InstructionIdentification &lt;InstrId&gt; |
| Nome no Brasil | IdInstrucao |
| Mult. Brasil | &#91;0..1&#93; |
| Type | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Se estiver preenchido, conterá o idOperacao (&lt;RtrId&gt;) constante da mensagem que originou o lançamento. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 9 · EndToEndIdentification &lt;EndToEndId&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | EndToEndIdentification &lt;EndToEndId&gt; |
| Nome no Brasil | idFimAFim |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Será preenchido com uma das seguintes opções:<br>a - idFimAFim (&lt;EndToEndId&gt;) quando o lançamento envolver um pagamento; <br>                                                                                                                                                                                                                                                <br>b - idFimAFim (&lt;OrgnlEndToEndId&gt;) quando o lançamento for uma devolução; ou<br><br>c - Identificador gerado pelo SPI nas movimentações envolvendo: <br>   &#42; Aportes e retiradas, solicitados ao STR;<br>   &#42; Linhas de redesconto, solicitadas ao Selic; ou <br>   &#42; Crédito de remuneração da Conta PI. <br>   No formato padrão L00038166yyyyMMddHHmmkkkkkkkkkkk (32 caracteres), sendo:<br>              &#42; L - fixo (1 caractere); <br>              &#42; "00038166" - fixo (8 caracteres numéricos &#91;0-9&#93;); identificação do Banco Central do Brasil;<br>              &#42; yyyyMMddHHmm - data, hora e minuto (12 caracteres), seguindo o horário UTC, de processamento da operação pelo SPI; e<br>              &#42; kkkkkkkkkkk - sequencial gerado pelo SPI. |

### Linha 10 · ClearingSystemReference &lt;ClrSysRef&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | ClearingSystemReference &lt;ClrSysRef&gt; |
| Nome no Brasil | numeroControleSTR |
| Mult. Brasil | &#91;0..1&#93; |
| Type | Text |
| Tamanho no Brasil | 20 caracteres alfanuméricos |
| Definição | Se estiver preenchido, conterá o número de controle gerado no STR nos lançamentos de aporte/retirada e linha de redesconto no SPI. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 11 · InitiatingParty &lt;InitgPty&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | InitiatingParty &lt;InitgPty&gt; |
| Nome no Brasil | cnpjIniciadorPagamento |
| Mult. Brasil | &#91;0..1&#93; |
| Type | Text |
| Tamanho no Brasil | 14 caracteres alfanuméricos |
| Definição | Se estiver preenchido, conterá o cnpjIniciadorPagamento (&lt;InitgPty&gt;&lt;Id&gt;) constante da mensagem que originou o lançamento. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId). |

### Linha 12 · DebtorAgent &lt;DbtrAgt&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | DebtorAgent &lt;DbtrAgt&gt; |
| Nome no Brasil | participanteDoUsuarioPagador |
| Mult. Brasil | &#91;0..1&#93; |
| Type | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Se estiver preenchido, conterá o participanteDoUsuarioPagador (&lt;DbtrAgt&gt;&lt;MmbId&gt;) constante da mensagem que originou o lançamento. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 13 · CreditorAgent &lt;CdtrAgt&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | CreditorAgent &lt;CdtrAgt&gt; |
| Nome no Brasil | participanteDoUsuarioRecebedor |
| Mult. Brasil | &#91;0..1&#93; |
| Type | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Se estiver preenchido, conterá o participanteDoUsuarioRecebedor (&lt;CdtrAgt&gt;&lt;MmbId&gt;) constante da mensagem que originou o lançamento. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 14 · ProprietaryAgentType &lt;PrtryAgtTp&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | ProprietaryAgentType &lt;PrtryAgtTp&gt; |
| Nome no Brasil | tipoAgente |
| Mult. Brasil | &#91;0..1&#93; |
| Type | Text |
| Tamanho no Brasil | Máximo 35 caracteres alfanuméricos |
| Definição | Se estiver preenchido, conterá uma das seguintes opções :<br><br>a - 'ContraparteSTR', caso o lançamento detalhado seja um aporte ou uma retirada da Conta PI; <br><br>b - 'ContraparteSelic', caso o lançamento detalhado seja relativo à linha de redesconto; ou<br><br>c-  'ContraparteSPI', caso o lançamento detalhado seja relativo à remuneração da Conta PI. |

### Linha 15 · ProprietaryAgent &lt;PrtryAgt&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | ProprietaryAgent &lt;PrtryAgt&gt; |
| Nome no Brasil | ISPBOrigemLancamento |
| Mult. Brasil | &#91;0..1&#93; |
| Type | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Se estiver preenchido, conterá uma das seguintes opções: <br><br>a - ISPB da contraparte no STR relacionada ao aporte/retirada na Conta PI, sempre que o lançamento detalhado for um aporte ou uma retirada da Conta PI via STR;<br><br>b - ISPB do Banco Central do Brasil , 00038166", no caso de lançamento da linha de redesconto ou de remuneração da Conta PI. |

### Linha 16 · MessageNameIdentification &lt;MsgNmId&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | MessageNameIdentification &lt;MsgNmId&gt; |
| Nome no Brasil | nomeMensagemOrigem |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Text |
| Tamanho no Brasil | Máximo 35 caracteres alfanuméricos |
| Definição | Preenchido com o código da mensagem que originou o lançamento. Por exemplo, PACS008, LPI0001, SEL1009, CAMT.053. |

### Linha 17 · ServiceLevel &lt;SvcLvl&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | ServiceLevel &lt;SvcLvl&gt; |
| Nome no Brasil | tipoPrioridadePagamento |
| Mult. Brasil | &#91;0..1&#93; |
| Type | Text |
| Tamanho no Brasil | 6 caracteres alfanuméricos |
| Definição | Se estiver preenchido, conterá a tipoPrioridadePagamento (&lt;SvcLvl&gt;&lt;Prtry&gt;) constante da mensagem que originou o lançamento. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 18 · Purpose &lt;Purp&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | Purpose &lt;Purp&gt; |
| Nome no Brasil | finalidadeDaTransacao |
| Mult. Brasil | &#91;0..1&#93; |
| Type | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Se estiver preenchido, conterá a finalidadeDaTransacao (&lt;Purp&gt;&lt;Cd&gt;) constante da mensagem que originou o lançamento. Para regras, vide mensagem referenciada no campo nomeMensagemOrigem (&lt;MsgNmId&gt;). |

### Linha 19 · Sem identificação

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 |  |
| Nome no Brasil |  |
| Mult. Brasil |  |
| Type |  |
| Tamanho no Brasil |  |
| Definição |  |

### Linha 20 · Considerações sobre o formato do arquivo:<br>Padrão CSV (Comma Separated Values), conforme RFC 4180. Definição:			 https://www.ietf.org/rfc/rfc4180.txt<br>Identificação dos campos na primeira linha, conforme item 3 da RFC 4180

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | Considerações sobre o formato do arquivo:<br>Padrão CSV (Comma Separated Values), conforme RFC 4180. Definição:			 https://www.ietf.org/rfc/rfc4180.txt<br>Identificação dos campos na primeira linha, conforme item 3 da RFC 4180 |
| Nome no Brasil |  |
| Mult. Brasil |  |
| Type |  |
| Tamanho no Brasil |  |
| Definição |  |

## arquivo Total RCO CSV

### Linha 2 · ReportingPeriod &lt;RptgPrd&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | ReportingPeriod &lt;RptgPrd&gt; |
| Nome no Brasil | periodoReferencia |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Date |
| Tamanho no Brasil | YYYY-MM |
| Definição | Ano e mês do período de referência do total. |

### Linha 3 · Account Identification &lt;AcctId&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | Account Identification &lt;AcctId&gt; |
| Nome no Brasil | participanteDireto |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Código ISPB do participante que está solicitando o arquivo |

### Linha 4 · CounterpartyAccountIdentification &lt;CtrAcctId&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | CounterpartyAccountIdentification &lt;CtrAcctId&gt; |
| Nome no Brasil | contraparte |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Código ISPB da contraparte |

### Linha 5 · InterbankSettlementAmount &lt;IntrBkSttlmAmt&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | InterbankSettlementAmount &lt;IntrBkSttlmAmt&gt; |
| Nome no Brasil | valor |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Amount |
| Tamanho no Brasil | Valor:  Máximo 18 caracteres numéricos (2 casas decimais separados por ponto) |
| Definição | Valor financeiro agregado do ressarcimento de custos operacionais incidente sobre Pix com finalidade de saque ou de troco. Valores positivos indicam necessidade de pagamento e valores negativos indicam recebimento. |

### Linha 6 · CodigoIdentificadorTransferencia &lt;CodIdentdTrasnf&gt;

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | CodigoIdentificadorTransferencia &lt;CodIdentdTrasnf&gt; |
| Nome no Brasil | identificadorSTR |
| Mult. Brasil | &#91;1..1&#93; |
| Type | Text |
| Tamanho no Brasil | 1 a 25 caracteres alfanuméricos |
| Definição | Código identificador único gerado para cada par de participantes. Esse código deverá ser informado no campo ?Código Identificador Transferência &lt;CodIdentdTrasnf&gt;? da mensagem de transferência do Grupo de Serviços STR ou do Grupo de Serviços PAG que será utiliza no pagamento do RCO pelo participante provedor de conta transacional do usuário pagador. |

### Linha 7 · Sem identificação

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 |  |
| Nome no Brasil |  |
| Mult. Brasil |  |
| Type |  |
| Tamanho no Brasil |  |
| Definição |  |

### Linha 8 · Considerações sobre o formato do arquivo:<br>Padrão CSV (Comma Separated Values), conforme RFC 4180. Definição:			 https://www.ietf.org/rfc/rfc4180.txt<br>Identificação dos campos na primeira linha, conforme item 3 da RFC 4180

| Coluna | Valor |
| --- | --- |
| MessageElement/BuildingBlock correspondente na ISO20022 | Considerações sobre o formato do arquivo:<br>Padrão CSV (Comma Separated Values), conforme RFC 4180. Definição:			 https://www.ietf.org/rfc/rfc4180.txt<br>Identificação dos campos na primeira linha, conforme item 3 da RFC 4180 |
| Nome no Brasil |  |
| Mult. Brasil |  |
| Type |  |
| Tamanho no Brasil |  |
| Definição |  |
