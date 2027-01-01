# pacs.008 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/PACS008.xlsx) · [YAML](pacs.008.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `pacs.008.001.09`

[XSD SPI 1.16](../xsd/pacs.008.spi.1.16.xsd)

## pacs.008

### Linha 2 · &lt;FIToFICstmrCdtTrf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;FIToFICstmrCdtTrf&gt; |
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
| Definição | Common characteristics for all individual transactions included in the message |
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
| Definição | Definition: Point to point reference, as assigned by the instructing party, and sent to the next party in the chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure that MessageIdentification is unique per instructed party for a pre-agreed period. |
| Comentários | Identificação única de cada mensagem enviada |
| Regra para o Brasil | Deve ser preenchido no formato padrão Mxxxxxxxxkkkkkkkkkkkkkkkkkkkkkkk (32 caracteres; "case sensitive", isso é, diferencia letras maiúsculas e minúsculas). Considerando que:<br>-  M: fixo (1 caractere); <br>- xxxxxxxx: ISPB do emissor da mensagem  (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br>- kkkkkkkkkkkkkkkkkkkkkkk:  23 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9&#93;{23};<br>O participante direto do SPI deve garantir que o &lt;MsgId&gt; gerado por ele seja único, não se repetindo em qualquer outra mensagem enviada ao sistema. |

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
| Tipo Base | Numeric |
| Tamanho no Brasil | Máximo 15 caracteres numéricos |
| Definição | Number of individual transactions contained in the message |
| Comentários | Quantidade de instruções de pagamento (transações) incluídas na mensagem. |
| Regra para o Brasil | Campo obrigatório deve ser preenchido com o valor maior ou igual a "1"  (NbOfTxs &gt;=1). |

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
| Comentários | Conjunto de Elementos para indicar o Método usado para liquidar as instruções de pagamento. |
| Regra para o Brasil | Campo obrigatório deve ser preenchido com a opção estabelecida na tabela de domínios. |

### Linha 9 · PaymentTypeInformation &lt;PmtTpInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | PaymentTypeInformation &lt;PmtTpInf&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 10 · InstructionPriority &lt;InstrPrty&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | InstructionPriority &lt;InstrPrty&gt; |
| Nome no Brasil | prioridadePagamento |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Indicator of the urgency or order of importance that the instructing party would like the instructed party to apply to the processing of the instruction. |
| Comentários | Conjunto de Elementos usado para Indicadar liquidação prioritária ou não prioritária. |
| Regra para o Brasil | Deve ser preenchido com uma das opções estabelecidas na tabela de domínios.<br><br>Quando a finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'REFU' ou 'IPRT', deve obrigatoriamente ser preenchido com 'HIGH'. |

### Linha 11 · ServiceLevel &lt;SvcLvl&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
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

### Linha 12 · Proprietary &lt;Prtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Proprietary &lt;Prtry&gt; |
| Nome no Brasil | tipoPrioridadePagamento |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 6 caracteres alfanuméricos |
| Definição | Specifies a pre-agreed service or level of service between the parties, as a proprietary code. |
| Comentários | Conjunto de elementos usado para especificar o tipo de transação prioritária ou não prioritária. |
| Regra para o Brasil | Campo obrigatório. Deve ser preenchido com uma das opções estabelecidas na tabela de domínios.<br><br>- Se prioridadePagamento (&lt;InstrPrty&gt;) for preenchido com o domínio 'HIGH', esse campo deve ser preenchido com o domínio 'PAGPRI'; ou<br>- Se prioridadePagamento (&lt;InstrPrty&gt;) for preenchido com o domínio 'NORM', esse campo deve ser preenchido com o domínio 'PAGFRD', ou o domínio 'PAGAGD'. |

### Linha 13 · CreditTransferTransactionInformation &lt;CdtTrfTxInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | CreditTransferTransactionInformation &lt;CdtTrfTxInf&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;1..&#42;&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Set of elements providing information specific to the individual credit transfer(s). |
| Comentários | Conjunto de elementos que fornecem informações específicas para as transferências individuais de crédito. |
| Regra para o Brasil | Campo Obrigatório.<br>Para tipoPrioridadePagamento igual a PAGPRI ou PAGFRD: &#91;1..10&#93;;<br>Para tipoPrioridadePagamento igual a PAGAGD: &#91;1..500&#93;. |

### Linha 14 · PaymentIdentification &lt;PmtId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | PaymentIdentification &lt;PmtId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Set of elements used to reference a payment instruction.TransactionIdentification or UETR must be present. Both may be present |
| Comentários | Conjunto de elementos usados para referenciar uma instrução de pagamento. |
| Regra para o Brasil |  |

### Linha 15 · InstructionIdentification &lt;InstrId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | InstructionIdentification &lt;InstrId&gt; |
| Nome no Brasil | idTransacaoRaizContestacao |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by an instructing party for an instructed party, to unambiguously identify the instruction. |
| Comentários | Identificação única da transação raiz da contestação no âmbito do MED (Mecanismo Especial de Devolução). |
| Regra para o Brasil | Campo opcional. Regra de preenchimento:<br><br>- Se finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'IPRT', deverá ser obrigatoriamente preenchido com a identificação única (idFimAFim ou o idOperacao, conforme o caso) da transação raiz da contestação no âmbito do MED (Mecanismo Especial de Devolução).<br>- Se finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'IPAY', deverá ser preenchido com o idOperacao quando a mensagem se referir a uma devolução de pacs.004 no âmbito do MED e houver ID de Recuperação de Valores associado; caso contrário, não deverá ser preenchido.<br>- Se finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'GSCB', 'REFU' ou 'OTHR', não deverá ser preenchido. |

### Linha 16 · EndToEndIdentification &lt;EndToEndId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | EndToEndIdentification &lt;EndToEndId&gt; |
| Nome no Brasil | idFimAFim |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by the initiating party, to unambiguously identify the transaction. This identification is passed on, unchanged, throughout the entire end-to-end chain. |
| Comentários | Identificação única do evento. Esse número é usado em toda a cadeia de mensagens de uma instrução de pagamento. |
| Regra para o Brasil | Deve ser preenchido no formato padrão ExxxxxxxxyyyyMMddHHmmkkkkkkkkkkk (32 caracteres; case sensitive, isso é, diferencia letras maiúsculas e minúsculas), sendo:<br>-  E: fixo (1 caractere); <br>- xxxxxxxx:  identificação do agente que gerou o idFimAFim (&lt;EndToEndId&gt;), podendo ser: o ISPB do participante direto, o ISPB do participante indireto ou os 8 primeiros dígitos do CNPJ do iniciador de pagamento  (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br>- yyyyMMddHHmm: data, hora e minuto (12 caracteres), seguindo o horário UTC, da submissão da ordem de pagamento, caso a liquidação seja prioritária, ou prevista para o envio da ordem ao sistema de liquidação, caso seja realizado um agendamento. Para ordens prioritárias e não prioritárias, aceita-se o preenchimento, pelo agente que gerou o  idFimAFim (&lt;EndToEndId&gt;), com uma tolerância máxima de 12 horas, para o futuro e para o passado, em relação ao horário efetivo de processamento da ordem pelo SPI; <br>- kkkkkkkkkkk:  sequencial criado pelo agente que gerou o IdFimAFim (&lt;EndToEndId&gt;) - 11 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9&#93;{11}. Deve ser único dentro de cada "yyyyMMddHHmm".<br><br>No caso de pacs.008 gerada em decorrência de uma pain.013, o idFimAFim (&lt;EndToEndId&gt;) preenchido na pacs.008 deve ser igual ao idFimAFim (&lt;EndToEndId&gt;) da pain.013.<br>                              <br>Admite-se que o idFimAFim (&lt;EndToEndId&gt;) seja gerado pelo participante direto, pelo participante indireto ou pelo iniciador de pagamento. Ele deve ser único, não podendo ser repetido em qualquer outra operação enviada ao SPI. |

### Linha 17 · TransactionIdentification &lt;TxId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | TransactionIdentification &lt;TxId&gt; |
| Nome no Brasil | idConciliacaoRecebedor |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 35 caracteres alfanuméricos |
| Definição | Unique identification, as assigned by the first instructing agent, to unambiguously identify the transaction that is passed on, unchanged, throughout the entire interbank chain. |
| Comentários | Identificação única da transação. |
| Regra para o Brasil | Regra de preenchimento:<br>- Se o campo formaDeIniciacao for igual a 'QRES' ou 'APES', deverá ser preenchido com o  idConciliacaoRecebedor (&lt;TxId&gt;) do QR Code estático sempre que o QR Code estático possuir um (&lt;TxId&gt;). Caso seja preenchido, o  idConciliacaoRecebedor (&lt;TxId&gt;) deve conter até 25 caracteres alfanuméricos (&#91;a-z&#124;A-Z&#124;0-9&#93;). Caso o QR Code estático não possua  idConciliacaoRecebedor (&lt;TxId&gt;), este campo não deverá ser preenchido.<br>- Se o campo formaDeIniciacao for igual a 'QRDN' ou 'APDN', será obrigatório seu preenchimento com o idConciliacaoRecebedor (&lt;TxId&gt;) do payload JSON do QR Code dinâmico. Deve conter entre 26 e 35 caracteres alfanuméricos (&#91;a-z&#124;A-Z&#124;0-9&#93;).<br> - Se o campo formaDeIniciacao for igual a 'INIC', será obrigatório seu preenchimento com o  idConciliacaoRecebedor (&lt;TxId&gt;) recebido por meio do serviço de iniciação de transação de pagamento, que deve conter até 25 caracteres alfanuméricos (&#91;a-z&#124;A-Z&#124;0-9&#93;).<br>- Se o campo formaDeIniciacao for igual a 'AUTO', o campo idConciliacaoRecebedor não deverá ser preenchido quando o campo cnpjIniciadorPagamento estiver preenchido (mensagem gerada no âmbito da prestação de serviço de iniciação de pagamento). Caso contrário, o campo idConciliacaoRecebedor deve ser preenchido com o idConciliacaoDoRecebedor (&lt;PmtInfId&gt;) da mensagem pain.013 que originou a instrução de pagamento recorrente. Deve conter entre 26 e 35 caracteres alfanuméricos (&#91;a-z&#124;A-Z&#124;0-9&#93;). <br>- Se o campo formaDeIniciacao for igual a 'MANU' ou 'DICT', este campo não deverá ser preenchido. |

### Linha 18 · InterbankSettlementAmount &lt;IntrBkSttlmAmt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | InterbankSettlementAmount &lt;IntrBkSttlmAmt&gt; |
| Nome no Brasil | valor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Amount |
| Tamanho no Brasil | · Moeda: 3 caracteres  alfanuméricos e;        · Valor:  Máximo 18 caracteres numéricos (2 casas decimais separados por ponto) |
| Definição | Amount of money moved between the instructing agent and the instructed agent<br>Note: The decimal separator is a dot. |
| Comentários | Valor |
| Regra para o Brasil | O atributo Ccy é obrigatório e preenchido com "BRL". Regra de preenchimento:<br>- Se  finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'IPAY', 'REFU' ou 'IPRT', deve ser o único campo de valor preenchido.<br>- Se  finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'GSCB', deve ser preenchido com a somatória do valor da compra e do valor do recurso em espécie disponibilizado.<br>- Se  finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'OTHR', deve ser preenchido com o valor do recurso em espécie disponibilizado. |

### Linha 19 · AcceptanceDateTime &lt;AccptncDtTm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | AcceptanceDateTime &lt;AccptncDtTm&gt; |
| Nome no Brasil | dataHoraRecebimentoPeloParticipanteDoUsuarioPagador |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | DateTime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição | Point in time when the payment order from the initiating party meets the processing conditions of the account servicing agent. This means that the account servicing agent has received the payment order and has applied checks such as authorisation, availability of funds. |
| Comentários | Data e o horário de recebimento pelo participante do usuário pagador, da solicitação de ordem de pagamento instantâneo do usuário pagador; ou<br>Data e horário de recebimento pelo participante do usuário pagador, da solicitação de  instrução de pagamento periódico decorrente da pain.013 ou do serviço de iniciação de  transação de pagamento.<br><br>Caso o pagamento seja prioritário, esta informação será usada para controle de limite de tempo (timeout) do emissor da ordem de pagamento instantâneo. |
| Regra para o Brasil | Campo obrigatório. Deve ser preenchido com uma das seguintes opções:<br><br>- A data e o horário da solicitação da ordem de pagamento instantâneo pelo usuário pagador ao participante pagador em que possui a conta transacional ou ao seu prestador de serviço de iniciação; ou<br>- Em caso de conta transacional com múltiplas alçadas, a data e o horário da última autorização concedida, conforme registro do participante pagador que detém a conta transacional; ou<br>- Em caso de instrução de pagamento periódico, a data e o horário de recebimento pelo participante do usuário pagador da:<br>(i) mensagem pain.013; ou<br>(ii) solicitação de criação de pagamento  decorrente de serviço de iniciação de transação de pagamento.<br>- Caso a finalidadeDaTransacao (&lt;Purp&gt;) seja igual a 'REFU', a data e horário informados no campo dataHoraCriacaoParaEmissao (&lt;CreDtTm&gt;) da pacs.008.<br><br>Formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z'). |

### Linha 20 · ChargeBearer &lt;ChrgBr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | ChargeBearer &lt;ChrgBr&gt; |
| Nome no Brasil | participanteTarifado |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Specifies which party/parties will bear the charges associated with the processing of the payment transaction. |
| Comentários | Especifica qual parte / partes arcará com as cobranças associadas ao processamento da instrução de pagamento. |
| Regra para o Brasil | Campo obrigatório. Deve ser preenchido com a opção estabelecida na tabela de domínios. |

### Linha 21 · MandateRelatedInformation &lt;MndtRltdInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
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

### Linha 22 · Type &lt;Tp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Type &lt;Tp&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the type of mandate, such as paper, electronic or scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 23 · LocalInstrument &lt;LclInstrm&gt;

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

### Linha 24 · Proprietary &lt;Prtry&gt;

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
| Regra para o Brasil | Deve ser preenchido com uma das opções estabelecidas na tabela de domínios.<br><br>Quando a finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'REFU' ou 'IPRT', deve obrigatoriamente ser preenchido com 'MANU'. |

### Linha 25 · InitiatingParty &lt;InitgPty&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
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

### Linha 26 · Identification &lt;Id&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 27 · OrganisationIdentification &lt;OrgId&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 28 · Other &lt;Othr&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 29 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | cnpjIniciadorPagamento |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 14 caracteres alfanuméricos |
| Definição | Party that initiates the payment.<br>Unique and unambiguous identification of a party.<br>Identification assigned by an institution. |
| Comentários | Conjunto de elementos usado para informar quem foi o iniciador de pagamento, não necessariamente  IF ou IP. |
| Regra para o Brasil | Campo opcional. Deve ser preenchido com o CNPJ da instituição que presta serviço de iniciação de transação de pagamento. CNPJ com 14 caracteres (sem pontos ou traços). Caso o pagamento tenha sido iniciado por serviço de iniciação de transação de pagamento, independentemente da forma de iniciação ( exemplo: 'MANU', 'DICT', 'INIC', 'QRDN', 'QRES', 'APDN', 'APES'  ou 'AUTO'), o seu preenchimento é obrigatório; caso contrário, não deve ser preenchido. |

### Linha 30 · Debtor &lt;Dbtr&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 31 · Name &lt;Nm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Name &lt;Nm&gt; |
| Nome no Brasil | nomeUsuarioPagador |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 140 caracteres alfanuméricos |
| Definição | Party that owes an amount of money to the (ultimate) creditor.<br>Unique and unambiguous identification of a party. |
| Comentários | Nome/razão social ou nome fantasia do usuário pagador, registrados na forma da legislação em vigor - pessoa física ou jurídica que está enviando os recursos por meio da instrução de pagamento. |
| Regra para o Brasil | Campo Obrigatório. Deve ser preenchido com uma das seguintes opções:<br><br>- O nome do usuário pagador do Pix, quando a finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'IPAY', 'GSCB' ou 'OTHR'; ou<br>- O nome do usuário recebedor da transação original, cuja conta transacional será debitada na operação de reembolso, quando a finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'REFU'; ou<br>- O nome da instituição pagadora, no caso de pagamento de obrigações próprias de instituição participante direto do SPI ou quando a finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'IPRT' . |

### Linha 32 · Identification &lt;Id&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 33 · PrivateIdentification &lt;PrvtId&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 34 · Other &lt;Othr&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 35 · Identification &lt;Id&gt;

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
| Definição | Party that owes an amount of money to the (ultimate) creditor.<br>Unique and unambiguous identification of a party. |
| Comentários | Identificação única do usuário pagador |
| Regra para o Brasil | Campo Obrigatório. Deve ser preenchido com uma das seguintes opções:<br><br>- CPF ou CNPJ do usuário pagador do Pix, quando a finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'IPAY', 'GSCB' ou 'OTHR'; ou<br>- CNPJ do usuário recebedor da transação original, cuja conta transacional será debitada na operação de reembolso, quando a finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'REFU'; ou<br>- CNPJ da instituição pagadora, no caso de pagamento de obrigações próprias de instituição participante direto do SPI ; ou<br>- CNPJ da instituição pagadora, quando a finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'IPRT'.<br><br>O CPF será utilizado com 11 dígitos e o CNPJ com 14 caracteres alfanuméricos (ambos com dígitos verificadores). Deve ser informado sem pontos ou traços. |

### Linha 36 · DebtorAccount &lt;DbtrAcct&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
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

### Linha 37 · Identification &lt;Id&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 38 · Other &lt;Othr&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 39 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | contaUsuarioPagador |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 20 caracteres alfanuméricos |
| Definição | Unambiguous identification of the account of the debtor to which a debit entry will be made as a result of the transaction. |
| Comentários | Número da conta transacional do usuário pagador. |
| Regra para o Brasil | Campo obrigatório. Deve ser preenchido com uma das seguintes opções:<br> <br>- o número da conta transacional do usuário pagador do Pix, debitada quando a finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'IPAY', 'GSCB' ou 'OTHR'; ou<br>- o número da conta transacional creditada para o usuário recebedor na transação original, que será debitada na operação de reembolso, quando a finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'REFU'; ou<br>- O ISPB ou um número de conta da instituição pagadora no caso de pagamento de obrigações próprias de instituição participante direta do SPI ou quando a finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'IPRT'.<br> <br>A conta transacional de usuário deve conter o dígito verificador se este existir.  Se houver valor alfanumérico, este deve ser convertido para 0, exceto quando o tipoContaUsuarioPagador (&lt;Tp&gt;&lt;Cd&gt;) for igual a 'OTHR'. |

### Linha 40 · Issuer &lt;Issr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Issuer &lt;Issr&gt; |
| Nome no Brasil | agenciaUsuarioPagador |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Numeric |
| Tamanho no Brasil | Máximo 4 caracteres numéricos |
| Definição | Entity that assigns the identification. |
| Comentários | Agência do usuário pagador. |
| Regra para o Brasil | Campo opcional. Preenchido caso a conta transacional esteja associada a uma agência. Se preenchido, usar uma das seguintes opções:<br><br>- o número da agência do usuário pagador do Pix, quando a finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'IPAY', 'GSCB', 'IPRT' ou 'OTHR'; ou<br>- o número da agência do usuário recebedor da transação original, associada à conta que será debitada na operação de reembolso, quando a finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'REFU'.<br><br>O número da agência deve ser informado sem dígito verificador. |

### Linha 41 · Type &lt;Tp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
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

### Linha 42 · Code &lt;Cd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Code &lt;Cd&gt; |
| Nome no Brasil | tipoContaUsuarioPagador |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Account type, in a coded form. |
| Comentários | Conjunto de elementos que especifica o tipo de conta transacional do usuário pagador. |
| Regra para o Brasil | Deve ser preenchido com uma das opções estabelecidas na tabela de domínios para o tipo de conta transacional. |

### Linha 43 · DebtorAgent &lt;DbtrAgt&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 44 · FinancialInstitutionIdentification &lt;FinInstnId&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 45 · ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 46 · MemberIdentification &lt;MmbId&gt;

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
| Definição | Financial institution servicing an account for the debtor.<br>Specifies the details to identify a financial institution |
| Comentários | Conjunto de elementos usado para identificar o participante do usuário pagador - participante no qual o usuário pagador detém a conta transacional. Caso o participante do usuário pagador seja participante indireto do SPI, a busca da identificação do seu liquidante no SPI será realizada por procedimento interno do SPI. |
| Regra para o Brasil | Campo Obrigatório. Deve ser preenchido com o ISPB do participante direto ou indireto do SPI, conforme o caso, que detém a contaUsuarioPagador (&lt;DbtrAcct&gt;&lt;Id&gt;) de titularidade do cpfCnpjUsuarioPagador (&lt;Dbtr&gt;&lt;Id&gt;). |

### Linha 47 · CreditorAgent &lt;CdtrAgt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | CreditorAgent &lt;CdtrAgt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 48 · FinancialInstitutionIdentification &lt;FinInstnId&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 49 · ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 50 · MemberIdentification &lt;MmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | MemberIdentification &lt;MmbId&gt; |
| Nome no Brasil | participanteDoUsuarioRecebedor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Financial institution servicing an account for the creditor.<br>Specifies the details to identify a financial institution |
| Comentários | Conjunto de elementos usado para identificar o participante do usuário recebedor - participante no qual o usuário recebedor detém a conta transacional . Caso o participante do usuário recebedor seja participante indireto do SPI, a busca da identificação do seu liquidante no SPI será realizada por procedimento interno do SPI. |
| Regra para o Brasil | Campo Obrigatório. Deve ser preenchido com o ISPB do participante direto ou indireto do SPI, conforme o caso, que detém a contaUsuarioRecebedor (&lt;CdtrAcct&gt;&lt;Id&gt;) de titularidade do cpfCnpjUsuarioRecebedor (&lt;Cdtr&gt;&lt;Id&gt;). |

### Linha 51 · Creditor &lt;Cdtr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | Creditor &lt;Cdtr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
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
| Nível | 3.0 |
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

### Linha 53 · PrivateIdentification &lt;PrvtId&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 54 · Other &lt;Othr&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 55 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | cpfCnpjUsuarioRecebedor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 11 caracteres numéricos para CPF ou 14 caracteres alfanuméricos para CNPJ |
| Definição | Party to which an amount of money is due.<br>Unique and unambiguous identification of a person. |
| Comentários | Identificação única do usuário recebedor - pessoa que está recebendo os recursos por meio da instrução de pagamento. |
| Regra para o Brasil | Campo Obrigatório. Deve ser preenchido com uma das seguintes opções:<br><br>- CPF ou CNPJ do usuário recebedor do Pix, quando a finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'IPAY', 'GSCB', 'IPRT' ou 'OTHR'; ou<br>- CNPJ do participante, direto ou indireto, do usuário pagador da transação original, que receberá o reembolso, quando a finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'REFU'; ou<br>- CNPJ da instituição recebedora, quando do recebimento de direitos próprios de instituição participante direto do SPI.<br><br>O CPF será utilizado com 11 dígitos e o CNPJ com 14 caracteres alfanuméricos (ambos com dígitos verificadores). Deve ser informado sem pontos ou traços. |

### Linha 56 · CreditorAccount &lt;CdtrAcct&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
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

### Linha 57 · Identification &lt;Id&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 58 · Other &lt;Othr&gt;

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
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 59 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | contaUsuarioRecebedor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 20 caracteres alfanuméricos |
| Definição | Unambiguous identification of the account of the creditor to which a credit entry will be posted as a result of the payment transaction. |
| Comentários | Número da conta transacional do usuário recebedor. |
| Regra para o Brasil | Campo obrigatório. Deve ser preenchido com uma das seguintes opções: <br><br>- o número da conta transacional do usuário recebedor do Pix, a ser creditada quando a finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'IPAY', 'GSCB', 'IPRT' ou 'OTHR'; ou<br>- o ISPB ou um número de conta do participante, direto ou indireto, do usuário pagador da transação original, que receberá o reembolso, quando a finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'REFU'; ou<br>- O ISPB ou um número de conta do participante recebedor, quando do recebimento de direitos próprios por instituição participante direta do SPI.<br> <br>A conta transacional de usuário deve conter o dígito verificador se este existir.  Se houver valor alfanumérico, este deve ser convertido para 0, exceto quando o  tipoContaUsuarioRecebedor (&lt;Tp&gt;&lt;Cd&gt;) for igual a 'OTHR'. |

### Linha 60 · Issuer &lt;Issr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Issuer &lt;Issr&gt; |
| Nome no Brasil | agenciaUsuarioRecebedor |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Numeric |
| Tamanho no Brasil | Máximo 4 caracteres numéricos |
| Definição | Entity that assigns the identification |
| Comentários | Agência do usuário recebedor. |
| Regra para o Brasil | Campo opcional. Preenchido, caso a conta transacional esteja associada a uma agência. Número da agência deve ser informado sem dígito verificador. |

### Linha 61 · Type &lt;Tp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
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

### Linha 62 · Code &lt;Cd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Code &lt;Cd&gt; |
| Nome no Brasil | tipoContaUsuarioRecebedor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Account type, in a coded form. |
| Comentários | Conjunto de elementos que especifica o tipo de conta transacional do usuário recebedor. |
| Regra para o Brasil | Deve ser preenchido com uma das opções estabelecidas na tabela de domínios para o tipo de conta transacional.<br>O domínio SLRY, para Conta-Salário, não deve ser selecionado nesse campo, pois esse tipo de conta não recebe pagamentos. |

### Linha 63 · Proxy &lt;Prxy&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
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

### Linha 64 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | idContaTransacional |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 77 caracteres alfanuméricos com caracteres especiais |
| Definição | Identification used to indicate the account identification under another specified name. |
| Comentários | Conjunto de elementos usado para identificar a conta transacional por meio de chave de endereçamento do usuário recebedor |
| Regra para o Brasil | Regra de preenchimento:<br><br>  - Se a forma de iniciação do pagamento for igual a 'MANU' ou 'AUTO', o bloco de elemento (&lt;Prxy&gt;) não deve ser preenchido;<br> - Se a forma de iniciação do pagamento for igual 'DICT', 'QRDN', 'QRES', 'APDN', 'APES' ou 'INIC', o bloco de elemento (&lt;Prxy&gt;) deve ser sempre preenchido com a chave Pix;<br><br>O formato da chave Pix indica o seu tipo e deve ser preenchido de acordo com as especificações contidas na seção 1 do Manual Operacional do DICT. |

### Linha 65 · Purpose &lt;Purp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | Purpose &lt;Purp&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 66 · Code &lt;Cd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Code &lt;Cd&gt; |
| Nome no Brasil | finalidadeDaTransacao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Underlying reason for the payment transaction.<br>Usage: Purpose is used by the end-customers, that is initiating party, (ultimate) debtor, (ultimate) creditor to provide information concerning the nature of the payment. Purpose is a content element, which is not used for processing by any of the agents involved in the payment chain. |
| Comentários | Finalidade da transação de forma codificada. |
| Regra para o Brasil | Campo obrigatório. Deve ser preenchido com umas das opções da tabela de domínios. <br><br>No caso de formaDeIniciacao igual a 'AUTO', preencher com 'IPAY'. |

### Linha 67 · Tax &lt;Tax&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | Tax &lt;Tax&gt; |
| Nome no Brasil | tributo |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides details on the tax. |
| Comentários |  |
| Regra para o Brasil | Bloco opcional. Deve ser preenchido sempre que o usuário pagador enviar informações no âmbito do Split Payment. Regra geral:<br><br>- O preenchimento é permitido exclusivamente quando o usuário pagador (cpfCnpjUsuarioPagador) e o usuário recebedor (cpfCnpjUsuarioRecebedor) forem ambos Pessoa Jurídica (14 caracteres alfanuméricos).<br>- Se o campo formaDeIniciacao for igual a 'QRES', 'APES', 'MANU' ou 'DICT' , o bloco deve ser preenchido conforme os inputs do usuário pagador.<br>- Se o campo formaDeIniciacao for igual a 'QRDN', 'APDN' ou 'AUTO', o bloco não deve ser preenchido, pois, nesses casos, o envio das informações de Split Payment é de responsabilidade do usuário recebedor.<br>- Se o campo formaDeIniciacao for igual a 'INIC', o bloco não deve ser preenchido, por estar fora do escopo do Split Payments. |

### Linha 68 · ReferenceNumber &lt;RefNb&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | ReferenceNumber &lt;RefNb&gt; |
| Nome no Brasil | docFiscal |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 50 caracteres alfanuméricos |
| Definição | Tax reference information that is specific to a taxing agency. |
| Comentários | Documento Fiscal vinculada (Nfe e NFSe ou agregador). |
| Regra para o Brasil | Campo obrigatório. Deve conter um único identificador fiscal, referente à NFe, NFSe ou documento fiscal agregador, quando aplicável. O valor informado deve corresponder ao documento fiscal (chave de acesso) utilizado para apuração dos tributos IBS e CBS associados à transação. São permitidos, até 50 caracteres alfanuméricos (&#91;a-z&#124;A-Z&#124;0-9&#93;), sendo vedado o uso de caracteres especiais. |

### Linha 69 · Record &lt;Rcrd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Record &lt;Rcrd&gt; |
| Nome no Brasil | registro |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;2..2&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Record of tax details. |
| Comentários |  |
| Regra para o Brasil | Quando houver envio de informações de Split Payment, devem ser enviados dois Records (&lt;Rcrd&gt;)  um para cada tipo de tributo (IBSSPLIT e CBSSPLIT), ambos com Category (&lt;Ctgy&gt;) = 'INF'.<br><br>O somatório dos valores de tributos informados nos campos &lt;TtlAmt&gt; deve ser maior ou igual a zero e não pode exceder o valor do campo valor (&lt;IntrBkSttlmAmt&gt;). |

### Linha 70 · Type &lt;Tp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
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

### Linha 71 · Category &lt;Ctgy&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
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

### Linha 72 · TaxAmount &lt;TaxAmt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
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

### Linha 73 · TotalAmount &lt;TtlAmt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | TotalAmount &lt;TtlAmt&gt; |
| Nome no Brasil | valorDoTributo |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Amount |
| Tamanho no Brasil | · Moeda: 3 caracteres  alfanuméricos e; · Valor:  Máximo 18 caracteres numéricos (2 casas decimais separados por ponto). |
| Definição | Total amount that is the result of the calculation of the tax for the record. |
| Comentários | Valor do tributo. |
| Regra para o Brasil | Campo obrigatório e preenchido com 'BRL' . Deve ser maior ou igual a zero e não pode exceder o valor do campo (&lt;IntrBkSttlmAmt&gt;). |

### Linha 74 · RemittanceInformation &lt;RmtInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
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

### Linha 75 · Unstructured &lt;Ustrd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Unstructured &lt;Ustrd&gt; |
| Nome no Brasil | informacoesEntreUsuarios |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 140 caracteres alfanuméricos |
| Definição | Information supplied to enable the matching/reconciliation of an entry with the items that the payment is intended to settle, such as commercial invoices in an accounts' receivable system, in na unstructured form. |
| Comentários | Conjunto de elementos usado para envio de informações: <br>1) do usuário recebedor para o usuário pagador, no caso de pagamento no âmbito do Pix Automático, ou <br>2) do usuário pagador para o usuário recebedor, nos demais pagamentos. |
| Regra para o Brasil | Deve ser preenchido sempre que o usuário pagador ou o usuário recebedor inserir alguma informação adicional em um pagamento. |

### Linha 76 · Structured &lt;Strd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Structured &lt;Strd&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Information supplied to enable the matching/reconciliation of an entry with the items that the payment is intended to settle, such as commercial invoices in an accounts' receivable system, in a structured form. |
| Comentários | Conjunto de elementos estruturados usado para para envio de informações do pagador para o recebedor. |
| Regra para o Brasil | Bloco opcional. Regra geral:<br>- Se finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'IPAY', 'REFU' ou 'IPRT',  o bloco de elementos Structured (&lt;Strd&gt;) não deverá ser preenchido; <br>- Se finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'GSCB' ou 'OTHR', o bloco de elementos Structured (&lt;Strd&gt;) deverá ser preenchido. |

### Linha 77 · ReferredDocumentInformation &lt;RfrdDocInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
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

### Linha 78 · Type &lt;Tp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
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

### Linha 79 · CodeOrProprietary &lt;CdOrPrtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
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

### Linha 80 · Proprietary &lt;Prtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Proprietary &lt;Prtry&gt; |
| Nome no Brasil | modalidadeAgente |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 5 caracteres alfanuméricos |
| Definição | Proprietary identification of the type of the remittance document. |
| Comentários | Modalidades do agente de forma codificada. |
| Regra para o Brasil | Deve ser preenchido com uma das opções estabelecidas na tabela de domínios. |

### Linha 81 · Issuer &lt;Issr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Issuer &lt;Issr&gt; |
| Nome no Brasil | facilitadorDoServicoDeSaque |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Identification of the issuer of the reference document type. |
| Comentários | Identificação do facilitador de serviço de saque (FSS). |
| Regra para o Brasil | Deve ser preenchido com o ISPB do participante do SPI facilitador de serviço de Pix Saque ou Pix Troco. |

### Linha 82 · ReferredDocumentAmount &lt;RfrdDocAmt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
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

### Linha 83 · AdjustmentAmountAndReason &lt;AdjstmntAmtAndRsn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | AdjustmentAmountAndReason &lt;AdjstmntAmtAndRsn&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..2&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies detailed information on the amount and reason of the document adjustment. |
| Comentários | Conjunto de elementos usado para discriminar os valores do pagamento. |
| Regra para o Brasil | Regra de preenchimento:<br>                                                                                                                                                  <br>- Se finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'GSCB', será obrigatório o preenchimento de dois blocos de elementos (&lt;AdjstmntAmtAndRsn&gt;) distintos, um com o valor da compra e o código 'VLCP' e outro com o valor do recurso em espécie disponibilizado e o código 'VLDN'; e<br>- Se finalidadeDaTransacao (&lt;Purp&gt;) for igual a 'OTHR', será obrigatório o preenchimento de um bloco de elemento (&lt;AdjstmntAmtAndRsn&gt;), com o valor do recurso em espécie disponibilizado e o código 'VLDN'. |

### Linha 84 · Amount &lt;Amt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Amount &lt;Amt&gt; |
| Nome no Brasil | valorDoDinheiroOuCompra |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Amount |
| Tamanho no Brasil | · Moeda: 3 caracteres  alfanuméricos e; · Valor:  Máximo 18 caracteres numéricos (2 casas decimais separados por ponto) |
| Definição | Amount of money of the document adjustment. |
| Comentários | Valor da compra / Valor do recurso em espécie disponibilizado. |
| Regra para o Brasil | O atributo Ccy é obrigatório e preenchido com "BRL". |

### Linha 85 · Reason &lt;Rsn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Reason &lt;Rsn&gt; |
| Nome no Brasil | tipoDinheiroOuCompra |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Specifies the reason for the adjustment. |
| Comentários | Tipos de valores discriminados de forma codificada |
| Regra para o Brasil | Deve ser preenchido com uma das opções estabelecidas na tabela de domínios. |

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

### Linha 4 · HIGH

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PmtTpInf&gt; PaymentTypeInformation<br>        &lt;InstrPrty&gt; InstructionPriority |
| Código | HIGH |
| Nome | High |
| Descrição | Priority level is high. |
| Comentários | Liquidação Prioritária. Deve ser utilizado quando o usuário pagador solicita o envio imediato do pagamento. É necessário salientar que, nesta situação, o SPI considerará o tempo de validação reportado pelo emissor da ordem de pagamento instantâneo, referente à diferença entre o horário de envio da ordem ao SPI e o horário do recebimento da solicitação do usuário pagador, para efeitos de timeout. |
| Fonte de referência | Priority2Code |

### Linha 5 · NORM

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PmtTpInf&gt; PaymentTypeInformation<br>        &lt;InstrPrty&gt; InstructionPriority |
| Código | NORM |
| Nome | Normal |
| Descrição | Priority level is normal. |
| Comentários | Liquidação Não Prioritária. Deve ser utilizado quando o usuário pagador faz um Pix Agendado ou quando o tempo máximo para autorização de iniciação da transação pelo participante do usuário pagador é ampliado, nos casos de transações com suspeita de fraude. É necessário salientar que, nesta situação, o SPI desconsiderará o tempo de validação reportado pelo emissor do pagamento para efeitos de timeout. |
| Fonte de referência |  |

### Linha 6 · PAGAGD

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PmtTpInf&gt; PaymentTypeInformation<br>        &lt;SvcLvl&gt; ServiceLevel<br>                &lt;Prtry&gt; Proprietary |
| Código | PAGAGD |
| Nome | Pagamento Agendado |
| Descrição | Pagamento agendado. |
| Comentários |  |
| Fonte de referência | PrtrySvcLvlCode |

### Linha 7 · PAGFRD

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PmtTpInf&gt; PaymentTypeInformation<br>        &lt;SvcLvl&gt; ServiceLevel<br>                &lt;Prtry&gt; Proprietary |
| Código | PAGFRD |
| Nome | Pagamento com Suspeita de Fraude |
| Descrição | Pagamento sob análise antifraude. |
| Comentários |  |
| Fonte de referência |  |

### Linha 8 · PAGPRI

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PmtTpInf&gt; PaymentTypeInformation<br>        &lt;SvcLvl&gt; ServiceLevel<br>                &lt;Prtry&gt; Proprietary |
| Código | PAGPRI |
| Nome | Pagamento Prioritário |
| Descrição | Pagamento prioritário. |
| Comentários |  |
| Fonte de referência |  |

### Linha 9 · BRL

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;IntrBkSttlmAmt&gt; InterbankSettlementAmount<br>                &lt;Ccy&gt; |
| Código | BRL |
| Nome | Brazilian Real |
| Descrição | Real (R$) |
| Comentários |  |
| Fonte de referência | ActiveCurrencyCode |

### Linha 10 · SLEV

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;ChrgBr&gt; ChargeBearer |
| Código | SLEV |
| Nome | FollowingServiceLevel |
| Descrição | Charges are to be applied following the rules agreed in the service level and/or scheme. |
| Comentários | As cobranças devem ser aplicadas de acordo com as regras acordadas no nível de serviço. |
| Fonte de referência | ChargeBearerType1Code |

### Linha 11 · APDN

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;MndtRltdInf&gt; MandateRelatedInformation<br>                &lt;Tp&gt; Type<br>                                &lt;LclInstrm&gt; LocalInstrument<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | APDN |
| Nome | Pix por aproximação dinâmico |
| Descrição | Utilizado quando o pagamento for iniciado por aproximação a partir de informações geradas para um QR Code dinâmico. |
| Comentários |  |
| Fonte de referência | PrtryLclInstrmCode |

### Linha 12 · APES

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;MndtRltdInf&gt; MandateRelatedInformation<br>                &lt;Tp&gt; Type<br>                                &lt;LclInstrm&gt; LocalInstrument<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | APES |
| Nome | Pix por aproximação estático |
| Descrição | Utilizado quando o pagamento for iniciado por aproximação a partir de informações geradas para um QR Code estático. |
| Comentários |  |
| Fonte de referência |  |

### Linha 13 · AUTO

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;MndtRltdInf&gt; MandateRelatedInformation<br>                &lt;Tp&gt; Type<br>                                &lt;LclInstrm&gt; LocalInstrument<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | AUTO |
| Nome | Pix Automático |
| Descrição | Utilizado quando o pagamento for iniciado no âmbito do Pix Automático. |
| Comentários |  |
| Fonte de referência |  |

### Linha 14 · DICT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;MndtRltdInf&gt; MandateRelatedInformation<br>                &lt;Tp&gt; Type<br>                                &lt;LclInstrm&gt; LocalInstrument<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | DICT |
| Nome | Inserção manual de chave Pix |
| Descrição | Utilizado quando o pagamento for iniciado por meio de inserção manual de chave Pix. |
| Comentários |  |
| Fonte de referência |  |

### Linha 15 · INIC

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;MndtRltdInf&gt; MandateRelatedInformation<br>                &lt;Tp&gt; Type<br>                                &lt;LclInstrm&gt; LocalInstrument<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | INIC |
| Nome | Iniciado por meio de serviço de iniciação de transação de pagamento |
| Descrição | Pix iniciado por meio de serviço de iniciação de transação de pagamento, nos casos em que o participante possui todas as informações do usuário recebedor |
| Comentários |  |
| Fonte de referência |  |

### Linha 16 · MANU

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;MndtRltdInf&gt; MandateRelatedInformation<br>                &lt;Tp&gt; Type<br>                                &lt;LclInstrm&gt; LocalInstrument<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | MANU |
| Nome | Inserção manual de dados da conta transacional |
| Descrição | Utilizado quando o pagamento for iniciado por meio de inserção manual dos dados da conta. |
| Comentários |  |
| Fonte de referência |  |

### Linha 17 · QRDN

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;MndtRltdInf&gt; MandateRelatedInformation<br>                &lt;Tp&gt; Type<br>                                &lt;LclInstrm&gt; LocalInstrument<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | QRDN |
| Nome | QR code dinâmico |
| Descrição | Utilizado quando o pagamento for iniciado por meio de leitura de QR code dinâmico. |
| Comentários |  |
| Fonte de referência |  |

### Linha 18 · QRES

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;MndtRltdInf&gt; MandateRelatedInformation<br>                &lt;Tp&gt; Type<br>                                &lt;LclInstrm&gt; LocalInstrument<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | QRES |
| Nome | QR code estático |
| Descrição | Utilizado quando o pagamento for iniciado por meio de leitura de QR code estático. |
| Comentários |  |
| Fonte de referência |  |

### Linha 19 · CACC

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;DbtrAcct&gt; DebtorAccount<br>                &lt;Tp&gt; Type<br>                                &lt;Cd&gt; Code |
| Código | CACC |
| Nome | Current |
| Descrição | Account used to post debits and credits when no specific account has been nominated. |
| Comentários | Conta corrente de cliente. |
| Fonte de referência | ExternalCashAccountType1Code |

### Linha 20 · OTHR

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;DbtrAcct&gt; DebtorAccount<br>                &lt;Tp&gt; Type<br>                                &lt;Cd&gt; Code |
| Código | OTHR |
| Nome | OtherAccount |
| Descrição | Account not otherwise specified. |
| Comentários | Conta transacional do Tipo PI - utilizada pelos participantes diretos do SPI para pagamentos e recebimentos de obrigações e direitos próprios. |
| Fonte de referência |  |

### Linha 21 · SLRY

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;DbtrAcct&gt; DebtorAccount<br>                &lt;Tp&gt; Type<br>                                &lt;Cd&gt; Code |
| Código | SLRY |
| Nome | Salary |
| Descrição | Accounts used for salary payments. |
| Comentários | Conta-Salário. Para uso exclusivo da Secretaria do Tesouro Nacional (STN) e apenas quando se tratar de &lt;CdtrAcct&gt;. |
| Fonte de referência |  |

### Linha 22 · SVGS

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;DbtrAcct&gt; DebtorAccount<br>                &lt;Tp&gt; Type<br>                                &lt;Cd&gt; Code |
| Código | SVGS |
| Nome | Savings |
| Descrição | Account used for savings. |
| Comentários | Conta de Poupança. |
| Fonte de referência |  |

### Linha 23 · TRAN

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;DbtrAcct&gt; DebtorAccount<br>                &lt;Tp&gt; Type<br>                                &lt;Cd&gt; Code |
| Código | TRAN |
| Nome | TransactingAccount |
| Descrição | A transacting account is the most basic type of bank account that you can get. The main difference between transaction and cheque accounts is that you usually do not get a cheque book with your transacting account and neither are you offered an overdraft facility. |
| Comentários | Conta de Pagamento. |
| Fonte de referência |  |

### Linha 24 · GSCB

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;Purp&gt; Purpose<br>                &lt;Cd&gt; Code |
| Código | GSCB |
| Nome | PurchaseSaleOfGoodsAndServicesWithCashBack |
| Descrição | Transaction is related to purchase and sale of goods and services with cash back. |
| Comentários | Pix Troco. |
| Fonte de referência | ExternalPurpose1Code |

### Linha 25 · IPAY

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;Purp&gt; Purpose<br>                &lt;Cd&gt; Code |
| Código | IPAY |
| Nome | InstantPayments |
| Descrição | Transaction in which the amount is available to the payee immediately. |
| Comentários | Compra ou transferência. |
| Fonte de referência |  |

### Linha 26 · IPRT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;Purp&gt; Purpose<br>                &lt;Cd&gt; Code |
| Código | IPRT |
| Nome | InstantPaymentsReturn |
| Descrição | Transaction in which the Return of the amount is fully or partial returned. |
| Comentários | Devolução total ou parcial ao usuário pagador no âmbito do MED 2.0 (Mecanismo Especial de Devolução), quando essa devolução ocorrer a partir da conta transacional (Conta PI, conta de depósito ou conta de pagamento pré-paga) do PSP do usuário que participou da cadeia de distribuição dos recursos da transação original . |
| Fonte de referência |  |

### Linha 27 · OTHR

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;Purp&gt; Purpose<br>                &lt;Cd&gt; Code |
| Código | OTHR |
| Nome | Other |
| Descrição | Other payment purpose. |
| Comentários | Pix Saque. |
| Fonte de referência |  |

### Linha 28 · REFU

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;Purp&gt; Purpose<br>                &lt;Cd&gt; Code |
| Código | REFU |
| Nome | Refund |
| Descrição | Transaction is the payment of a refund |
| Comentários | Reembolso total ou parcial ao participante do usuário pagador no âmbito do MED (Mecanismo Especial de Devolução) para o Pix Automático pela utilização de recursos próprios para ressarcimento do usuário pagador. |
| Fonte de referência |  |

### Linha 29 · CBSSPLIT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;Tax&gt; Tax<br>                &lt;Rcrd&gt; Record<br>                                &lt;Tp&gt; Type |
| Código | CBSSPLIT |
| Nome | Identificador CBS para Split |
| Descrição | Utilizado para informação do tipo de tributo CBS |
| Comentários | Contribuição Social sobre Bens e Serviços (CBS) |
| Fonte de referência | ProprietaryTaxTypeCode |

### Linha 30 · IBSSPLIT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;Tax&gt; Tax<br>                &lt;Rcrd&gt; Record<br>                                &lt;Tp&gt; Type |
| Código | IBSSPLIT |
| Nome | Identificador IBS para Split |
| Descrição | Utilizado para informação do tipo de tributo IBS |
| Comentários | Imposto sobre Bens e Serviços (IBS) |
| Fonte de referência |  |

### Linha 31 · INF

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;Tax&gt; Tax<br>                &lt;Rcrd&gt; Record<br>                                &lt;Ctgy&gt; Category |
| Código | INF |
| Nome | Tributo Informado |
| Descrição | Utilizado para especificar a categoria de valor do tipo de tributo quando o valor corresponde ao inicialmente declarado pelo recebedor ou pelo pagador. |
| Comentários |  |
| Fonte de referência | ProprietaryTaxCategory1Code |

### Linha 32 · BRL

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;Tax&gt; Tax<br>                &lt;Rcrd&gt; Record<br>                                &lt;TaxAmt&gt; TaxAmount<br>                                                                &lt;TtlAmt&gt; TotalAmount<br>                                                                                                                                &lt;Ccy&gt; |
| Código | BRL |
| Nome | Brazilian Real |
| Descrição | Real (R$) |
| Comentários |  |
| Fonte de referência | ActiveOrHistoricCurrencyCode |

### Linha 33 · AGFSS

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;RmtInf&gt; RemittanceInformation<br>                &lt;Strd&gt; Structured<br>                                &lt;RfrdDocInf&gt; ReferredDocumentInformation<br>                                                                &lt;Tp&gt; Type<br>                                                                                                                                &lt;CdOrPrtry&gt; CodeOrProprietary<br>                                                                                                                                                                                                                                                                &lt;Prtry&gt; Proprietary |
| Código | AGFSS |
| Nome | Agente Facilitador de Serviço de Saque |
| Descrição | Pix Saque ou Pix Troco com ressarcimento de custos operacionais (RCO) de participante facilitador de serviço de saque (FSS) que facilita diretamente o serviço de saque. |
| Comentários |  |
| Fonte de referência | ModalidadeAgenteCode |

### Linha 34 · AGTEC

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;RmtInf&gt; RemittanceInformation<br>                &lt;Strd&gt; Structured<br>                                &lt;RfrdDocInf&gt; ReferredDocumentInformation<br>                                                                &lt;Tp&gt; Type<br>                                                                                                                                &lt;CdOrPrtry&gt; CodeOrProprietary<br>                                                                                                                                                                                                                                                                &lt;Prtry&gt; Proprietary |
| Código | AGTEC |
| Nome | Agente Estabelecimento Comercial |
| Descrição | Pix Saque ou Pix Troco com ressarcimento de custos operacionais (RCO) de agente de saque que é um estabelecimento comercial. |
| Comentários |  |
| Fonte de referência |  |

### Linha 35 · AGTOT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;RmtInf&gt; RemittanceInformation<br>                &lt;Strd&gt; Structured<br>                                &lt;RfrdDocInf&gt; ReferredDocumentInformation<br>                                                                &lt;Tp&gt; Type<br>                                                                                                                                &lt;CdOrPrtry&gt; CodeOrProprietary<br>                                                                                                                                                                                                                                                                &lt;Prtry&gt; Proprietary |
| Código | AGTOT |
| Nome | Agente Outra Espécie de Pessoa Jurídica ou Correspondente no País |
| Descrição | Pix Saque ou Pix Troco com ressarcimento de custos operacionais (RCO) de agente de saque que é outra espécie de pessoa jurídica ou correspondente no País |
| Comentários |  |
| Fonte de referência |  |

### Linha 36 · VLCP

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;RmtInf&gt; RemittanceInformation<br>                &lt;Strd&gt; Structured<br>                                &lt;RfrdDocAmt&gt; ReferredDocumentAmount<br>                                                                &lt;AdjstmntAmtAndRsn&gt; AdjustmentAmountAndReason<br>                                                                                                                                &lt;Rsn&gt; Reason |
| Código | VLCP |
| Nome | Valor da compra |
| Descrição | Valor da compra nas transações do tipo Pix Troco. |
| Comentários |  |
| Fonte de referência | RsnAmtCode |

### Linha 37 · VLDN

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;CdtTrfTxInf&gt; CreditTransferTransactionInformation<br>        &lt;RmtInf&gt; RemittanceInformation<br>                &lt;Strd&gt; Structured<br>                                &lt;RfrdDocAmt&gt; ReferredDocumentAmount<br>                                                                &lt;AdjstmntAmtAndRsn&gt; AdjustmentAmountAndReason<br>                                                                                                                                &lt;Rsn&gt; Reason |
| Código | VLDN |
| Nome | Valor do recurso em espécie disponibilizado |
| Descrição | Recurso em espécie disponibilizado ao usuário pagador. |
| Comentários |  |
| Fonte de referência |  |

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | pacs.008&#95;COMP&#95;TROCO&#95;1&#95;msg.xml |
| 3 | pacs.008&#95;CONTA&#95;1&#95;msg.xml |
| 4 | pacs.008&#95;CONTA&#95;10&#95;msg.xml |
| 5 | pacs.008&#95;DINH&#95;ESPEC&#95;1&#95;msg.xml |
| 6 | pacs.008&#95;END&#95;1&#95;msg.xml |
| 7 | pacs.008&#95;END&#95;10&#95;msg.xml |
| 8 | pacs.008&#95;SplitPayment.xml |
