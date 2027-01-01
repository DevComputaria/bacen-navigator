# trck.002 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/TRCK002.xlsx) · [YAML](trck.002.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `trck.002.001.03`

[XSD SPI 1.1](../xsd/trck.002.spi.1.1.xsd)

## trck.002

### Linha 2 · &lt;PmtStsTrckrRpt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;PmtStsTrckrRpt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 3 · &lt;GrpHdr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;GrpHdr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Common business identification for the message. |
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
| Definição | Point to point reference, as assigned by the tracker informing party and sent by the tracker to unambiguously identify the message. |
| Comentários | Identificação única de cada mensagem enviada. |
| Regra para o Brasil | Deve ser preenchido no formato padrão Mxxxxxxxxkkkkkkkkkkkkkkkkkkkkkkk (32 caracteres; "case sensitive", isso é, diferencia letras maiúsculas e minúsculas). Considerando que:<br>-  M: fixo (1 caractere); <br>- xxxxxxxx: ISPB do emissor da mensagem  (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br>- kkkkkkkkkkkkkkkkkkkkkkk:  23 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9&#93;{23}.<br><br>O participante direto do SPI deve garantir que o &lt;MsgId&gt; gerado por ele seja único, não se repetindo em qualquer outra mensagem enviada ao sistema. |

### Linha 5 · CreationDateTime &lt;CreDtTm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | CreationDateTime &lt;CreDtTm&gt; |
| Nome no Brasil | dataHoraCriacaoParaEmissao |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | DateTime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição | Date and time at which the message was created. |
| Comentários | Data e hora de criação da mensagem pelo participante durante o processo de emissão ao GRAF. |
| Regra para o Brasil | Deve ser preenchido no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z'). |

### Linha 6 · &lt;TrckrStsAndTx&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;TrckrStsAndTx&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Transaction data and status information to be updated in the tracker. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 7 · TransactionStatus &lt;TxSts&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | TransactionStatus &lt;TxSts&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides detailed information on the transaction status to be updated in the tracker. |
| Comentários | Bloco do status da transação reportada. |
| Regra para o Brasil |  |

### Linha 8 · Status &lt;Sts&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Status &lt;Sts&gt; |
| Nome no Brasil | situacaoDaTransacao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Specifies the status of a transaction, in a coded form. |
| Comentários | Especifica o status da transação reportada, em um formato codificado. |
| Regra para o Brasil | Deve ser preenchido com o código 'ACCC' estabelecido na tabela de domínios. |

### Linha 9 · &lt;Tx&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Tx&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;1..&#42;&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Key elements used to identify the original transaction(s) that is being referred to. |
| Comentários | Bloco de informações da transação reportada. |
| Regra para o Brasil | Quantidade máxima de transações a serem reportados por mensagem: &#91;1..500&#93; . |

### Linha 10 · &lt;PmtId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;PmtId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Set of elements used to reference a payment instruction. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 11 · &lt;InstrId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;InstrId&gt; |
| Nome no Brasil | idInstrucaoDevolucao |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by an instructing party for an instructed party, to unambiguously identify the instruction. |
| Comentários | Identificação única da devolução de uma ordem de pagamento. |
| Regra para o Brasil | Deve ser preenchido com o idOperacao (&lt;RtrId&gt;), caso a transação reportada for uma devolução.<br><br>Deve seguir o mesmo padrão do SPI. |

### Linha 12 · &lt;EndToEndId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;EndToEndId&gt; |
| Nome no Brasil | idFimAFim |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by the initiating party, to unambiguously identify the transaction. This identification is passed on, unchanged, throughout the entire end-to-end chain. |
| Comentários | Identificação única do evento. Esse número é usado em toda a cadeia de mensagens de uma  ordem de pagamento. |
| Regra para o Brasil | Deve ser preenchido com o idFimAFim (&lt;EndToEndId&gt;), caso a transação reportada for uma ordem de pagamento.<br><br>Deve seguir o mesmo padrão do SPI. |

### Linha 13 · &lt;PmtTpInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;PmtTpInf&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Set of elements used to further specify the type of transaction. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 14 · &lt;LclInstrm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;LclInstrm&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | User community specific instrument. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 15 · &lt;Prtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Prtry&gt; |
| Nome no Brasil | formaDeIniciacao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Specifies the local instrument, as a proprietary code. |
| Comentários | Especifica a forma de iniciação do transação reportada, em um formato codificado. |
| Regra para o Brasil | Deve ser preenchido com uma das opções estabelecidas na tabela de domínios.<br><br>Quando se tratar de transação de devolução, como nos casos análogos ao de uma pacs.004, deve-se usar a formaDeIniciacao 'MANU'. |

### Linha 16 · &lt;PmtScnro&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;PmtScnro&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the business scenarios in which the payment is executed, such as customer credit transfer or cover payment. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 17 · Proprietary &lt;Prtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Proprietary &lt;Prtry&gt; |
| Nome no Brasil | tipoDaTransacaoReportada |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Payment scenario, in a proprietary form. |
| Comentários | Especifica os tipos de transações reportadas em que o pagamento é executado. |
| Regra para o Brasil | Deve ser preenchido com uma das opções estabelecidas na tabela de domínios. |

### Linha 18 · InterbankSettlementAmount &lt;IntrBkSttlmAmt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | InterbankSettlementAmount &lt;IntrBkSttlmAmt&gt; |
| Nome no Brasil | valor |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Amount |
| Tamanho no Brasil | · Moeda: 3 caracteres  alfanuméricos e;        · Valor:  Máximo 18 caracteres numéricos (2 casas decimais separados por ponto) |
| Definição | Amount of money moved between the instructing agent and the instructed agent. |
| Comentários | Valor da transação reportada. |
| Regra para o Brasil | O atributo Ccy é obrigatório e preenchido com "BRL". |

### Linha 19 · &lt;ReqdExctnDt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;ReqdExctnDt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Date at which the initiating party requests the clearing agent to process the payment. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 20 · RequestedExecutionDate &lt;DtTm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | RequestedExecutionDate &lt;DtTm&gt; |
| Nome no Brasil | DataHoraDaTransacao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | DateTime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição | Specified date and time. |
| Comentários | Data e o horário da liquidação da transação reportada. |
| Regra para o Brasil | Deve ser preenchido com a data e o horário da liquidação da transação reportada no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z'). |

### Linha 21 · &lt;Dbtr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Dbtr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Party that owes an amount of money to the (ultimate) creditor. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 22 · &lt;Pty&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Pty&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Identification of a person or an organisation. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 23 · &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Id&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique and unambiguous identification of a party. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 24 · &lt;PrvtId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;PrvtId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique and unambiguous identification of a person, for example a passport. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 25 · &lt;Othr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Othr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique identification of a person, as assigned by an institution, using an identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 26 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 8.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | cpfCnpjUsuarioPagador |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 11 caracteres numéricos para CPF ou 14 caracteres alfanuméricos para CNPJ |
| Definição | Unique and unambiguous identification of a person. |
| Comentários | Identificação única do usuário pagador. |
| Regra para o Brasil | Deve ser preenchido com CPF ou CNPJ do usuário pagador. O CPF será utilizado com 11 dígitos e o CNPJ com 14 caracteres alfanuméricos (ambos com dígitos verificadores). Deve ser informado sem pontos ou traços.<br><br>No caso de pagamento de obrigações próprias de instituição participante direto do SPI, deve ser prenchido com o CNPJ da instituição pagadora . |

### Linha 27 · &lt;DbtrAcct&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;DbtrAcct&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unambiguous identification of the account of the debtor to which a debit entry will be made as a result of the transaction. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 28 · &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Id&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique and unambiguous identification for the account between the account owner and the account servicer. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 29 · &lt;Othr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Othr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique identification of an account, as assigned by the account servicer, using an identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 30 · &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Id&gt; |
| Nome no Brasil | contaUsuarioPagador |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 20 caracteres alfanuméricos |
| Definição | Identification assigned by an institution. |
| Comentários | Número da conta transacional do usuário pagador. |
| Regra para o Brasil | Deve ser preenchido com uma das seguintes opções:<br><br>- o número da conta transacional do usuário pagador do Pix, com dígito verificador se este existir, e, se houver valor alfanumérico, este deve ser convertido para 0, exceto quando o tipoContaUsuarioPagador (&lt;Tp&gt;&lt;Cd&gt;) for igual a 'OTHR'; ou<br>- o ISPB ou um número de conta da instituição pagadora no caso de pagamento de obrigações próprias de instituição participante direta do SPI. |

### Linha 31 · Issuer &lt;Issr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Issuer &lt;Issr&gt; |
| Nome no Brasil | agenciaUsuarioPagador |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Numeric |
| Tamanho no Brasil | Máximo 4 caracteres numéricos |
| Definição | Entity that assigns the identification. |
| Comentários | Agência do usuário pagador. |
| Regra para o Brasil | Campo opcional. Preenchido, caso a conta transacional esteja associada a uma agência. Número da agência deve ser informado sem dígito verificador. |

### Linha 32 · &lt;Tp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Tp&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the nature, or use of the account. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 33 · Code &lt;Cd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Code &lt;Cd&gt; |
| Nome no Brasil | tipoContaUsuarioPagador |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | Máximo 4 caracteres numéricos |
| Definição | Account type, in a coded form. |
| Comentários | Conjunto de elementos que especifica o tipo de conta transacional do usuário pagador. |
| Regra para o Brasil | Deve ser preenchido com uma das opções estabelecidas na tabela de domínios para o tipo de conta transacional. |

### Linha 34 · &lt;DbtrAgt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;DbtrAgt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Financial institution servicing an account for the debtor. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 35 · &lt;FinInstnId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;FinInstnId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique and unambiguous identification of a financial institution, as assigned under an internationally recognised or proprietary identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 36 · &lt;ClrSysMmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;ClrSysMmbId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Information used to identify a member within a clearing system. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 37 · &lt;MmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;MmbId&gt; |
| Nome no Brasil | participanteDoUsuarioPagador |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Identification of a member of a clearing system. |
| Comentários | Conjunto de elementos usado para identificar o participante do usuário pagador - participante no qual o usuário pagador detém a conta transacional. Caso o participante do usuário pagador seja participante indireto do SPI, a busca da identificação do seu liquidante no SPI será realizada por procedimento interno do SPI. |
| Regra para o Brasil | Campo Obrigatório.<br>Deve ser preenchido com o ISPB do participante direto ou indireto do SPI, conforme o caso, que detém a contaUsuarioPagador (&lt;DbtrAcct&gt;&lt;Id&gt;) de titularidade do cpfCnpjUsuarioPagador (&lt;Dbtr&gt;&lt;Id&gt;). |

### Linha 38 · &lt;CdtrAgt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;CdtrAgt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Financial institution servicing an account for the creditor. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 39 · &lt;FinInstnId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;FinInstnId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique and unambiguous identification of a financial institution, as assigned under an internationally recognised or proprietary identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 40 · &lt;ClrSysMmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;ClrSysMmbId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Information used to identify a member within a clearing system. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 41 · &lt;MmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;MmbId&gt; |
| Nome no Brasil | participanteDoUsuarioRecebedor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Identification of a member of a clearing system. |
| Comentários | Conjunto de elementos usado para identificar o participante do usuário recebedor - participante no qual o usuário recebedor detém a conta transacional . Caso o participante do usuário recebedor seja participante indireto do SPI, a busca da identificação do seu liquidante no SPI será realizada por procedimento interno do SPI. |
| Regra para o Brasil | Campo Obrigatório.<br>Deve ser preenchido com o ISPB do participante direto ou indireto do SPI, conforme o caso,  que detém a contaUsuarioRecebedor (&lt;CdtrAcct&gt;&lt;Id&gt;) de titularidade do cpfCnpjUsuarioRecebedor (&lt;Cdtr&gt;&lt;Id&gt;). |

### Linha 42 · &lt;Cdtr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Cdtr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Party to which an amount of money is due. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 43 · &lt;Pty&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Pty&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Identification of a person or an organisation. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 44 · &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Id&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique and unambiguous identification of a party. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 45 · &lt;PrvtId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;PrvtId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique and unambiguous identification of a person, for example a passport. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 46 · &lt;Othr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Othr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique identification of a person, as assigned by an institution, using an identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 47 · &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 8.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Id&gt; |
| Nome no Brasil | cpfCnpjUsuarioRecebedor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 11 caracteres numéricos para CPF ou 14 caracteres alfanuméricos para CNPJ |
| Definição | Unique and unambiguous identification of a person. |
| Comentários | Identificação única do usuário recebedor. |
| Regra para o Brasil | Deve ser preenchido com CPF ou CNPJ do usuário recebedor. O CPF será utilizado com 11 dígitos e o CNPJ com 14 caracteres alfanuméricos (ambos com dígitos verificadores). Deve ser informado sem pontos ou traços.<br><br>No caso de recebimento de direitos próprios de instituição participante direto do SPI, deve ser prenchido com o CNPJ da instituição recebedora. |

### Linha 48 · &lt;CdtrAcct&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;CdtrAcct&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unambiguous identification of the account of the creditor to which a credit entry will be posted as a result of the payment transaction. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 49 · &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Id&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique and unambiguous identification for the account between the account owner and the account servicer. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 50 · &lt;Othr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Othr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique identification of an account, as assigned by the account servicer, using an identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 51 · &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Id&gt; |
| Nome no Brasil | contaUsuarioRecebedor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 20 caracteres alfanuméricos |
| Definição | Identification assigned by an institution. |
| Comentários | Número da conta transacional do usuário recebedor. |
| Regra para o Brasil | Deve ser preenchido com uma das seguintes opções:<br><br>- o número da conta transacional do usuário recebedor do Pix, com dígito verificador se este existir , e, se houver valor alfanumérico, este deve ser convertido para 0, exceto quando o tipoContaUsuarioRecebedor (&lt;Tp&gt;&lt;Cd&gt;) for igual a 'OTHR'; ou<br>- o ISPB ou um número de conta da instituição recebedora no caso de pagamento de obrigações próprias de instituição participante direta do SPI. |

### Linha 52 · &lt;Issr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Issr&gt; |
| Nome no Brasil | agenciaUsuarioRecebedor |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Numeric |
| Tamanho no Brasil | Máximo 4 caracteres numéricos |
| Definição | Entity that assigns the identification. |
| Comentários | Agência do usuário recebedor. |
| Regra para o Brasil | Campo opcional. Preenchido, caso a conta transacional esteja associada a uma agência. Número da agência deve ser informado sem dígito verificador. |

### Linha 53 · &lt;Tp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Tp&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the nature, or use of the account. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 54 · &lt;Cd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Cd&gt; |
| Nome no Brasil | tipoContaUsuarioRecebedor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Account type, in a coded form. |
| Comentários | Conjunto de elementos que especifica o tipo de conta transacional do usuário recebedor. |
| Regra para o Brasil | Deve ser preenchido com uma das opções estabelecidas na tabela de domínios para o tipo de conta transacional.<br><br>O domínio 'SLRY', para Conta-Salário, não deve ser selecionado nesse campo, pois esse tipo de conta não recebe pagamentos. |

### Linha 55 · &lt;Prxy&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Prxy&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies an alternate assumed name for the identification of the account. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 56 · &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Id&gt; |
| Nome no Brasil | idContaTransacional |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 77 caracteres numéricos com caracteres especiais |
| Definição | Identification used to indicate the account identification under another specified name. |
| Comentários | Conjunto de elementos usado para identificar a conta transacional por meio de chave de endereçamento do usuário recebedor. |
| Regra para o Brasil | Regra de preenchimento:<br><br> - Se a forma de iniciação do pagamento for igual a MANU ou AUTO, o bloco de elemento &lt;Prxy&gt; não deve ser preenchido;<br> - Se a forma de iniciação do pagamento for igual DICT, QRDN, QRES, APDN, APES ou INIC o bloco de elemento &lt;Prxy&gt; deve ser sempre preenchido com a chave Pix;<br><br>O formato da chave Pix indica o seu tipo e deve ser preenchido de acordo com as especificações contidas na seção 1 do Manual Operacional do DICT. |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

### Linha 3 · ACCC

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TrckrStsAndTx&gt; <br>        &lt;TxSts&gt; TransactionStatus<br>                &lt;Sts&gt; Status |
| Código | ACCC |
| Nome | AcceptedSettlementCompletedCreditorAccount |
| Descrição | Settlement on the creditor's account has been completed. |
| Comentários | Transação liquidada com sucesso. |
| Fonte de referência | ExternalPaymentTransactionStatus1Code&#95;Trck002 |

### Linha 4 · APDN

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TrckrStsAndTx&gt; <br>        &lt;Tx&gt; <br>                &lt;PmtTpInf&gt; <br>                                &lt;LclInstrm&gt; <br>                                                                &lt;Prtry&gt; |
| Código | APDN |
| Nome | Pix por aproximação dinâmico |
| Descrição | Utilizado quando o pagamento for iniciado por aproximação a partir de informações geradas para um QR Code dinâmico. |
| Comentários |  |
| Fonte de referência | PrtryLclInstrmCode |

### Linha 5 · APES

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TrckrStsAndTx&gt; <br>        &lt;Tx&gt; <br>                &lt;PmtTpInf&gt; <br>                                &lt;LclInstrm&gt; <br>                                                                &lt;Prtry&gt; |
| Código | APES |
| Nome | Pix por aproximação estático |
| Descrição | Utilizado quando o pagamento for iniciado por aproximação a partir de informações geradas para um QR Code estático. |
| Comentários |  |
| Fonte de referência |  |

### Linha 6 · AUTO

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TrckrStsAndTx&gt; <br>        &lt;Tx&gt; <br>                &lt;PmtTpInf&gt; <br>                                &lt;LclInstrm&gt; <br>                                                                &lt;Prtry&gt; |
| Código | AUTO |
| Nome | Pix Automático |
| Descrição | Utilizado quando o pagamento for iniciado no âmbito do Pix Automático. |
| Comentários |  |
| Fonte de referência |  |

### Linha 7 · DICT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TrckrStsAndTx&gt; <br>        &lt;Tx&gt; <br>                &lt;PmtTpInf&gt; <br>                                &lt;LclInstrm&gt; <br>                                                                &lt;Prtry&gt; |
| Código | DICT |
| Nome | Inserção manual de chave Pix |
| Descrição | Utilizado quando o pagamento for iniciado por meio de inserção manual de chave Pix. |
| Comentários |  |
| Fonte de referência |  |

### Linha 8 · INIC

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TrckrStsAndTx&gt; <br>        &lt;Tx&gt; <br>                &lt;PmtTpInf&gt; <br>                                &lt;LclInstrm&gt; <br>                                                                &lt;Prtry&gt; |
| Código | INIC |
| Nome | Iniciado por meio de serviço de iniciação de transação de pagamento |
| Descrição | Pix iniciado por meio de serviço de iniciação de transação de pagamento, nos casos em que o participante possui todas as informações do usuário recebedor |
| Comentários |  |
| Fonte de referência |  |

### Linha 9 · MANU

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TrckrStsAndTx&gt; <br>        &lt;Tx&gt; <br>                &lt;PmtTpInf&gt; <br>                                &lt;LclInstrm&gt; <br>                                                                &lt;Prtry&gt; |
| Código | MANU |
| Nome | Inserção manual de dados da conta transacional |
| Descrição | Utilizado quando o pagamento for iniciado por meio de inserção manual dos dados da conta. |
| Comentários |  |
| Fonte de referência |  |

### Linha 10 · QRDN

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TrckrStsAndTx&gt; <br>        &lt;Tx&gt; <br>                &lt;PmtTpInf&gt; <br>                                &lt;LclInstrm&gt; <br>                                                                &lt;Prtry&gt; |
| Código | QRDN |
| Nome | QR code dinâmico |
| Descrição | Utilizado quando o pagamento for iniciado por meio de leitura de QR code dinâmico. |
| Comentários |  |
| Fonte de referência |  |

### Linha 11 · QRES

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TrckrStsAndTx&gt; <br>        &lt;Tx&gt; <br>                &lt;PmtTpInf&gt; <br>                                &lt;LclInstrm&gt; <br>                                                                &lt;Prtry&gt; |
| Código | QRES |
| Nome | QR code estático |
| Descrição | Utilizado quando o pagamento for iniciado por meio de leitura de QR code estático. |
| Comentários |  |
| Fonte de referência |  |

### Linha 12 · BOK1

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TrckrStsAndTx&gt; <br>        &lt;Tx&gt; <br>                &lt;PmtScnro&gt; <br>                                &lt;Prtry&gt; Proprietary |
| Código | BOK1 |
| Nome | Booktransfer 1 |
| Descrição | Transação liquidada quando o participanteDoUsuarioRecebedor for igual ao participanteDoUsuarioPagador. |
| Comentários |  |
| Fonte de referência | ProprietaryPaymentScenario1Code |

### Linha 13 · BOK2

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TrckrStsAndTx&gt; <br>        &lt;Tx&gt; <br>                &lt;PmtScnro&gt; <br>                                &lt;Prtry&gt; Proprietary |
| Código | BOK2 |
| Nome | Booktransfer 2 |
| Descrição | Transação liquidada quando o participanteDoUsuarioRecebedor for diferente do participanteDoUsuarioPagador. |
| Comentários |  |
| Fonte de referência |  |

### Linha 14 · BRL

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TrckrStsAndTx&gt; <br>        &lt;Tx&gt; <br>                &lt;IntrBkSttlmAmt&gt; InterbankSettlementAmount<br>                                &lt;Ccy&gt; |
| Código | BRL |
| Nome | Brazilian Real |
| Descrição | Real (R$) |
| Comentários |  |
| Fonte de referência | ActiveCurrencyCode |

### Linha 15 · CACC

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TrckrStsAndTx&gt; <br>        &lt;Tx&gt; <br>                &lt;DbtrAcct&gt; <br>                                &lt;Tp&gt; <br>                                                                &lt;Cd&gt; |
| Código | CACC |
| Nome | Current |
| Descrição | Account used to post debits and credits when no specific account has been nominated. |
| Comentários | Conta corrente de cliente. |
| Fonte de referência | ExternalCashAccountType1Code |

### Linha 16 · OTHR

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TrckrStsAndTx&gt; <br>        &lt;Tx&gt; <br>                &lt;DbtrAcct&gt; <br>                                &lt;Tp&gt; <br>                                                                &lt;Cd&gt; |
| Código | OTHR |
| Nome | OtherAccount |
| Descrição | Account not otherwise specified. |
| Comentários | Conta transacional do Tipo PI - utilizada pelos participantes diretos do SPI para pagamentos e recebimentos de obrigações e direitos próprios. |
| Fonte de referência |  |

### Linha 17 · SLRY

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TrckrStsAndTx&gt; <br>        &lt;Tx&gt; <br>                &lt;DbtrAcct&gt; <br>                                &lt;Tp&gt; <br>                                                                &lt;Cd&gt; |
| Código | SLRY |
| Nome | Salary |
| Descrição | Accounts used for salary payments. |
| Comentários | Conta-Salário. Para uso exclusivo da Secretaria do Tesouro Nacional (STN) e apenas quando se tratar de &lt;CdtrAcct&gt;. |
| Fonte de referência |  |

### Linha 18 · SVGS

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TrckrStsAndTx&gt; <br>        &lt;Tx&gt; <br>                &lt;DbtrAcct&gt; <br>                                &lt;Tp&gt; <br>                                                                &lt;Cd&gt; |
| Código | SVGS |
| Nome | Savings |
| Descrição | Account used for savings. |
| Comentários | Conta de Poupança. |
| Fonte de referência |  |

### Linha 19 · TRAN

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;TrckrStsAndTx&gt; <br>        &lt;Tx&gt; <br>                &lt;DbtrAcct&gt; <br>                                &lt;Tp&gt; <br>                                                                &lt;Cd&gt; |
| Código | TRAN |
| Nome | TransactingAccount |
| Descrição | A transacting account is the most basic type of bank account that you can get. The main difference between transaction and cheque accounts is that you usually do not get a cheque book with your transacting account and neither are you offered an overdraft facility. |
| Comentários | Conta de Pagamento. |
| Fonte de referência |  |

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | trck.002&#95;PSP&#95;msg.xml |
