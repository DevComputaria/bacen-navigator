# camt.060 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/CAMT060.xlsx) · [YAML](camt.060.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `camt.060.001.05`

[XSD SPI 1.9](../xsd/camt.060.spi.1.9.xsd)

## camt.060

### Linha 2 · &lt;AcctRptgReq&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;AcctRptgReq&gt; |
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
| Comentários | Data e hora de criação da mensagem pelo participante durante o processo de emissão ao sistema de liquidação, ou data e hora de criação da mensagem pelo sistema de liquidação durante o processo de emissão ao participante. |
| Regra para o Brasil | Deve ser preenchido no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z') |

### Linha 6 · ReportingRequest &lt;RptgReq&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | ReportingRequest &lt;RptgReq&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Set of elements used to provide further details on the reporting request. |
| Comentários | Conjunto de elementos utilizado para fornecer detalhes sobre a consulta solicitada. |
| Regra para o Brasil |  |

### Linha 7 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | idOriginal |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 32 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by the account owner, to unambiguously identify the account reporting request |
| Comentários | Identificação única do evento a ser consultado. |
| Regra para o Brasil | Campo opcional. Deve ser preenchido somente nos casos de solicitação de detalhes de lançamento específico (camt.054) com uma das seguintes opções:                                                                                                                                                               - idFimAFim (&lt;EndToEndId&gt;), quando a transação a ser consultada envolver um pagamento (32 caracteres alfanuméricos);                                                                                                                                                                                                                                                                     - idOperacao (&lt;RtrId&gt;), quando a transação a ser consultada for uma devolução (32 caracteres alfanuméricos); ou                                                                                                                                                    - numeroControleSTR (&lt;NumCtrlSTR&gt;), quando a transação a ser consultada for um aporte/retirada e linha de redesconto no SPI (20 caracteres alfanuméricos). |

### Linha 8 · RequestedMessageNameIdentification &lt;ReqdMsgNmId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | RequestedMessageNameIdentification &lt;ReqdMsgNmId&gt; |
| Nome no Brasil | tipoConsulta |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Specifies the type of the requested reporting message. |
| Comentários | Tipo de mensagem de consulta |
| Regra para o Brasil | O campo deve ser preenchido com as opções estabelecidas na tabela de domínios. |

### Linha 9 · AccountOwner &lt;AcctOwnr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | AccountOwner &lt;AcctOwnr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Party that legally owns the account. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 10 · Agent &lt;Agt&gt;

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

### Linha 11 · FinancialInstitutionIdentification &lt;FinInstnId&gt;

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
| Definição | Unique and unambiguous identification of a financial institution, as assigned under na internationally recognised or proprietary identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 12 · ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt;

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

### Linha 13 · MemberIdentification &lt;MmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | MemberIdentification &lt;MmbId&gt; |
| Nome no Brasil | participanteDireto |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Identification of a member of a clearing system. |
| Comentários | Conjunto de elementos usados para identificar o participante direto do SPI, titular da conta PI. |
| Regra para o Brasil | O campo deve ser preenchido com ISPB do participante direto do SPI, titular da conta PI. |

### Linha 14 · ReportingPeriod &lt;RptgPrd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | ReportingPeriod &lt;RptgPrd&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the requested reporting period. |
| Comentários | Conjunto de elementos usado para especificar o período da consulta. |
| Regra para o Brasil | Bloco de elementos opcional. Não deve ser  preenchido para consulta de saldo referente ao momento da última atualização de saldo da instituição pelo SPI. Preenchimento obrigatório para solicitações de saldo de fechamento de um dia, de informações sobre a remuneração da Conta PI, ou de arquivos do tipo 'REL', 'TRD' e 'TRT'. |

### Linha 15 · FromToDate &lt;FrToDt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | FromToDate &lt;FrToDt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies a date range. |
| Comentários |  |
| Regra para o Brasil | Data no formato padrão YYYY-MM-DD. |

### Linha 16 · FromDate &lt;FrDt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | FromDate &lt;FrDt&gt; |
| Nome no Brasil | dataInicialResultado |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Date |
| Tamanho no Brasil | YYYY-MM-DD |
| Definição | Start date of the range. |
| Comentários | Data início da consulta. |
| Regra para o Brasil | Este campo é usado para:<br>- indicar a data do saldo de fechamento de um dia anterior (saldo calculado conforme o calendário do horário de Brasília);<br>- indicar a data em que ocorreu o crédito da remuneração da Conta PI, calculada nos termos da regulamentação em vigor;<br>- indicar a data inicial do período de uma relação de lançamentos (conforme calendário do horário UTC informado nos lançamentos); ou<br>- indicar o mês/ano de referência para os arquivos 'TRD' e 'TRT'. Nesses casos, deve ser informado sempre o primeiro dia do mês a ser consultado.<br><br>Data no formato padrão YYYY-MM-DD. |

### Linha 17 · ToDate &lt;ToDt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | ToDate &lt;ToDt&gt; |
| Nome no Brasil | dataFinalResultado |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Date |
| Tamanho no Brasil | YYYY-MM-DD |
| Definição | End date of the range. |
| Comentários | Data fim da consulta. |
| Regra para o Brasil | Este campo deve ser preenchido nas solicitações de relação de lançamentos para indicar a data final do período consultado, mesmo que seja igual à data inicial. O período máximo da relação de lançamentos é de 24 horas. Data no formato padrão YYYY-MM-DD (conforme calendário do horário UTC informado nos lançamentos).<br><br>O campo não deve ser preenchido para consultas de saldos e consultas de arquivo do tipo 'TRD' ou 'TRT'. |

### Linha 18 · FromToTime &lt;FrToTm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | FromToTime &lt;FrToTm&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies a time range. |
| Comentários |  |
| Regra para o Brasil | Horário no formato padrão UTC (hh:mm:ss.sssZ) |

### Linha 19 · FromTime &lt;FrTm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | FromTime &lt;FrTm&gt; |
| Nome no Brasil | horarioInicialResultado |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Time |
| Tamanho no Brasil | hh:mm:ss.sssZ |
| Definição | Time at which the time span starts. |
| Comentários | Hora início da consulta. |
| Regra para o Brasil | Este campo é usado para indicar o horário inicial do periodo da relação de lançamentos. O período máximo a ser consultado será de 24 horas. Horário no formato padrão UTC (hh:mm:ss.sssZ) |

### Linha 20 · ToTime &lt;ToTm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | ToTime &lt;ToTm&gt; |
| Nome no Brasil | horarioFinalResultado |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Time |
| Tamanho no Brasil | hh:mm:ss.sssZ |
| Definição | Time at which the time span ends. |
| Comentários | Hora fim da consulta. |
| Regra para o Brasil | Este campo é usado para indicar o horário final do periodo da relação de lançamentos. O período máximo a ser consultado será de 24 horas. Horário no formato padrão UTC (hh:mm:ss.sssZ) |

### Linha 21 · Type &lt;Tp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Type &lt;Tp&gt; |
| Nome no Brasil | tipoResultado |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Specifies whether all matching items need to be reported or only those items that are new or have changed since the last similar request was made. |
| Comentários | Especifica se todos os itens correspondentes precisam ser relatados ou somente aqueles que são novos ou foram alterados desde a última solicitação semelhante. |
| Regra para o Brasil | O campo deve ser preenchido com as opções estabelecidas na tabela de domínios. |

### Linha 22 · RequestedBalanceType &lt;ReqdBalTp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | RequestedBalanceType &lt;ReqdBalTp&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 23 · CodeOrProprietary &lt;CdOrPrtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | CodeOrProprietary &lt;CdOrPrtry&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 24 · Proprietary &lt;Prtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Proprietary &lt;Prtry&gt; |
| Nome no Brasil | tipoArquivoOuSolicitacao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 3 caracteres alfanuméricos |
| Definição | Provides details on the requested balance reporting. |
| Comentários | Especifica o tipo de arquivo ou de solicitação requisitada. |
| Regra para o Brasil | Deve ser preenchido com uma das opções estabelecidas na tabela de domínios, quando o tipo de mensagem de consulta &lt;ReqdMsgNmId&gt; for igual a camt.052 ou camt.053.<br><br>Os arquivos do tipo 'REL' devem ser buscados no caminho '/extrato' e os tipos 'TRD' e 'TRT' em '/rco'. |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

### Linha 3 · camt.052

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RptgReq&gt; ReportingRequest<br>        &lt;ReqdMsgNmId&gt; RequestedMessageNameIdentification |
| Código | camt.052 |
| Nome |  |
| Descrição | Participante Direto solicita a relação de lançamentos em Conta PI (REL) ou um dos arquivos referentes às transações com finalidade de saque ou de troco liquidadas no SPI (TRD e TRT) de um determinado período. |
| Comentários |  |
| Fonte de referência | ReqdMsgNmIdType |

### Linha 4 · camt.053

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RptgReq&gt; ReportingRequest<br>        &lt;ReqdMsgNmId&gt; RequestedMessageNameIdentification |
| Código | camt.053 |
| Nome |  |
| Descrição | Participante Direto solicita saldo em conta PI ou demonstrativo da remuneração da Conta PI de que trata a regulamentação em vigor. |
| Comentários |  |
| Fonte de referência |  |

### Linha 5 · camt.054

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RptgReq&gt; ReportingRequest<br>        &lt;ReqdMsgNmId&gt; RequestedMessageNameIdentification |
| Código | camt.054 |
| Nome |  |
| Descrição | Participante Direto solicita detalhamento de um lançamento específico. |
| Comentários |  |
| Fonte de referência |  |

### Linha 6 · ALLL

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RptgReq&gt; ReportingRequest<br>        &lt;RptgPrd&gt; ReportingPeriod<br>                &lt;Tp&gt; Type |
| Código | ALLL |
| Nome | All |
| Descrição | Specifies that the query requests that all matching items be returned. |
| Comentários | Todos os itens que contemplarem a solicitação serão retornados. |
| Fonte de referência | QueryType3Code |

### Linha 7 · CRE

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RptgReq&gt; ReportingRequest<br>        &lt;ReqdBalTp&gt; RequestedBalanceType<br>                &lt;CdOrPrtry&gt; CodeOrProprietary<br>                                &lt;Prtry&gt; Proprietary |
| Código | CRE |
| Nome |  |
| Descrição | Consulta do demonstrativo da remuneração da Conta PI. |
| Comentários |  |
| Fonte de referência | TipoArquivoOuSolicitacaoCode |

### Linha 8 · CSA

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RptgReq&gt; ReportingRequest<br>        &lt;ReqdBalTp&gt; RequestedBalanceType<br>                &lt;CdOrPrtry&gt; CodeOrProprietary<br>                                &lt;Prtry&gt; Proprietary |
| Código | CSA |
| Nome |  |
| Descrição | Consulta saldos em Conta PI. |
| Comentários |  |
| Fonte de referência |  |

### Linha 9 · REL

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RptgReq&gt; ReportingRequest<br>        &lt;ReqdBalTp&gt; RequestedBalanceType<br>                &lt;CdOrPrtry&gt; CodeOrProprietary<br>                                &lt;Prtry&gt; Proprietary |
| Código | REL |
| Nome |  |
| Descrição | Arquivo de relação de lançamentos em Conta PI. |
| Comentários |  |
| Fonte de referência |  |

### Linha 10 · TRD

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RptgReq&gt; ReportingRequest<br>        &lt;ReqdBalTp&gt; RequestedBalanceType<br>                &lt;CdOrPrtry&gt; CodeOrProprietary<br>                                &lt;Prtry&gt; Proprietary |
| Código | TRD |
| Nome |  |
| Descrição | Arquivo Demonstrativo RCO, contendo as transações Pix com finalidade de saque ou de troco liquidadas no SPI, agrupadas por modalidade de agente de saque e participantes envolvidos. |
| Comentários |  |
| Fonte de referência |  |

### Linha 11 · TRT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RptgReq&gt; ReportingRequest<br>        &lt;ReqdBalTp&gt; RequestedBalanceType<br>                &lt;CdOrPrtry&gt; CodeOrProprietary<br>                                &lt;Prtry&gt; Proprietary |
| Código | TRT |
| Nome |  |
| Descrição | Arquivo Total RCO com a posição líquida devedora ou credora de ressarcimento de custos operacionais do participante direto do SPI em relação a cada um dos demais participantes diretos do SPI. |
| Comentários |  |
| Fonte de referência |  |

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | camt.060&#95;SALDO&#95;DATA&#95;ANTERIOR&#95;msg.xml |
| 3 | camt.060&#95;SALDO&#95;MOMENTO&#95;msg.xml |
| 4 | camt.060&#95;SOLIC&#95;ARQUIVO&#95;TRD&#95;msg.xml |
| 5 | camt.060&#95;SOLIC&#95;LANCAMENTO&#95;msg.xml |
| 6 | camt.060&#95;SOLIC&#95;LANCAMENTO&#95;STR&#95;msg.xml |
| 7 | camt.060&#95;SOLIC&#95;REL&#95;LANCAMENTO&#95;msg.xml |
| 8 | camt.060&#95;SOLIC&#95;REMUNERACAO&#95;CONTA&#95;PI&#95;msg.xml |
