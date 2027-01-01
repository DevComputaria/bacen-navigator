# pain.009 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/PAIN009.xlsx) · [YAML](pain.009.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `pain.009.001.07`

[XSD SPI 1.1](../xsd/pain.009.spi.1.1.xsd)

## pain.009

### Linha 2 · &lt;MndtInitnReq&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;MndtInitnReq&gt; |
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
| Definição | Set of characteristics to identify the message and parties playing a role in the mandate initiation, but which are not part of the mandate. |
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
| Definição | Point to point reference, as assigned by the instructing party, and sent to the instructed party, to unambiguously identify the message. The instructing party has to make sure that MessageIdentification is unique per instructed party for a pre-agreed period. |
| Comentários | Identificação única de cada mensagem enviada. |
| Regra para o Brasil | Deve ser preenchido no formato padrão Mxxxxxxxxkkkkkkkkkkkkkkkkkkkkkkk (32 caracteres; case sensitive, isso é, diferencia letras maiúsculas e minúsculas). Considerando que:<br>-  "M":  fixo (1 caractere); <br>-  "xxxxxxxx":  ISPB do emissor da mensagem  (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br>-  "kkkkkkkkkkkkkkkkkkkkkkk":  23 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9&#93;{23};<br>O participante direto do SPI deve garantir que o &lt;MsgId&gt; gerado por ele seja único, não se repetindo em qualquer outra mensagem enviada ao sistema. |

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
| Comentários | Data e hora de criação da mensagem pelo participante durante o processo de emissão ao SPI, ou data e hora de criação da mensagem pelo SPI durante o processo de emissão ao participante. |
| Regra para o Brasil | Deve ser preenchido no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z') |

### Linha 6 · &lt;Mndt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Mndt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;1..&#42;&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Set of elements used to provide the details of the mandate signed between the (ultimate) creditor and the (ultimate) debtor. |
| Comentários |  |
| Regra para o Brasil | O número máximo de repetições para o Mandate &lt;Mndt&gt; será igual a 10. |

### Linha 7 · MandateIdentification &lt;MndtId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | MandateIdentification &lt;MndtId&gt; |
| Nome no Brasil | idRecorrencia |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 29 caracteres |
| Definição | Unique identification, as assigned by the responsible party (such as the creditor) or agent (such as the debtor agent), to unambiguously identify the mandate. |
| Comentários | Identificação única da recorrência para os pagamentos periódicos. |
| Regra para o Brasil | ID da recorrência: RRxxxxxxxxyyyyMMddkkkkkkkkkkk (29 caracteres; "case sensitive", isso é, diferencia letras maiúsculas e minúsculas), sendo:<br>- "R" ou "C":  fixo (1 caractere). "R" caso a recorrência tenha sido criada dentro do Pix, ou "C" caso tenha sido criada pela trilha do Open Finance;<br>- "R" ou "N":  fixo (1 caractere). "R" caso a recorrência permita novas tentativas de pagamento pós vencimento, ou "N" caso não permita novas tentativas.<br>- "xxxxxxxx":  identificação do agente que presta serviço para o usuário recebedor que gerou o &lt;Id&gt;, podendo ser: o ISPB do participante direto, o ISPB do participante indireto ou os 8 primeiros caracteres do CNPJ do prestador de serviço de iniciação (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br>- "yyyyMMdd":  data (8 caracteres) de criação da recorrência. Para a definição da respectiva data deve ser considerado o Horário de Brasília (BRT);<br>- "kkkkkkkkkkk": sequencial criado pelo agente que gerou o &lt;Id&gt; (11 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9&#93;). Deve ser único dentro de cada "yyyyMMdd".<br><br>Dessa forma, o ID da recorrência deve ser formado de acordo com um dos tipos a seguir:<br> - "RRxxxxxxxxyyyyMMddkkkkkkkkkkk"; para recorrência criada dentro do Pix e que permite novas tentativas de pagamento pós vencimento; ou<br> - "RNxxxxxxxxyyyyMMddkkkkkkkkkkk"; para recorrência criada dentro do Pix e que não permite novas tentativas de pagamento pós vencimento; ou<br> - "CRxxxxxxxxyyyyMMddkkkkkkkkkkk"; para recorrência criada pela trilha do Open Finance e que permite novas tentativas de pagamento pós vencimento; ou<br> - "CNxxxxxxxxyyyyMMddkkkkkkkkkkk"; para recorrência criada pela trilha do Open Finance e que não permite novas tentativas de pagamento pós vencimento. |

### Linha 8 · MandateRequestIdentification &lt;MndtReqId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | MandateRequestIdentification &lt;MndtReqId&gt; |
| Nome no Brasil | idSolicitacaoRecorrencia |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 29 caracteres |
| Definição | Identification for the mandate request, as assigned by the initiating party. |
| Comentários | Identificação única da solicitação de confirmação de autorização dos pagamentos periódicos. Esse campo deverá ser utilizado para controle de idempotência. |
| Regra para o Brasil | ID da solicitação de confirmação da recorrência: "SCxxxxxxxxyyyyMMddkkkkkkkkkkk" (29 caracteres; case sensitive, isso é, diferencia letras maiúsculas e minúsculas), sendo:<br> - "SC":  fixo (2 caracteres);<br> - "xxxxxxxx":  ISPB do agente que envia a mensagem pain.009 de solicitação de confirmação da recorrência;<br> - "yyyyMMdd": data (8 caracteres) de criação da mensagem pain.009 de solicitação de confirmação da recorrência. Para a definição da respectiva data deve ser considerado o Horário de Brasília (BRT);<br>- "kkkkkkkkkkk":  sequencial criado pelo agente que gerou a mensagem de solicitação de confirmação da recorrência (11 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9&#93;). Deve ser único dentro de cada "yyyyMMdd". |

### Linha 9 · Occurrences &lt;Ocrncs&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | Occurrences &lt;Ocrncs&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides details of the duration of the mandate and occurrence of the underlying transactions. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 10 · SequenceType &lt;SeqTp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | SequenceType &lt;SeqTp&gt; |
| Nome no Brasil | tipoRecorrencia |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Identifies the underlying transaction sequence as either recurring or one-off. |
| Comentários | Campo obrigatório usado para indicar que se trata de recorrência para pagamentos periódicos. |
| Regra para o Brasil | Campo obrigatório. Preenchido com o domínio 'RCUR'. |

### Linha 11 · Frequency &lt;Frqcy&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Frequency &lt;Frqcy&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Regularity with which instructions are to be created and processed. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 12 · Type &lt;Tp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Type &lt;Tp&gt; |
| Nome no Brasil | tipoFrequencia |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Specifies a frequency in terms of a specified period type. |
| Comentários | Determina se a periodicidade é mensal, anual etc. A combinação desse campo com as datas finais e iniciais da recorrência indica a quantidade de parcelas e as datas de débito periódico. |
| Regra para o Brasil | Campo obrigatório. Preenchido com uma das opções da Tabela de Domínios. |

### Linha 13 · FirstCollectionDate &lt;FrstColltnDt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | FirstCollectionDate &lt;FrstColltnDt&gt; |
| Nome no Brasil | dataInicialRecorrencia |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Date |
| Tamanho no Brasil | YYYY-MM-DD |
| Definição | Date of the first collection of a direct debit as per the mandate. |
| Comentários | Data prevista do primeiro pagamento. |
| Regra para o Brasil | Campo obrigatório. Para a definição da respectiva data deve ser considerado o Horário de Brasília (BRT). |

### Linha 14 · FinalCollectionDate &lt;FnlColltnDt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | FinalCollectionDate &lt;FnlColltnDt&gt; |
| Nome no Brasil | dataFinalRecorrencia |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Date |
| Tamanho no Brasil | YYYY-MM-DD |
| Definição | Date of the final collection of a direct debit as per the mandate. |
| Comentários | Data prevista do último pagamento. |
| Regra para o Brasil | Campo opcional. Deve ser preenchido para autorizações com vigência pré-definida, devendo ser compatível com os valores informados em tipoFrequencia e a dataInicialRecorrencia. Não deve ser preenchido para autorizações por tempo indeterminado.<br><br>Para a definição da respectiva data deve ser considerado o Horário de Brasília (BRT). |

### Linha 15 · TrackingIndicator &lt;TrckgInd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | TrackingIndicator &lt;TrckgInd&gt; |
| Nome no Brasil | indicadorObrigatorio |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Boolean |
| Tamanho no Brasil | 5 caracteres |
| Definição | Specifies whether the direct debit instructions should be automatically re-submitted periodically when bilaterally agreed. |
| Comentários | Campo obrigatório. Sempre será preenchido com 'false', indicando que não será necessário confirmar a autorização novamente antes de cada agendamento. |
| Regra para o Brasil | Campo obrigatório. Preenchido com 'false'. |

### Linha 16 · CollectionAmount &lt;ColltnAmt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | CollectionAmount &lt;ColltnAmt&gt; |
| Nome no Brasil | valor |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Amount |
| Tamanho no Brasil | · Moeda: 3 caracteres  alfanuméricos e; · Valor:  Máximo 18 caracteres numéricos (2 casas decimais separados por ponto) |
| Definição | Fixed amount to be collected from the debtor's account. |
| Comentários | Campo opcional para informar o valor dos pagamentos. |
| Regra para o Brasil | Campo opcional, deve ser preenchido apenas quando o valor dos pagamentos for fixo ou não for sujeito a alteração durante a vigência da autorização. O atributo Ccy é obrigatório e preenchido com "BRL". Deve ser preenchido com valores positivos diferentes de zero. |

### Linha 17 · Adjustment &lt;Adjstmnt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | Adjustment &lt;Adjstmnt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the characteristics of the adjustment applied to the collection amount of a direct debit instruction. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 18 · DateAdjustmentRuleIndicator &lt;DtAdjstmntRuleInd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | DateAdjustmentRuleIndicator &lt;DtAdjstmntRuleInd&gt; |
| Nome no Brasil | IndicadorPisoValorMaximo |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Boolean |
| Tamanho no Brasil | 5 caracteres |
| Definição | Specifies whether an adjustment is to be applied on pre-agreed collection date or not. |
| Comentários | Campo opcional. |
| Regra para o Brasil | Deve ser preenchido apenas caso o usuário recebedor defina um valor de piso para o valor máximo. Nesse caso, deve ser preenchido com 'true'. |

### Linha 19 · Amount &lt;Amt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Amount &lt;Amt&gt; |
| Nome no Brasil | pisoValorMaximo |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Amount |
| Tamanho no Brasil | · Moeda: 3 caracteres  alfanuméricos e; · Valor:  Máximo 18 caracteres numéricos (2 casas decimais separados por ponto) |
| Definição | Pre-agreed amount to increase or decrease the mandate amount as justified per information in the category. |
| Comentários | Valor definido pelo usuário recebedor. Se o usuário pagador atribuir um valor máximo àquela autorização, ele não poderá ser inferior ao piso definido pelo usuário recebedor. |
| Regra para o Brasil | Campo opcional. Valor definido pelo usuário recebedor. Se o usuário pagador atribuir um valor máximo para os pagamentos daquela autorização, ele não poderá ser inferior ao piso definido pelo usuário recebedor. Não pode ser preenchido nas autorizações de valor fixo, ou seja, com campo valor preenchido. O atributo Ccy é obrigatório e preenchido com "BRL". |

### Linha 20 · Creditor &lt;Cdtr&gt;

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
| Definição | Party that signs the mandate and to whom an amount of money is due. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 21 · Name &lt;Nm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Name &lt;Nm&gt; |
| Nome no Brasil | nomeUsuarioRecebedor |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 140 caracteres |
| Definição | Name by which a party is known and which is usually used to identify that party. |
| Comentários | Razão social ou nome fantasia do usuário recebedor, registrados na forma da legislação em vigor - pessoa jurídica que está sendo autorizada a enviar as cobranças relacionadas à recorrência. |
| Regra para o Brasil | Campo obrigatório. |

### Linha 22 · Identification &lt;Id&gt;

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

### Linha 23 · PrivateIdentification &lt;PrvtId&gt;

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

### Linha 24 · Other &lt;Othr&gt;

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

### Linha 25 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | cpfCnpjUsuarioRecebedor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 14 caracteres alfanuméricos |
| Definição | Unique and unambiguous identification of a person. |
| Comentários | Identificação única do usuário recebedor. |
| Regra para o Brasil | Deve ser preenchido com o CNPJ do usuário recebedor. CNPJ com 14 caracteres (com dígitos verificadores). Deve ser informado sem pontos ou traços. |

### Linha 26 · CreditorAgent &lt;CdtrAgt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | CreditorAgent &lt;CdtrAgt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Financial institution servicing an account for the creditor. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 27 · FinancialInstitutionIdentification &lt;FinInstnId&gt;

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
| Definição | Unique and unambiguous identification of a financial institution, as assigned under na internationally recognised or proprietary identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 28 · ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt;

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

### Linha 29 · MemberIdentification &lt;MmbId&gt;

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
| Definição | Identification of a member of a clearing system. |
| Comentários | Conjunto de elementos usado para identificar o participante do usuário recebedor - participante no qual o usuário recebedor detém a conta transacional. Caso o participante do usuário recebedor seja participante indireto do SPI, a busca da identificação do seu liquidante no SPI será realizada por procedimento interno do SPI. |
| Regra para o Brasil | Deve ser preenchido com o ISPB do participante direto ou indireto do SPI, conforme o caso, no qual o usuário recebedor detém a conta transacional. |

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
| Definição | Party that signs the mandate and owes an amount of money to the (ultimate) creditor. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 31 · Identification &lt;Id&gt;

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

### Linha 32 · PrivateIdentification &lt;PrvtId&gt;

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

### Linha 33 · Other &lt;Othr&gt;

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
| Definição | Unique identification of a person, as assigned by an institution, using an identification<br>scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 34 · Identification &lt;Id&gt;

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
| Regra para o Brasil | Deve ser preenchido com CPF ou CNPJ do usuário pagador. O CPF será utilizado com 11 dígitos e o CNPJ com 14 caracteres (ambos com dígitos verificadores). Deve ser informado sem pontos ou traços. |

### Linha 35 · DebtorAccount &lt;DbtrAcct&gt;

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
| Definição | Unambiguous identification of the account of the debtor to which a debit entry will be made as a result of the transaction. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 36 · Identification &lt;Id&gt;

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
| Definição | Unique and unambiguous identification for the account between the account owner and the account servicer. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 37 · Other &lt;Othr&gt;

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

### Linha 38 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | contaUsuarioPagador |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Numeric |
| Tamanho no Brasil | Máximo 20 caracteres numéricos |
| Definição | Identification assigned by an institution. |
| Comentários | Número da conta transacional do usuário pagador. |
| Regra para o Brasil | Campo obrigatório. Deve ser preenchido com o número da conta transacional do usuário pagador, com dígito verificador (se este existir), se houver valor alfanumérico, este deve ser convertido para 0. |

### Linha 39 · Issuer &lt;Issr&gt;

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
| Regra para o Brasil | Campo opcional. Preenchido caso a conta transacional esteja associada a uma agência. Número da agência deve ser informado sem dígito verificador. |

### Linha 40 · DebtorAgent &lt;DbtrAgt&gt;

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
| Definição | Financial institution servicing an account for the debtor. Specifies the details to identify a financial institution. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 41 · FinancialInstitutionIdentification &lt;FinInstnId&gt;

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
| Definição | Unique and unambiguous identification of a financial institution, as assigned under na internationally recognised or proprietary identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 42 · ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt;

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

### Linha 43 · MemberIdentification &lt;MmbId&gt;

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
| Regra para o Brasil | Deve ser preenchido com o ISPB do participante direto ou indireto do SPI, conforme o caso, no qual o usuário pagador detém a conta transacional. |

### Linha 44 · UltimateDebtor &lt;UltmtDbtr&gt;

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
| Definição | Party that signs the mandate and to whom an amount of money is due. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 45 · Name &lt;Nm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Name &lt;Nm&gt; |
| Nome no Brasil | nomeDevedor |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 140 caracteres |
| Definição | Name by which a party is known and which is usually used to identify that party. |
| Comentários | Nome/razão social ou nome fantasia do usuário devedor, registrados na forma da legislação em vigor. |
| Regra para o Brasil | Campo opcional. Caso o devedor seja diferente do usuário pagador, seu preenchimento é obrigatório. Caso contrário, não deve ser preenchido. |

### Linha 46 · Identification &lt;Id&gt;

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

### Linha 47 · PrivateIdentification &lt;PrvtId&gt;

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

### Linha 48 · Other &lt;Othr&gt;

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

### Linha 49 · Identification &lt;Id&gt;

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
| Regra para o Brasil | Campo opcional. Caso o devedor seja diferente do usuário pagador, seu preenchimento é obrigatório. Caso contrário, não deve ser preenchido. Deve ser preenchido com CPF ou CNPJ do usuário devedor. O CPF será utilizado com 11 dígitos e o CNPJ com 14 caracteres (ambos com dígitos verificadores). |

### Linha 50 · ReferredDocument &lt;RfrdDoc&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | ReferredDocument &lt;RfrdDoc&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides information to identify the underlying documents associated with the mandate. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 51 · Number &lt;Nb&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Number &lt;Nb&gt; |
| Nome no Brasil | numeroContrato |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 35 caracteres |
| Definição | Unique and unambiguous identification of the referred document. |
| Comentários | Número, identificador, ou código que representa o objeto da autorização (contrato, pedido etc.). |
| Regra para o Brasil | Campo obrigatório. |

### Linha 52 · CreditorReference &lt;CdtrRef&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | CreditorReference &lt;CdtrRef&gt; |
| Nome no Brasil | descricao |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 35 caracteres |
| Definição | Unique and unambiguous identification as assigned by the creditor to the referred document shared with the debtor for its own reference. |
| Comentários | Campo de texto livre para informações referentes ao contrato que permitam ao usuário pagador reconhecer o objeto dos pagamentos periódicos por meio do Pix Automático. Exemplos de uso: "conta de energia Av. Paulista, 1804"; "serviço de internet banda larga"; "assinatura anual". |
| Regra para o Brasil | Campo opcional. |

### Linha 53 · &lt;SplmtryData&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;SplmtryData&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 54 · &lt;Envlp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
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

### Linha 55 · MandateProcessingDetails &lt;MndtPrcgDtls&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | MandateProcessingDetails &lt;MndtPrcgDtls&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;3..3&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Supplementary Data. Additional information that cannot be captured in the structured elements and/or any other specific<br>block. |
| Comentários | Campo de repetição, do tipo lista de domínios, que traz informações referentes à  à situação da recorrência. |
| Regra para o Brasil | A primeira repetição deve ser preenchida com o domínio 'CRTN' + data/hora associada à criação da recorrência. A segunda repetição deve ser preenchida com o domínio  'CRAT' + data/hora correspondente à criação da solicitação de confirmação da  recorrência . A terceira repetição deve ser preenchida com o domínio 'EXPR' + data/hora associada à expiração da solicitação de confirmação da recorrência. |

### Linha 56 · MandateProcessingType &lt;MndtPrcgTp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | MandateProcessingType &lt;MndtPrcgTp&gt; |
| Nome no Brasil | tipoSituacaoDaRecorrencia |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres |
| Definição |  |
| Comentários |  |
| Regra para o Brasil | Preenchido com uma das opções da Tabela de Domínios. |

### Linha 57 · ProcessingDateTime &lt;PrcgDtTm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | ProcessingDateTime &lt;PrcgDtTm&gt; |
| Nome no Brasil | dataHoraTipoSituacaoDaRecorrencia |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | DateTime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição |  |
| Comentários |  |
| Regra para o Brasil | Deve ser preenchido no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z') |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

### Linha 3 · RCUR

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Mndt&gt; <br>        &lt;Ocrncs&gt; Occurrences<br>                &lt;SeqTp&gt; SequenceType |
| Código | RCUR |
| Nome | Recurring |
| Descrição | Instrução de Pix Automático onde a autorização do pagador é usada para realizar uma série de pagamentos recorrentes. |
| Comentários |  |
| Fonte de referência | SequenceType2Code |

### Linha 4 · MIAN

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Mndt&gt; <br>        &lt;Ocrncs&gt; Occurrences<br>                &lt;Frqcy&gt; Frequency<br>                                &lt;Tp&gt; Type |
| Código | MIAN |
| Nome | SemiAnnual |
| Descrição | Periodicidade Semestral |
| Comentários |  |
| Fonte de referência | Frequency6Code |

### Linha 5 · MNTH

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Mndt&gt; <br>        &lt;Ocrncs&gt; Occurrences<br>                &lt;Frqcy&gt; Frequency<br>                                &lt;Tp&gt; Type |
| Código | MNTH |
| Nome | Monthly |
| Descrição | Periodicidade Mensal |
| Comentários |  |
| Fonte de referência |  |

### Linha 6 · QURT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Mndt&gt; <br>        &lt;Ocrncs&gt; Occurrences<br>                &lt;Frqcy&gt; Frequency<br>                                &lt;Tp&gt; Type |
| Código | QURT |
| Nome | Quarterly |
| Descrição | Periodicidade Trimestral |
| Comentários |  |
| Fonte de referência |  |

### Linha 7 · WEEK

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Mndt&gt; <br>        &lt;Ocrncs&gt; Occurrences<br>                &lt;Frqcy&gt; Frequency<br>                                &lt;Tp&gt; Type |
| Código | WEEK |
| Nome | Weekly |
| Descrição | Periodicidade Semanal |
| Comentários |  |
| Fonte de referência |  |

### Linha 8 · YEAR

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Mndt&gt; <br>        &lt;Ocrncs&gt; Occurrences<br>                &lt;Frqcy&gt; Frequency<br>                                &lt;Tp&gt; Type |
| Código | YEAR |
| Nome | Annual |
| Descrição | Periodicidade Anual |
| Comentários |  |
| Fonte de referência |  |

### Linha 9 · BRL

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Mndt&gt; <br>        &lt;ColltnAmt&gt; CollectionAmount<br>                &lt;Ccy&gt; |
| Código | BRL |
| Nome | Brazilian Real |
| Descrição | Real (R$) |
| Comentários |  |
| Fonte de referência | ActiveCurrencyCode |

### Linha 10 · CRAT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Mndt&gt; <br>        &lt;SplmtryData&gt; <br>                &lt;Envlp&gt; <br>                                &lt;MndtPrcgDtls&gt; MandateProcessingDetails<br>                                                                &lt;MndtPrcgTp&gt; MandateProcessingType |
| Código | CRAT |
| Nome | Criação da solicitação de confirmação |
| Descrição | Data e hora de criação da solicitação de confirmação da recorrência para os pagamentos periódicos |
| Comentários | Deve ser obrigatoriamente utilizado, apenas uma vez, na segunda das 3 repetições do conjunto  MandateProcessingDetails &lt;MndtPrcgDtls&gt; / MandateProcessingType &lt;MndtPrcgTp&gt;. |
| Fonte de referência | MndtPrcgTpPain009Code |

### Linha 11 · CRTN

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Mndt&gt; <br>        &lt;SplmtryData&gt; <br>                &lt;Envlp&gt; <br>                                &lt;MndtPrcgDtls&gt; MandateProcessingDetails<br>                                                                &lt;MndtPrcgTp&gt; MandateProcessingType |
| Código | CRTN |
| Nome | Criação da recorrência para os pagamentos periódicos |
| Descrição | Data e hora da criação da recorrência para os pagamentos periódicos |
| Comentários | Deve ser obrigatoriamente utilizado, apenas uma vez, na primeira das 3 repetições do conjunto  MandateProcessingDetails &lt;MndtPrcgDtls&gt; / MandateProcessingType &lt;MndtPrcgTp&gt;. |
| Fonte de referência |  |

### Linha 12 · EXPR

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Mndt&gt; <br>        &lt;SplmtryData&gt; <br>                &lt;Envlp&gt; <br>                                &lt;MndtPrcgDtls&gt; MandateProcessingDetails<br>                                                                &lt;MndtPrcgTp&gt; MandateProcessingType |
| Código | EXPR |
| Nome | Expiração da solicitação de confirmação |
| Descrição | Data e hora de expiração da solicitação de confirmação da recorrência para os pagamentos periódicos |
| Comentários | Deve ser obrigatoriamente utilizado, apenas uma vez, na terceira das 3 repetições do conjunto  MandateProcessingDetails &lt;MndtPrcgDtls&gt; / MandateProcessingType &lt;MndtPrcgTp&gt;. |
| Fonte de referência |  |

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | pain.009 - solicitação confirmação (1).xml |
