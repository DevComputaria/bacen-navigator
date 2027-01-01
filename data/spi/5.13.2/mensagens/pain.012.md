# pain.012 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/PAIN012.xlsx) · [YAML](pain.012.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `pain.012.001.07`

[XSD SPI 1.4](../xsd/pain.012.spi.1.4.xsd)

## pain.012

### Linha 2 · &lt;MndtAccptncRpt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;MndtAccptncRpt&gt; |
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
| Definição |  |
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
| Regra para o Brasil | Deve ser preenchido no formato padrão "Mxxxxxxxxkkkkkkkkkkkkkkkkkkkkkkk" (32 caracteres; case sensitive, isso é, diferencia letras maiúsculas e minúsculas). Considerando que:<br> - "M":  fixo (1 caractere); <br> - "xxxxxxxx":  ISPB do emissor da mensagem  (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br> - "kkkkkkkkkkkkkkkkkkkkkkk":  23 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9&#93;{23};<br>O participante direto do SPI deve garantir que o &lt;MsgId&gt; gerado por ele seja único, não se repetindo em qualquer outra mensagem enviada ao sistema. |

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
| Regra para o Brasil | Deve ser preenchido no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z'). |

### Linha 6 · InstructingAgent &lt;InstgAgt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | InstructingAgent &lt;InstgAgt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Agent that instructs the next party in the chain to carry out an instruction. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 7 · FinancialInstitutionIdentification &lt;FinInstnId&gt;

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

### Linha 8 · ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt;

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

### Linha 9 · MemberIdentification &lt;MmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | MemberIdentification &lt;MmbId&gt; |
| Nome no Brasil | participanteEmissor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Identification of a member of a clearing system. |
| Comentários | Preenchido com o ISPB do participante emissor da mensagem. O SPI irá utilizar esse campo para, por meio de um procedimento interno, identificar as contrapartes destinatárias da mensagem. |
| Regra para o Brasil | Deve ser preenchido com o ISPB do participante direto emissor da mensagem. |

### Linha 10 · &lt;UndrlygAccptncDtls&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;UndrlygAccptncDtls&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;1..&#42;&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil | O número máximo de repetições para o &lt;UndrlygAccptncDtls&gt; será igual a 10. |

### Linha 11 · AcceptanceResult &lt;AccptncRslt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | AcceptanceResult &lt;AccptncRslt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides detailed information on the acceptance result. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 12 · Accepted &lt;Accptd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Accepted &lt;Accptd&gt; |
| Nome no Brasil | status |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Boolean |
| Tamanho no Brasil | YesNoIndicator |
| Definição | Indicates whether the mandate request was accepted or rejected. |
| Comentários | Indica se a solicitação de confirmação (pain.009) ou de cancelamento (pain.011) da recorrência para pagamentos periódicos foi aceita pelo participante ou se o usuário pagador confirmou a recorrência para pagamentos periódicos, ou se a confirmação do usuário pagador foi aceita pelo participante do usuário recebedor. |
| Regra para o Brasil | Campo obrigatório. Preenchido com 'true' ou 'false'. Caso seja preenchido com 'false', os campos do Supplementary Data não devem ser preenchidos. |

### Linha 13 · RejectReason &lt;RjctRsn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | RejectReason &lt;RjctRsn&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the reason for the rejection of a mandate request.<br>Reason, in a proprietary form. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 14 · Proprietary &lt;Prtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Proprietary &lt;Prtry&gt; |
| Nome no Brasil | motivoRejeicao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres |
| Definição |  |
| Comentários | Especifica o motivo de rejeição de uma solicitação. |
| Regra para o Brasil | Caso o campo 'status' seja igual a 'true', esse campo não deve ser preenchido. Caso o campo 'status' seja igual a 'false', seu preenchimento é obrigatório com uma das opções estabelecidas na Tabela de Domínios. |

### Linha 15 · OriginalMandate &lt;OrgnlMndt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | OriginalMandate &lt;OrgnlMndt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides the original mandate data. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 16 · OriginalMandate &lt;OrgnlMndt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | OriginalMandate &lt;OrgnlMndt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 17 · MandateIdentification &lt;MndtId&gt;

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
| Definição | Unique identification, as assigned by the responsible party (such as the creditor) or agent (such as the debtor agent), to unambiguously identify the mandate. |
| Comentários | Identifica a recorrência para pagamentos periódicos objeto da solicitação de confirmação ou de cancelamento. |
| Regra para o Brasil | ID da recorrência: "RRxxxxxxxxyyyyMMddkkkkkkkkkkk" (29 caracteres; "case sensitive", isso é, diferencia letras maiúsculas e minúsculas), sendo:<br> - "R" ou "C": fixo (1 caractere). "R" caso a recorrência tenha sido criada dentro do Pix, ou "C" caso tenha sido criada pela trilha do Open Finance;<br> - "R" ou "N": fixo (1 caractere). R caso a recorrência permita o agendamento de novas tentativas de pagamento pós vencimento, ou N caso não permita novas tentativas.<br>- "xxxxxxxx":  identificação do agente que presta serviço para o usuário recebedor que gerou o &lt;Id&gt;, podendo ser: o ISPB do participante direto, o ISPB do participante indireto ou os 8 primeiros caracteres do CNPJ do prestador de serviço de iniciação (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br> - "yyyyMMdd":  data (8 caracteres) de criação da recorrência. Para a definição da respectiva data deve ser considerado o Horário de Brasília (BRT);<br> - "kkkkkkkkkkk":  sequencial criado pelo agente que gerou o &lt;Id&gt; (11 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9&#93;{11}). Deve ser único dentro de cada "yyyyMMdd".<br><br>Dessa forma, o ID da recorrência deve ser formado de acordo com um dos tipos a seguir:<br>- "RRxxxxxxxxyyyyMMddkkkkkkkkkkk"; para recorrência criada dentro do Pix e que permite novas tentativas de pagamento pós vencimento; ou<br> - "RNxxxxxxxxyyyyMMddkkkkkkkkkkk"; para recorrência criada dentro do Pix e que não permite novas tentativas de pagamento pós vencimento; ou<br> - "CRxxxxxxxxyyyyMMddkkkkkkkkkkk"; para recorrência criada pela trilha do Open Finance e que permite novas tentativas de pagamento pós vencimento; ou<br> - "CNxxxxxxxxyyyyMMddkkkkkkkkkkk"; para recorrência criada pela trilha do Open Finance e que não permite novas tentativas de pagamento pós vencimento. |

### Linha 18 · MandateRequestIdentification &lt;MndtReqId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | MandateRequestIdentification &lt;MndtReqId&gt; |
| Nome no Brasil | idInformacaoStatus |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 29 caracteres alfanuméricos |
| Definição | Identification for the mandate request, as assigned by the initiating party. |
| Comentários | Identificação única da informação de status. Esse campo deverá ser utilizado para controle de idempotência. |
| Regra para o Brasil | ID da informação de status de recorrência: "ISxxxxxxxxyyyyMMddkkkkkkkkkkk" (29 caracteres; "case sensitive", isso é, diferencia letras maiúsculas e minúsculas), sendo:<br>- "IS":  fixo (2 caracteres);<br>- "xxxxxxxx":  ISPB do agente que envia a mensagem pain.012;<br>- "yyyyMMdd":  data (8 caracteres) de criação da mensagem pain.012 de informação de status da recorrência. Para a definição da respectiva data deve ser considerado o Horário de Brasília (BRT);<br>- "kkkkkkkkkkk":  sequencial criado pelo agente que gerou a mensagem pain.012 (11 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9&#93;). Deve ser único dentro de cada "yyyyMMdd". |

### Linha 19 · Occurrences &lt;Ocrncs&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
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

### Linha 20 · SequenceType &lt;SeqTp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | SequenceType &lt;SeqTp&gt; |
| Nome no Brasil | tipoRecorrencia |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Identifies the underlying transaction sequence as either recurring or one-off. |
| Comentários | Campo obrigatório usado para indicar que se trata de recorrência para os pagamentos periódicos. |
| Regra para o Brasil | Campo obrigatório. Preenchido com 'RCUR'. |

### Linha 21 · Frequency &lt;Frqcy&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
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

### Linha 22 · Type &lt;Tp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Type &lt;Tp&gt; |
| Nome no Brasil | tipoFrequencia |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Specifies a frequency in terms of a specified period type. |
| Comentários | Determina se a periodicidade é mensal, anual etc. A combinação desse campo com as datas finais e iniciais do pagamento periódico indica a quantidade de parcelas e as datas de débito recorrente. |
| Regra para o Brasil | Campo obrigatório. Preenchido com uma das opções da Tabela de Domínios. |

### Linha 23 · FirstCollectionDate &lt;FrstColltnDt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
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

### Linha 24 · FinalCollectionDate &lt;FnlColltnDt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | FinalCollectionDate &lt;FnlColltnDt&gt; |
| Nome no Brasil | dataFinalRecorrencia |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Date |
| Tamanho no Brasil | YYYY-MM-DD |
| Definição | Date of the final collection of a direct debit as per the mandate. |
| Comentários | Data prevista do último pagamento. |
| Regra para o Brasil | Campo opcional que deve ser preenchido para autorizações com vigência pré-definida, devendo ser compatível com os valores informados em tipoFrequencia e a dataInicialRecorrencia. Não deve ser preenchido para autorizações por tempo indeterminado.<br><br>Para a definição da respectiva data deve ser considerado o Horário de Brasília (BRT). |

### Linha 25 · TrackingIndicator &lt;TrckgInd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | TrackingIndicator &lt;TrckgInd&gt; |
| Nome no Brasil | indicadorObrigatorioOriginal |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Boolean |
| Tamanho no Brasil | 5 caracteres |
| Definição | Specifies whether the direct debit instructions should be automatically re-submitted periodically when bilaterally agreed. |
| Comentários | Campo obrigatório. Sempre será preenchido com 'false', indicando que não será necessário confirmar a autorização antes de cada novo pagamento. |
| Regra para o Brasil | Campo obrigatório. Deve ser preenchido com 'false'. |

### Linha 26 · CollectionAmount &lt;ColltnAmt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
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

### Linha 27 · Creditor &lt;Cdtr&gt;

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
| Definição | Party that signs the mandate and to whom an amount of money is due. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 28 · Name &lt;Nm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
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
| Tamanho no Brasil | 14 caracteres alfanuméricos |
| Definição | Unique and unambiguous identification of a person. |
| Comentários | Identificação única do usuário recebedor. |
| Regra para o Brasil | Deve ser preenchido com o CNPJ do usuário recebedor. CNPJ com 14 caracteres (com dígitos verificadores). Deve ser informado sem pontos ou traços. |

### Linha 33 · CreditorAgent &lt;CdtrAgt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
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

### Linha 34 · FinancialInstitutionIdentification &lt;FinInstnId&gt;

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
| Definição | Unique and unambiguous identification of a financial institution, as assigned under na internationally recognised or proprietary identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 35 · ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt;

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

### Linha 36 · MemberIdentification &lt;MmbId&gt;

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
| Comentários | Conjunto de elementos usado para identificar o participante do usuário recebedor - participante no qual o usuário recebedor detém a conta transacional. Caso o participante do usuário recebedor seja participante indireto do SPI, a busca da identificação do seu liquidante no SPI será realizada por procedimento interno do SPI. |
| Regra para o Brasil | Deve ser preenchido com o ISPB do participante direto ou indireto do SPI, conforme o caso, no qual o usuário recebedor detém a conta transacional. |

### Linha 37 · Debtor &lt;Dbtr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Debtor &lt;Dbtr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | "Party that owes an amount of money to the (ultimate) creditor.<br>Unique and unambiguous identification of a party." |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 38 · PostalAddress &lt;PstlAdr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | PostalAddress &lt;PstlAdr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Information that locates and identifies a specific address, as defined by postal services. |
| Comentários |  |
| Regra para o Brasil | Conjunto obrigatório apenas para a pain.012 enviada pelo participante do usuário pagador para o participante do usuário recebedor informando que o usuário pagador confirmou a recorrência para pagamentos periódicos. |

### Linha 39 · TownName &lt;TwnNm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | TownName &lt;TwnNm&gt; |
| Nome no Brasil | codMunIBGE |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 7 caracteres numéricos |
| Definição | Name of a built-up area, with defined boundaries, and a local government. |
| Comentários | Código de município do usuário pagador no IBGE. |
| Regra para o Brasil | Preenchido com o código de município do usuário pagador no IBGE. No caso em que o participante do usuário pagador não tem conhecimento do domicílio bancário do usuário pagador, deve ser preenchido com ' 0000000' (7 zeros). |

### Linha 40 · Identification &lt;Id&gt;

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

### Linha 41 · PrivateIdentification &lt;PrvtId&gt;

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

### Linha 42 · Other &lt;Othr&gt;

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

### Linha 43 · Identification &lt;Id&gt;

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
| Regra para o Brasil | Deve ser preenchido com CPF ou CNPJ do usuário pagador. O CPF será utilizado com 11 dígitos e o CNPJ com 14 caracteres (ambos com dígitos verificadores). Deve ser informado sem pontos ou traços. |

### Linha 44 · DebtorAccount &lt;DbtrAcct&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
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

### Linha 45 · Identification &lt;Id&gt;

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
| Definição | Unique and unambiguous identification for the account between the account owner and the account servicer. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 46 · Other &lt;Othr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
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

### Linha 47 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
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

### Linha 48 · Issuer &lt;Issr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Issuer &lt;Issr&gt; |
| Nome no Brasil | agenciaUsuarioPagador |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Numeric |
| Tamanho no Brasil | Máximo 4 caracteres numéricos |
| Definição | Entity that assigns the identification. |
| Comentários | Agência do usuário pagador. |
| Regra para o Brasil | Campo opcional. Preenchido caso a conta transacional esteja associda a uma agência. Número da agência deve ser informado sem dígito verificador. |

### Linha 49 · DebtorAgent &lt;DbtrAgt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | DebtorAgent &lt;DbtrAgt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Financial institution servicing an account for the debtor. Specifies the details to identify a financial institution |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 50 · FinancialInstitutionIdentification &lt;FinInstnId&gt;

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
| Definição | Unique and unambiguous identification of a financial institution, as assigned under na internationally recognised or proprietary identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 51 · ClearingSystemMemberIdentification &lt;ClrSysMmbId&gt;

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

### Linha 52 · ClearingSystemMemberIdentification &lt;MmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | ClearingSystemMemberIdentification &lt;MmbId&gt; |
| Nome no Brasil | participanteDoUsuarioPagador |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Identification of a member of a clearing system. |
| Comentários | Conjunto de elementos usado para identificar o participante do usuário pagador - participante no qual o usuário pagador detém a conta transacional. Caso o participante do usuário pagador seja participante indireto do SPI, a busca da identificação do seu liquidante no SPI será realizada por procedimento interno do SPI. |
| Regra para o Brasil | Deve ser preenchido com o ISPB do participante direto ou indireto do SPI, conforme o caso, no qual o usuário pagador detém a conta transacional. |

### Linha 53 · UltimateDebtor &lt;UltmtDbtr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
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

### Linha 54 · Name &lt;Nm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Name &lt;Nm&gt; |
| Nome no Brasil | nomeDevedor |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 140 caracteres |
| Definição | Name by which a party is known and which is usually used to identify that party. |
| Comentários | Nome/razão social ou nome fantasia do usuário devedor, registrados na forma da legislação em vigor. |
| Regra para o Brasil | Caso o devedor seja diferente do usuário pagador, seu preenchimento é obrigatório. Caso contrário, o bloco de elementos &lt;UltmtDbtr&gt; não deve ser preenchido. |

### Linha 55 · Identification &lt;Id&gt;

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

### Linha 56 · PrivateIdentification &lt;PrvtId&gt;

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

### Linha 57 · Other &lt;Othr&gt;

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
| Definição | Unique identification of a person, as assigned by an institution, using an identification<br>scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 58 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 8.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | cpfCnpjDevedor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 11 caracteres numéricos para CPF ou 14 caracteres alfanuméricos para CNPJ |
| Definição | Unique and unambiguous identification of a person. |
| Comentários | Identificação única do devedor. |
| Regra para o Brasil | Caso o devedor seja diferente do usuário pagador, seu preenchimento é obrigatório. Caso contrário, o bloco de elementos &lt;UltmtDbtr&gt; não deve ser preenchido. <br><br>Deve ser preenchido com CPF ou CNPJ do usuário devedor. O CPF será utilizado com 11 dígitos e o CNPJ com 14 caracteres (ambos com dígitos verificadores). |

### Linha 59 · MandateReference &lt;MndtRef&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | MandateReference &lt;MndtRef&gt; |
| Nome no Brasil | idSolicitacaoOriginal |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 29 caracteres alfanuméricos |
| Definição | Reference assigned by a creditor or ultimate creditor for internal usage for the mandate. |
| Comentários | Identificador da mensagem de solicitação original. |
| Regra para o Brasil | Campo opcional. Deve ser preenchido sempre que a pain.012 estiver respondendo outra mensagem, com o identificador: <br>- idSolicitacaoRecorrencia, caso a mensagem de solicitação original for a pain.009;<br>- idInformacaoCancelamento, caso a mensagem de solicitação original for a pain.011;<br>- idInformacaoStatus, caso a mensagem de solicitação original for a pain.012 com statusRecorrencia igual a 'CFDB'. |

### Linha 60 · ReferredDocument &lt;RfrdDoc&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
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

### Linha 61 · Number &lt;Nb&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Number &lt;Nb&gt; |
| Nome no Brasil | numeroContrato |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 35 caracteres |
| Definição | Unique and unambiguous identification of the referred document. |
| Comentários | Número, identificador, ou código que representa o objeto da autorização (contrato, pedido etc.) |
| Regra para o Brasil | Campo obrigatório. |

### Linha 62 · CreditorReference &lt;CdtrRef&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | CreditorReference &lt;CdtrRef&gt; |
| Nome no Brasil | descricao |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 35 caracteres |
| Definição | Unique and unambiguous identification as assigned by the creditor to the referred document shared with the debtor for its own reference. |
| Comentários | Campo de texto livre para informações referentes ao contrato que permitam ao usuário pagador reconhecer o objeto do pagamento periódico por meio do Pix Automático. Exemplos de uso: "conta de energia Av. Paulista, 1804"; "serviço de internet banda larga"; "assinatura anual". |
| Regra para o Brasil | Campo opcional. |

### Linha 63 · &lt;SplmtryData&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;SplmtryData&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 64 · &lt;Envlp&gt;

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

### Linha 65 · MandateProcessingDetails &lt;MndtPrcgDtls&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | MandateProcessingDetails &lt;MndtPrcgDtls&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;0..3&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil | Campo de repetição, do tipo lista de domínios, que traz informações referentes à criação, atualização ou autorização da recorrência para os pagamentos periódicos. Deve ser usada a combinação domínio + data hora (campo abaixo) para indicar a informação desejada. Por exemplo, 'CRTN' + '2023-09-01'00:00:00.000' indica a data/hora de criação da recorrência para os pagamentos periódicos, 'UPDT' + '2023-09-01'00:00:00.000' indica a data/hora da última alteração no status da recorrência para os pagamentos periódicos e 'AUTn' + '2023-09-01'00:00:00.000' indica a data/hora que o usuário pagador autorizou a recorrência para os pagamentos periódicos por meio da jornada n (n = 1, 2, 3 ou 4). Os domínios 'AUT1', 'AUT2', 'AUT3' e 'AUT4' são de preenchimento obrigatório quando MandateStatus &lt;MdtSts&gt; = 'CFDB'. Para os demais MandateStatus &lt;MndtSts&gt;, os domínios 'AUT1',  AUT2', 'AUT3' e 'AUT4' não devem ser preenchidos.<br><br>Dessa forma, quando MndtSts = "PNDG" ou "CCLD" os domínios "CRTN" e "UPDT" devem ser preenchidos, com os DateTime correspondentes. Quando MndtSts = "CFDB", os domínios "CRTN", "UPDT" e "AUTn" devem ser preenchidos, com os DateTime correspondentes (n podendo ser 1, 2, 3 ou 4, de acordo com a jornada que originou a confirmação).<br><br>No caso de n = 3, para pagamento imediato + autorização, "UPDT" deve ser igual a data e hora de recebimento da pacs.002 de confirmação da liquidação pelo PSP do pagador. Nas jornadas 1, 2 e 4 "UPDT" será necessariamente igual a AUTn. |

### Linha 66 · MandateProcessingType &lt;MndtPrcgTp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | MandateProcessingType &lt;MndtPrcgTp&gt; |
| Nome no Brasil | tipoSituacaoDaRecorrencia |
| Mult. ISO |  |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres |
| Definição |  |
| Comentários |  |
| Regra para o Brasil | Preenchido com uma das opções da Tabela de Domínios |

### Linha 67 · ProcessingDateTime &lt;PrcgDtTm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | ProcessingDateTime &lt;PrcgDtTm&gt; |
| Nome no Brasil | dataHoraTipoSituacaoDaRecorrencia |
| Mult. ISO |  |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | DateTime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição |  |
| Comentários |  |
| Regra para o Brasil | Deve ser preenchido no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z'). |

### Linha 68 · MandateStatus &lt;MndtSts&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | MandateStatus &lt;MndtSts&gt; |
| Nome no Brasil | statusRecorrencia |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres |
| Definição |  |
| Comentários | Preenchido com uma das opções da Tabela de Domínios. |
| Regra para o Brasil | Preenchimento obrigatório com uma das opções da Tabela de Domínios quando o campo "status" = "true". Não deve ser preenchido quando "status" = "false" |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

### Linha 3 · AC01

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | AC01 |
| Nome | IncorrectAccountNumber |
| Descrição | Conta não localizada ou não pertencente ao usuário pagador |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário pagador |
| Fonte de referência | MotivoRejeicaoCode |

### Linha 4 · AC04

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | AC04 |
| Nome | ClosedAccountNumber |
| Descrição | Conta transacional do usuário pagador encontra-se encerrada |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário pagador |
| Fonte de referência |  |

### Linha 5 · AC06

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | AC06 |
| Nome | BlockedAccount |
| Descrição | Conta transacional do usuário pagador encontra-se bloqueada |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário pagador |
| Fonte de referência |  |

### Linha 6 · AM05

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | AM05 |
| Nome | Duplication |
| Descrição | Solicitação de confirmação de recorrência para pagamentos periódicos já confirmada previamente ou com status 'PDNG' |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário pagador |
| Fonte de referência |  |

### Linha 7 · AP01

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | AP01 |
| Nome | IncorrectProcessingDateTime |
| Descrição | Divergência no campo de atualização dos dados da recorrência para os pagamentos periódicos e o status da recorrência para os pagamentos periódicos (ex.: falta de sincronização) |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário recebedor / participante do usuário pagador |
| Fonte de referência |  |

### Linha 8 · AP02

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | AP02 |
| Nome | IncorrectDebtorIdentification |
| Descrição | CPF/CNPJ do usuário pagador não localizado ou diferente do constante na pain.009 original. Ou, no caso de cancelamento, o CPF/CNPJ usuário pagador não coincide com o contido nos dados da recorrência para os pagamentos periódicos |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário pagador / participante do usuário recebedor |
| Fonte de referência |  |

### Linha 9 · AP03

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | AP03 |
| Nome | IncorrectDebtorAccountIssuer |
| Descrição | Agência do usuário pagador não localizada |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário pagador |
| Fonte de referência |  |

### Linha 10 · AP04

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | AP04 |
| Nome | IncorrectMandateID |
| Descrição | ID da recorrência inválido ou não corresponde ao original |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário recebedor / participante do usuário pagador |
| Fonte de referência |  |

### Linha 11 · AP05

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | AP05 |
| Nome | IncorrectMandateStatus |
| Descrição | Status da recorrência para os pagamentos periódicos inconsistente |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário recebedor |
| Fonte de referência |  |

### Linha 12 · AP06

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | AP06 |
| Nome | IncorrectCreditorIdentification |
| Descrição | CPF/CNPJ do usuário recebedor diferente do constante na pain.009 ou do payload. Ou, no caso de cancelamento, o CPF/CNPJ usuário recebedor não coincide com o contido nos dados da recorrência para os pagamentos periódicos |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário recebedor / participante do usuário pagador |
| Fonte de referência |  |

### Linha 13 · AP07

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | AP07 |
| Nome | RequestExpired |
| Descrição | Confirmação da recorrência pelo usuário pagador realizada após a expiração ou cancelamento da solicitação de confirmação (pain.009) |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário recebedor |
| Fonte de referência |  |

### Linha 14 · AP08

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | AP08 |
| Nome | AssociatedInstantPaymentNotSettled |
| Descrição | Primeiro pagamento imediato associado à recorrência não foi identificado. (Válido apenas para a Jornada 3 de autorização.) |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário recebedor |
| Fonte de referência |  |

### Linha 15 · AP09

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | AP09 |
| Nome | RequestNotIdentified |
| Descrição | Solicitação de confirmação de recorrência para pagamentos periódicos não foi identificada para viabilizar seu cancelamento. |
| Comentários | Participante que preenche o Erro/Campo:  participante do usuário pagador |
| Fonte de referência |  |

### Linha 16 · AP10

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | AP10 |
| Nome | IncorrectOriginator |
| Descrição | CPF/CNPJ do solicitante do cancelamento não corresponde à identificação do usuário pagador/recebedor ou do PSP pagador/recebedor contidos na recorrência para os pagamentos periódicos. |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário pagador / participante do usuário recebedor |
| Fonte de referência |  |

### Linha 17 · AP11

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | AP11 |
| Nome | IncorrectDebtorAgent |
| Descrição | ISPB do PSP pagador diverge da informação contida na recorrência para pagamentos periódicos |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário pagador / participante do usuário recebedor |
| Fonte de referência |  |

### Linha 18 · AP12

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | AP12 |
| Nome | IncorrectCreditorAgent |
| Descrição | ISPB do PSP recebedor diverge da informação contida na recorrência para pagamentos periódicos |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário pagador / participante do usuário recebedor |
| Fonte de referência |  |

### Linha 19 · AP13

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | AP13 |
| Nome | NotRecognizedByDebtor |
| Descrição | Solicitação de confirmação da recorrência para os pagamentos periódicos rejeitada pelo usuário pagador por não reconhecimento do usuário recebedor |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário pagador. Apenas pode ser usado caso o usuário pagador manifeste o não reconhecimento da solicitação. |
| Fonte de referência |  |

### Linha 20 · AP14

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | AP14 |
| Nome | RejectedByDebtor |
| Descrição | Solicitação de confirmação da recorrência para os pagamentos periódicos rejeitada pelo usuário pagador por não ter interesse no uso do Pix Automático para o usuário recebedor |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário pagador. Apenas pode ser usado caso o usuário pagador manifeste a rejeição da solicitação. |
| Fonte de referência |  |

### Linha 21 · AP15

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | AP15 |
| Nome | NotOffered |
| Descrição | Solicitação de confirmação da recorrência para os pagamentos periódicos rejeitada pelo participante do usuário pagador que optou por não oferecer uso do Pix Automático para cliente pessoa jurídica |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário pagador. |
| Fonte de referência |  |

### Linha 22 · CH16

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | CH16 |
| Nome | ElementContentFormallyIncorrect |
| Descrição | Preenchimento do conteúdo da mensagem incorreto ou incompatível com as regras de negócio. |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário pagador / participante do usuário recebedor |
| Fonte de referência |  |

### Linha 23 · MD01

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | MD01 |
| Nome | NoMandate |
| Descrição | Recorrência objeto da solicitação de cancelamento não existe. Não deve ser utilizado para solicitações de cancelamento de pain.009 com status = 'PDNG'. Ou seja, uma recorrência com status = 'PDNG' deve ser considerada como uma recorrência existente. |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário pagador / participante do usuário recebedor |
| Fonte de referência |  |

### Linha 24 · MD20

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | MD20 |
| Nome | MandateExpired |
| Descrição | Recorrência objeto da solicitação de cancelamento já expirou. |
| Comentários | Participante que preenche o Erro/Campo: participante do usuário pagador / participante do usuário recebedor |
| Fonte de referência |  |

### Linha 25 · SA01

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;AccptncRslt&gt; AcceptanceResult<br>                &lt;RjctRsn&gt; RejectReason<br>                                &lt;Prtry&gt; Proprietary |
| Código | SA01 |
| Nome | SalaryAccountNotAuthorized |
| Descrição | Não é permitida a utilização da conta-salário para a realização das cobranças recorrentes no pix automático. |
| Comentários | Participante que preenche o Erro/Campo:   participante do usuário pagador |
| Fonte de referência |  |

### Linha 26 · RCUR

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;OrgnlMndt&gt; OriginalMandate<br>                &lt;OrgnlMndt&gt; OriginalMandate<br>                                &lt;Ocrncs&gt; Occurrences<br>                                                                &lt;SeqTp&gt; SequenceType |
| Código | RCUR |
| Nome | Recurring |
| Descrição | Instrução de Pix Automático onde a autorização do pagador é usada para realizar uma série de pagamentos recorrentes. |
| Comentários |  |
| Fonte de referência | SequenceType2Code |

### Linha 27 · MIAN

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;OrgnlMndt&gt; OriginalMandate<br>                &lt;OrgnlMndt&gt; OriginalMandate<br>                                &lt;Ocrncs&gt; Occurrences<br>                                                                &lt;Frqcy&gt; Frequency<br>                                                                                                                                &lt;Tp&gt; Type |
| Código | MIAN |
| Nome | SemiAnnual |
| Descrição | Periodicidade Semestral |
| Comentários |  |
| Fonte de referência | Frequency6Code |

### Linha 28 · MNTH

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;OrgnlMndt&gt; OriginalMandate<br>                &lt;OrgnlMndt&gt; OriginalMandate<br>                                &lt;Ocrncs&gt; Occurrences<br>                                                                &lt;Frqcy&gt; Frequency<br>                                                                                                                                &lt;Tp&gt; Type |
| Código | MNTH |
| Nome | Monthly |
| Descrição | Periodicidade Mensal |
| Comentários |  |
| Fonte de referência |  |

### Linha 29 · QURT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;OrgnlMndt&gt; OriginalMandate<br>                &lt;OrgnlMndt&gt; OriginalMandate<br>                                &lt;Ocrncs&gt; Occurrences<br>                                                                &lt;Frqcy&gt; Frequency<br>                                                                                                                                &lt;Tp&gt; Type |
| Código | QURT |
| Nome | Quarterly |
| Descrição | Periodicidade Trimestral |
| Comentários |  |
| Fonte de referência |  |

### Linha 30 · WEEK

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;OrgnlMndt&gt; OriginalMandate<br>                &lt;OrgnlMndt&gt; OriginalMandate<br>                                &lt;Ocrncs&gt; Occurrences<br>                                                                &lt;Frqcy&gt; Frequency<br>                                                                                                                                &lt;Tp&gt; Type |
| Código | WEEK |
| Nome | Weekly |
| Descrição | Periodicidade Semanal |
| Comentários |  |
| Fonte de referência |  |

### Linha 31 · YEAR

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;OrgnlMndt&gt; OriginalMandate<br>                &lt;OrgnlMndt&gt; OriginalMandate<br>                                &lt;Ocrncs&gt; Occurrences<br>                                                                &lt;Frqcy&gt; Frequency<br>                                                                                                                                &lt;Tp&gt; Type |
| Código | YEAR |
| Nome | Annual |
| Descrição | Periodicidade Anual |
| Comentários |  |
| Fonte de referência |  |

### Linha 32 · BRL

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;OrgnlMndt&gt; OriginalMandate<br>                &lt;OrgnlMndt&gt; OriginalMandate<br>                                &lt;ColltnAmt&gt; CollectionAmount<br>                                                                &lt;Ccy&gt; |
| Código | BRL |
| Nome | Brazilian Real |
| Descrição | Real (R$) |
| Comentários |  |
| Fonte de referência | ActiveCurrencyCode |

### Linha 33 · AUT1

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;SplmtryData&gt; <br>                &lt;Envlp&gt; <br>                                &lt;MndtPrcgDtls&gt; MandateProcessingDetails<br>                                                                &lt;MndtPrcgTp&gt; MandateProcessingType |
| Código | AUT1 |
| Nome | Autorização para os pagamentos periódicos via jornada 1 |
| Descrição | Data e hora da autorização da recorrência para os pagamentos periódicos pelo usuário pagador |
| Comentários | Utilizado quando a autorização tiver sido efetivada através da jornada 1, conforme consta no Manual de Fluxos do Processo de Efetivação do Pix. |
| Fonte de referência | MndtPrcgTpPain012Code |

### Linha 34 · AUT2

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;SplmtryData&gt; <br>                &lt;Envlp&gt; <br>                                &lt;MndtPrcgDtls&gt; MandateProcessingDetails<br>                                                                &lt;MndtPrcgTp&gt; MandateProcessingType |
| Código | AUT2 |
| Nome | Autorização para os pagamentos periódicos via jornada 2 |
| Descrição | Data e hora da autorização da recorrência para os pagamentos periódicos pelo usuário pagador |
| Comentários | Utilizado quando a autorização tiver sido efetivada através da jornada 2, conforme consta no Manual de Fluxos do Processo de Efetivação do Pix. |
| Fonte de referência |  |

### Linha 35 · AUT3

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;SplmtryData&gt; <br>                &lt;Envlp&gt; <br>                                &lt;MndtPrcgDtls&gt; MandateProcessingDetails<br>                                                                &lt;MndtPrcgTp&gt; MandateProcessingType |
| Código | AUT3 |
| Nome | Autorização para os pagamentos periódicos via jornada 3 |
| Descrição | Data e hora da autorização da recorrência para os pagamentos periódicos pelo usuário pagador |
| Comentários | Utilizado quando a autorização tiver sido efetivada através da jornada 3, conforme consta no Manual de Fluxos do Processo de Efetivação do Pix. |
| Fonte de referência |  |

### Linha 36 · AUT4

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;SplmtryData&gt; <br>                &lt;Envlp&gt; <br>                                &lt;MndtPrcgDtls&gt; MandateProcessingDetails<br>                                                                &lt;MndtPrcgTp&gt; MandateProcessingType |
| Código | AUT4 |
| Nome | Autorização para os pagamentos periódicos via jornada 4 |
| Descrição | Data e hora da autorização da recorrência para os pagamentos periódicos pelo usuário pagador |
| Comentários | Utilizado quando a autorização tiver sido efetivada através da jornada 4, conforme consta no Manual de Fluxos do Processo de Efetivação do Pix. |
| Fonte de referência |  |

### Linha 37 · CRTN

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;SplmtryData&gt; <br>                &lt;Envlp&gt; <br>                                &lt;MndtPrcgDtls&gt; MandateProcessingDetails<br>                                                                &lt;MndtPrcgTp&gt; MandateProcessingType |
| Código | CRTN |
| Nome | Criação da recorrência para os pagamentos periódicos |
| Descrição | Data e hora de criação da recorrência para os pagamentos periódicos |
| Comentários |  |
| Fonte de referência |  |

### Linha 38 · UPDT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;SplmtryData&gt; <br>                &lt;Envlp&gt; <br>                                &lt;MndtPrcgDtls&gt; MandateProcessingDetails<br>                                                                &lt;MndtPrcgTp&gt; MandateProcessingType |
| Código | UPDT |
| Nome | Atualização do status da recorrência para os pagamentos periódicos |
| Descrição | Data e hora da última atualização do status da recorrência para os pagamentos periódicos |
| Comentários |  |
| Fonte de referência |  |

### Linha 39 · CCLD

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;SplmtryData&gt; <br>                &lt;Envlp&gt; <br>                                &lt;MndtSts&gt; MandateStatus |
| Código | CCLD |
| Nome | Cancelada |
| Descrição | Recorrência para os pagamentos periódicos cancelada |
| Comentários | Deve ser utilizado quando a pain.012 estiver sendo enviada em resposta a uma pain.011 |
| Fonte de referência | MndtStsCode |

### Linha 40 · CFDB

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;SplmtryData&gt; <br>                &lt;Envlp&gt; <br>                                &lt;MndtSts&gt; MandateStatus |
| Código | CFDB |
| Nome | Confirmado pelo usuário pagador |
| Descrição | Recorrência para os pagamentos periódicos confirmada pelo usuário pagador |
| Comentários |  |
| Fonte de referência |  |

### Linha 41 · PDNG

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;UndrlygAccptncDtls&gt; <br>        &lt;SplmtryData&gt; <br>                &lt;Envlp&gt; <br>                                &lt;MndtSts&gt; MandateStatus |
| Código | PDNG |
| Nome | Pendente de confirmação |
| Descrição | Recorrência para os pagamentos periódicos pendente de confirmação pelo usuário pagador |
| Comentários | Deve ser utilizado quando a pain.012 estiver sendo enviada em resposta a uma pain.009 |
| Fonte de referência |  |

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | pain.012 - aceitação cancelamento solic (pain.011).xml |
| 3 | pain.012 - aceitação da pain.009 (jornada1-a).xml |
| 4 | pain.012 - confirmação cancelamento autorização (pain.011).xml |
| 5 | pain.012 - confirmação do recebimento psp rec (jornada1-c).xml |
| 6 | pain.012 - confirmação do usuário pagador (geral).xml |
| 7 | pain.012 - confirmação do usuário pagador (jornada1-b).xml |
| 8 | pain.012 - erro geral conteúdo - resposta psp recebedor.xml |
| 9 | pain.012 - erro pag imediato - resp psp recebedor.xml |
| 10 | pain.012 - rejeição cancelamento autorização (pain.011).xml |
| 11 | pain.012 - rejeição da pain.009 (jornada1-a).xml |
| 12 | pain.012 - rejeição do usuário pagador (jornada1-b).xml |
| 13 | pain.012 - resposta psp recebedor (geral).xml |
