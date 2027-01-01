# camt.053 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/CAMT053.xlsx) · [YAML](camt.053.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `camt.053.001.08`

[XSD SPI 1.4](../xsd/camt.053.spi.1.4.xsd)

## camt.053

### Linha 2 · &lt;BkToCstmrStmt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;BkToCstmrStmt&gt; |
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
| Definição | Definition: Point to point reference, as assigned by the instructing party, and sent to the next party in the chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure that MessageIdentification is unique per instructed party<br>for a pre-agreed period. |
| Comentários | Identificação única de cada mensagem enviada |
| Regra para o Brasil | Deve ser preenchido no formato padrão Mxxxxxxxxkkkkkkkkkkkkkkkkkkkkkkk (32 caracteres; case sensitive, isso é, diferencia letras maiúsculas e minúsculas). Considerando que:<br>- M: fixo (1 caractere); <br>- xxxxxxxx: ISPB do emissor da mensagem  (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br>- kkkkkkkkkkkkkkkkkkkkkkk:  23 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9{23}&#93;;<br>O participante direto do SPI deve garantir que o &lt;MsgId&gt; gerado por ele seja único, não se repetindo em qualquer outra mensagem enviada ao sistema. |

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

### Linha 6 · Statement &lt;Stmt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | Statement &lt;Stmt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;1..&#42;&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Reports on booked entries and balances for a cash account. |
| Comentários | Conjunto de elementos que fornecem informações sobre a identificação da mensagem original, do participante direto e dos valores envolvidos. |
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
| Definição | Unique identification, as assigned by the account servicer, to unambiguously identify the account statement. |
| Comentários | Identificação da mensagem original de solicitação de saldo ou de remuneração, ou identificação do aviso automático de crédito de remuneração. |
| Regra para o Brasil | - Se for resposta a solicitação de saldo ou de remuneração, o idMensagemOriginal (&lt;Id&gt;) será preenchido com o idMensagem (&lt;MsgId&gt;) da camt.060 original; <br>- Se for mensagem de aviso automático de crédito de remuneração, o idMensagemOriginal (&lt;Id&gt;) será preenchido com um número fixo 0000000000000000000000000000000 (32 zeros). |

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
| Tamanho no Brasil | 8 caracteres alfanúmericos |
| Definição | Identification assigned by an institution. |
| Comentários | Conjunto de elementos usados para identificar o participante direto do SPI que está solicitando a consulta. |
| Regra para o Brasil | Preenchido com o ISPB do participante direto do SPI solicitante da consulta. |

### Linha 12 · Balance &lt;Bal&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | Balance &lt;Bal&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;1..&#42;&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Set of elements used to define the balance as a numerical representation of the net increases and decreases in an account at a specific point in time. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 13 · Type &lt;Tp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Type &lt;Tp&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the nature of a balance. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 14 · CodeOrProprietary &lt;CdOrPrtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | CodeOrProprietary &lt;CdOrPrtry&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Coded or proprietary format balance type. |
| Comentários | Conjunto de elementos usado para especificar o saldo, remuneração e os valores considerados no cálculo da remuneração da Conta PI (natureza e tipo, valor, período informado). |
| Regra para o Brasil |  |

### Linha 15 · Proprietary &lt;Prtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Proprietary &lt;Prtry&gt; |
| Nome no Brasil | tipoValor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Balance type, in a proprietary format. |
| Comentários | Tipo de valor informado. |
| Regra para o Brasil | Preenchido com as opções estabelecidas na tabela de domínios. |

### Linha 16 · Amount &lt;Amt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Amount &lt;Amt&gt; |
| Nome no Brasil | valor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Amount |
| Tamanho no Brasil | · Moeda: 3 caracteres  alfanuméricos e; · Valor:  Máximo 18 caracteres numéricos (2 casas decimais separados por ponto) |
| Definição | Amount of money of the cash balance. |
| Comentários | Valor. |
| Regra para o Brasil | O atributo Ccy é obrigatório e preenchido com "BRL" |

### Linha 17 · CreditDebitIndicator &lt;CdtDbtInd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | CreditDebitIndicator &lt;CdtDbtInd&gt; |
| Nome no Brasil | valorPositivo |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Indicates whether the balance is a credit or a debit balance. |
| Comentários | Indicador de crédito do valor informado. |
| Regra para o Brasil | Como não há possibilidade de número negativo, o campo será preenchido com o código 'CRDT', de acordo com o estabelecido na tabela de domínios. |

### Linha 18 · Date &lt;Dt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Date &lt;Dt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Indicates the date (and time) of the balance. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 19 · DateTime &lt;DtTm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | DateTime &lt;DtTm&gt; |
| Nome no Brasil | dataHoraValor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | DateTime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição | Specified date and time. |
| Comentários | Conjunto de elementos para especificar a data e horário do saldo, da remuneração e dos valores considerados no cálculo da remuneração da Conta PI. |
| Regra para o Brasil | Data/hora no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z'). Correspondente à data/hora:<br>- Do saldo disponível e do saldo bloqueado resultantes após a última operação da instituição tratada pelo SPI no dia-calendário de Brasília especificado, ou após a última operação de dia anterior caso no dia especificado não tenham sido liquidadas operações, caso seja solicitado saldo de dia anterior; <br>- Do saldo disponível e do saldo bloqueado resultantes após a última operação da instituição tratada pelo SPI até o momento da consulta, caso seja solicitado saldo atual;<br>- Do crédito da remuneração da Conta PI;<br>- Do saldo da Conta PI utilizado no cálculo da remuneração da Conta PI, nos termos da regulamentação em vigor;<br>- Dos saldos de Moedas Eletrônicas utilizados no cálculo da remuneração da Conta PI, nos termos da regulamentação em vigor;<br>- De referência para o cálculo do valor do percentual da Média do VSR utilizado no cálculo da remuneração da Conta PI, nos termos da regulamentação em vigor. |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

### Linha 3 · PSSR

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Stmt&gt; Statement<br>        &lt;Bal&gt; Balance<br>                &lt;Tp&gt; Type<br>                                &lt;CdOrPrtry&gt; CodeOrProprietary<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | PSSR |
| Nome | Parcela do Saldo Sujeito à Remuneração |
| Descrição | Parcela do saldo diário da Conta PI sujeito à remuneração de que trata a regulamentação em vigor. |
| Comentários |  |
| Fonte de referência | BalanceTypeCode |

### Linha 4 · REMN

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Stmt&gt; Statement<br>        &lt;Bal&gt; Balance<br>                &lt;Tp&gt; Type<br>                                &lt;CdOrPrtry&gt; CodeOrProprietary<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | REMN |
| Nome | Valor Efetivo da Remuneração |
| Descrição | Valor da remuneração da Conta PI de que trata a regulamentação em vigor. |
| Comentários |  |
| Fonte de referência |  |

### Linha 5 · SABK

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Stmt&gt; Statement<br>        &lt;Bal&gt; Balance<br>                &lt;Tp&gt; Type<br>                                &lt;CdOrPrtry&gt; CodeOrProprietary<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | SABK |
| Nome | Saldo Bloqueado |
| Descrição | Saldo bloqueado na Conta PI para pagamentos instantâneos em processo de liquidação. |
| Comentários |  |
| Fonte de referência |  |

### Linha 6 · SADP

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Stmt&gt; Statement<br>        &lt;Bal&gt; Balance<br>                &lt;Tp&gt; Type<br>                                &lt;CdOrPrtry&gt; CodeOrProprietary<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | SADP |
| Nome | Saldo Disponível |
| Descrição | Saldo total mantido na Conta PI para fins de liquidação de pagamentos instantâneos diminuído do saldo bloqueado. |
| Comentários |  |
| Fonte de referência |  |

### Linha 7 · VSME

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Stmt&gt; Statement<br>        &lt;Bal&gt; Balance<br>                &lt;Tp&gt; Type<br>                                &lt;CdOrPrtry&gt; CodeOrProprietary<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | VSME |
| Nome | Valor do Percentual dos Saldos de Moedas Eletrônicas |
| Descrição | Valor do percentual dos recursos líquidos correspondentes aos saldos de moedas eletrônicas mantidas em contas de pagamento alocados no Banco Central do Brasil utilizado no cálculo do limite para remuneração da Conta PI conforme a regulamentação em vigor. |
| Comentários |  |
| Fonte de referência |  |

### Linha 8 · VVSR

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Stmt&gt; Statement<br>        &lt;Bal&gt; Balance<br>                &lt;Tp&gt; Type<br>                                &lt;CdOrPrtry&gt; CodeOrProprietary<br>                                                                &lt;Prtry&gt; Proprietary |
| Código | VVSR |
| Nome | Valor do Percentual da Média do VSR |
| Descrição | Valor do percentual da média aritmética diária do Valor Sujeito a Recolhimento (VSR) utilizado no cálculo do limite para remuneração da Conta PI conforme a regulamentação em vigor |
| Comentários |  |
| Fonte de referência |  |

### Linha 9 · BRL

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Stmt&gt; Statement<br>        &lt;Bal&gt; Balance<br>                &lt;Amt&gt; Amount<br>                                &lt;Ccy&gt; |
| Código | BRL |
| Nome | Brazilian Real |
| Descrição | Real (R$) |
| Comentários |  |
| Fonte de referência | ActiveOrHistoricCurrencyCode |

### Linha 10 · CRDT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Stmt&gt; Statement<br>        &lt;Bal&gt; Balance<br>                &lt;CdtDbtInd&gt; CreditDebitIndicator |
| Código | CRDT |
| Nome | Credit |
| Descrição | Operation is an increase. |
| Comentários | Saldo, Remuneração e Valores Positivos |
| Fonte de referência | ValorPositivoCode |

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | camt.053&#95;AVISO&#95;REMUNERACAO&#95;msg.xml |
| 3 | camt.053&#95;REMUNERACAO&#95;SOLICITADA&#95;msg.xml |
| 4 | camt.053&#95;SALDO&#95;DATA&#95;ANTERIOR&#95;msg.xml |
| 5 | camt.053&#95;SALDO&#95;MOMENTO&#95;msg.xml |
