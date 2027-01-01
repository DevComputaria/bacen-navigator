# camt.025 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/CAMT025.xlsx) · [YAML](camt.025.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `camt.025.001.09`

[XSD SPI 1.0](../xsd/camt.025.spi.1.0.xsd)

## camt.025

### Linha 2 · &lt;Rct&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Rct&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 3 · &lt;MsgHdr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;MsgHdr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Common business identification for the message. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 4 · &lt;MsgId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;MsgId&gt; |
| Nome no Brasil | idMensagem |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Point to point reference, as assigned by the sender, to unambiguously identify the message. |
| Comentários | Identificação única de cada mensagem enviada. |
| Regra para o Brasil | Deve ser preenchido no formato padrão Mxxxxxxxxkkkkkkkkkkkkkkkkkkkkkkk (32 caracteres; case sensitive, isso é, diferencia letras maiúsculas e minúsculas). Considerando que:<br>- M: fixo (1 caractere); <br>- xxxxxxxx: ISPB do emissor da mensagem  (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br>- kkkkkkkkkkkkkkkkkkkkkkk:  23 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9&#93;{23}.<br><br>O participante direto do SPI deve garantir que o &lt;MsgId&gt; gerado por ele seja único, não se repetindo em qualquer outra mensagem enviada ao sistema. |

### Linha 5 · &lt;CreDtTm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;CreDtTm&gt; |
| Nome no Brasil | dataHoraCriacaoParaEmissao |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | DateTime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição | Date and time at which the message was created. |
| Comentários | Data e hora de criação da mensagem durante o processo de emissão ao participante. |
| Regra para o Brasil | Deve ser preenchido no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z'). |

### Linha 6 · &lt;RctDtls&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;RctDtls&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;1..&#42;&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Details of the receipt. |
| Comentários | Bloco do detalhamento da resposta. |
| Regra para o Brasil | Quantidade máxima de respostas a trck.002 por mensagem: &#91;1..500&#93;. |

### Linha 7 · &lt;OrgnlMsgId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;OrgnlMsgId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Identification of the original request message. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 8 · &lt;MsgId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;MsgId&gt; |
| Nome no Brasil | idMensagemOriginal |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Unambiguous identification of the original message to which the message refers. |
| Comentários | Identificação da mensagem de reporte original. |
| Regra para o Brasil | Preenchido com o idMensagem (&lt;MsgId&gt;) da mensagem trck.002 original. |

### Linha 9 · &lt;OrgnlPmtId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;OrgnlPmtId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Identification of the original transaction identification, when the request for which the receipt is generated is a payment transaction. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 10 · &lt;PrtryId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;PrtryId&gt; |
| Nome no Brasil | idInstrucaoOriginal |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Unique proprietary reference of the underlying payment instruction assigned by the system. |
| Comentários | Identificação única da instrução original. Esse número é usado em toda a cadeia de mensagens de uma ordem de pagamento ou de sua devolução. |
| Regra para o Brasil | Preenchido com uma das seguintes opções:<br>- o idFimAFim (&lt;EndToEndId&gt;) da mensagem  trck.002 original, caso a transação reportada for uma ordem de pagamento, ou;<br>- o idInstrucaoDevolucao (&lt;InstrId&gt;) da mensagem  trck.002 original,  caso a transação reportada for uma devolução de uma ordem de pagamento. |

### Linha 11 · &lt;ReqHdlg&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;ReqHdlg&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Gives the status of the request. |
| Comentários | Bloco de elementos do status da resposta da transação reportada. |
| Regra para o Brasil |  |

### Linha 12 · &lt;Sts&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Sts&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the status of the request, for example the result of the schema validation or a business processing result/error. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 13 · &lt;Cd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Cd&gt; |
| Nome no Brasil | situacaoDaTransacao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Request status, as published in an external request status code set. |
| Comentários | Especifica o status de uma transação, em um formato codificado. |
| Regra para o Brasil | Preenchido com uma das opções estabelecidas na tabela de domínios. |

### Linha 14 · &lt;StsRsn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;StsRsn&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides detailed information on the status reason. |
| Comentários | Bloco de elementos que fornece informações detalhadas sobre o motivo do status, caso o status não seja positivo. |
| Regra para o Brasil | Bloco opcional. <br>Preenchido, quando a situacaoDaTransacao (&lt;Sts&gt;&lt;Cd&gt;) for igual a 'RJCT'. |

### Linha 15 · &lt;Rsn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Rsn&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the reason for the status report. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 16 · &lt;Prtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Prtry&gt; |
| Nome no Brasil | codigoDeErro |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Reason for the status, in a proprietary form. |
| Comentários | Motivo de erro em um formato codificado. |
| Regra para o Brasil | Preenchido com os códigos de erros estabelecidas na tabela de domínios. |

### Linha 17 · &lt;AddtlInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;AddtlInf&gt; |
| Nome no Brasil | detalhamentoDoErro |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 105 caracteres alfanuméricos |
| Definição | Further details on the status reason. |
| Comentários | Informações complementares sobre o motivo de erro. |
| Regra para o Brasil | Campo opcional. <br>Preenchido com informações adicionais sobre o erro ocorrido. |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

### Linha 3 · ACPT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RctDtls&gt; <br>        &lt;ReqHdlg&gt; <br>                &lt;Sts&gt; <br>                                &lt;Cd&gt; |
| Código | ACPT |
| Nome | Accepted |
| Descrição | Message has been accepted. |
| Comentários | Mensagem foi Aceita. |
| Fonte de referência | ExternalRequestStatus1Code |

### Linha 4 · RJCT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RctDtls&gt; <br>        &lt;ReqHdlg&gt; <br>                &lt;Sts&gt; <br>                                &lt;Cd&gt; |
| Código | RJCT |
| Nome | Rejected |
| Descrição | Message has been rejected. |
| Comentários | Mensagem foi Rejeitada. |
| Fonte de referência |  |

### Linha 5 · AG01

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RctDtls&gt; <br>        &lt;ReqHdlg&gt; <br>                &lt;StsRsn&gt; <br>                                &lt;Rsn&gt; <br>                                                                &lt;Prtry&gt; |
| Código | AG01 |
| Nome | TransactionForbidden |
| Descrição | Transaction forbidden on this type of account (formerly NoAgreement) |
| Comentários | Não é permitido o reporte de ordem de pagamento ou devolução que envolva a transferência de recursos entre contas transacionais de participantes vinculados a diferentes participantes liquidantes no SPI (external transfer).<br>Participante que gera o Erro: GRAF |
| Fonte de referência | ProprietaryStatusReason1Code&#95;Camt025 |

### Linha 6 · AM01

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RctDtls&gt; <br>        &lt;ReqHdlg&gt; <br>                &lt;StsRsn&gt; <br>                                &lt;Rsn&gt; <br>                                                                &lt;Prtry&gt; |
| Código | AM01 |
| Nome | ZeroAmount |
| Descrição | Specified message amount is equal to zero |
| Comentários | Ordem de pagamento ou devolução com valor zero.<br>Participante que gera o Erro: GRAF |
| Fonte de referência |  |

### Linha 7 · AM18

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RctDtls&gt; <br>        &lt;ReqHdlg&gt; <br>                &lt;StsRsn&gt; <br>                                &lt;Rsn&gt; <br>                                                                &lt;Prtry&gt; |
| Código | AM18 |
| Nome | InvalidNumberOfTransactions |
| Descrição | Number of transactions is invalid or missing. Generic usage if cannot specify between group and payment information levels. |
| Comentários | Quantidade de transações inválida.<br>Participante que gera o Erro: GRAF |
| Fonte de referência |  |

### Linha 8 · DT02

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RctDtls&gt; <br>        &lt;ReqHdlg&gt; <br>                &lt;StsRsn&gt; <br>                                &lt;Rsn&gt; <br>                                                                &lt;Prtry&gt; |
| Código | DT02 |
| Nome | InvalidCreationDate |
| Descrição | Invalid creation date and time in Group Header (eg, historic date) |
| Comentários | Data e Hora do envio da mensagem inválida. <br>Participante que gera o Erro: GRAF |
| Fonte de referência |  |

### Linha 9 · ED05

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RctDtls&gt; <br>        &lt;ReqHdlg&gt; <br>                &lt;StsRsn&gt; <br>                                &lt;Rsn&gt; <br>                                                                &lt;Prtry&gt; |
| Código | ED05 |
| Nome | SettlementFailed |
| Descrição | Settlement of the transaction has failed |
| Comentários | Erro no processamento do pagamento instantâneo  (erro genérico).<br>Participante que gera o Erro: GRAF |
| Fonte de referência |  |

### Linha 10 · FF08

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RctDtls&gt; <br>        &lt;ReqHdlg&gt; <br>                &lt;StsRsn&gt; <br>                                &lt;Rsn&gt; <br>                                                                &lt;Prtry&gt; |
| Código | FF08 |
| Nome | InvalidEndToEndId |
| Descrição | End to End Id missing or invalid |
| Comentários | Identificador da operação mal formatado ou limite temporal para envio extrapolado.<br>Participante que gera o Erro: GRAF |
| Fonte de referência |  |

### Linha 11 · RC09

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RctDtls&gt; <br>        &lt;ReqHdlg&gt; <br>                &lt;StsRsn&gt; <br>                                &lt;Rsn&gt; <br>                                                                &lt;Prtry&gt; |
| Código | RC09 |
| Nome | InvalidDebtorClearingSystemMemberIdentifier |
| Descrição | Debtor ClearingSystemMember identifier is invalid or missing |
| Comentários | ISPB do participante do usuário pagador inválido ou inexistente.<br>Participante que gera o Erro: GRAF |
| Fonte de referência |  |

### Linha 12 · RC10

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RctDtls&gt; <br>        &lt;ReqHdlg&gt; <br>                &lt;StsRsn&gt; <br>                                &lt;Rsn&gt; <br>                                                                &lt;Prtry&gt; |
| Código | RC10 |
| Nome | InvalidCreditorClearingSystemMemberIdentifier |
| Descrição | Creditor ClearingSystemMember identifier is invalid or missing |
| Comentários | ISPB do participante do usuário recebedor inválido ou inexistente. <br>Participante que gera o Erro: GRAF |
| Fonte de referência |  |

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | camt.025&#95;ERRO&#95;msg.xml |
| 3 | camt.025&#95;SPI&#95;msg.xml |
