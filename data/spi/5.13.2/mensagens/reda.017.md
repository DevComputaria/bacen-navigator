# reda.017 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/REDA017.xlsx) · [YAML](reda.017.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `reda.017.001.01`

[XSD SPI 1.2](../xsd/reda.017.spi.1.2.xsd)

## reda.017

### Linha 2 · &lt;PtyRpt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;PtyRpt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários | Código da mensagem |
| Regra para o Brasil |  |

### Linha 3 · MessageHeader &lt;MsgHdr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | MessageHeader &lt;MsgHdr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Common business identification for the message. |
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
| Definição | Definition:Point to point reference, as assigned by the sender, to unambiguously identify the message.<br>Usage: The instructing party has to make sure that MessageIdentification is unique per instructed party for a pre-agreed period. |
| Comentários | Identificação única de cada mensagem enviada |
| Regra para o Brasil | Deve ser preenchido no formato padrão Mxxxxxxxxkkkkkkkkkkkkkkkkkkkkkkk (32 caracteres; case sensitive, isso é, diferencia letras maiúsculas e minúsculas). Considerando que:<br>- M:  fixo (1 caractere); <br>- xxxxxxxx:  ISPB do emissor da mensagem  (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br>- kkkkkkkkkkkkkkkkkkkkkkk:  23 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9&#93;{23};<br>O participante direto do SPI deve garantir que o &lt;MsgId&gt; gerado por ele seja único, não se repetindo em qualquer outra mensagem enviada ao sistema. |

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
| Comentários | Data e hora de criação da mensagem pelo participante durante o processo de emissão ao sistema de liquidação, ou data e hora de criação da mensagem pelo sistema de liquidação durante o processo de emissão ao participante. |
| Regra para o Brasil | Deve ser preenchido no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z') |

### Linha 6 · ReportOrError &lt;RptOrErr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | ReportOrError &lt;RptOrErr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides information on report or error resulting from the originating query message. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 7 · PartyReport &lt;PtyRpt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | PartyReport &lt;PtyRpt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Report information about party reference data. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 8 · PartyIdentification &lt;PtyId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | PartyIdentification &lt;PtyId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique identification to unambiguously identify the party within the system. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 9 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique identification to unambiguously identify the party within the system. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 10 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique identification of the party. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 11 · ProprietaryIdentification &lt;PrtryId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | ProprietaryIdentification &lt;PrtryId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique and unambiguous identifier, as assigned to a financial institution using a proprietary identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 12 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | participanteIndireto |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Proprietary information, often a code, issued by the data source scheme issuer. |
| Comentários | Identificação do participante indireto |
| Regra para o Brasil | O campo deve ser preenchido com o ISPB do participante indireto que está com solicitação de registro por novo liquidante suspensa. |

### Linha 13 · Issuer &lt;Issr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Issuer &lt;Issr&gt; |
| Nome no Brasil | BCB |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 3 caracteres alfanuméricos |
| Definição | Entity that assigns the identification. |
| Comentários | Entidade Emissora da Identificação |
| Regra para o Brasil | O campo deve ser preenchido com as opções estabelecidas na tabela de domínios. |

### Linha 14 · PartyOrError &lt;PtyOrErr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | PartyOrError &lt;PtyOrErr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Identifies the returned party reference data or error information. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 15 · SystemParty &lt;SysPty&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | SystemParty &lt;SysPty&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifications of a party defined within a system. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 16 · MarketSpecificAttribute &lt;MktSpcfcAttr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | MarketSpecificAttribute &lt;MktSpcfcAttr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Additional attributes defined by a central security depositary for a party. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 17 · Name &lt;Nm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Name &lt;Nm&gt; |
| Nome no Brasil | nomeAtributo |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 10 caracteres alfanuméricos |
| Definição | Specifies the name of the market-specific attribute. |
| Comentários | Nome do Atributo |
| Regra para o Brasil | O campo deve ser preenchido com as opções estabelecidas na tabela de domínios. |

### Linha 18 · Value &lt;Val&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Value &lt;Val&gt; |
| Nome no Brasil | dataHoraLimiteConfirmacaoEncerramento |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | DateTime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição | Specifies the value of the market-specific attribute. |
| Comentários | Campo de texto informativo que deve ser preenchido com a Data e Hora limite para envio da mensagem confirmando o fim do relacionamento com o participante indireto |
| Regra para o Brasil | Deve ser preenchido no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z') |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

### Linha 3 · BCB

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RptOrErr&gt; ReportOrError<br>        &lt;PtyRpt&gt; PartyReport<br>                &lt;PtyId&gt; PartyIdentification<br>                                &lt;PrtryId&gt; ProprietaryIdentification<br>                                                                &lt;Issr&gt; Issuer |
| Código | BCB |
| Nome | Banco Central do Brasil |
| Descrição | Entidade Emissora da Identificação ISPB |
| Comentários | Participante que preenche o Erro/Campo: SPI |
| Fonte de referência | IssrType |

### Linha 4 · PRAZOCONFI

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RptOrErr&gt; ReportOrError<br>        &lt;PtyRpt&gt; PartyReport<br>                &lt;PtyOrErr&gt; PartyOrError<br>                                &lt;SysPty&gt; SystemParty<br>                                                                &lt;MktSpcfcAttr&gt; MarketSpecificAttribute<br>                                                                                                                                &lt;Nm&gt; Name |
| Código | PRAZOCONFI |
| Nome | Prazo de 24 horas para que o atual liquidante confirme o fim do relacionamento com o participante indireto para o qual há novo pedido de registro em suspenso. |
| Descrição | Prazo de expiração da solicitação de registro de participante Indireto efetivado por outra instituição |
| Comentários | Participante que preenche o Erro/Campo: SPI |
| Fonte de referência | NomeAtributoCode |

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | reda.017&#95;msg.xml |
