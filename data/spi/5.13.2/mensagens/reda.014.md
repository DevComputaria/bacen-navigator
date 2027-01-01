# reda.014 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/REDA014.xlsx) · [YAML](reda.014.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `reda.014.001.01`

[XSD SPI 1.3](../xsd/reda.014.spi.1.3.xsd)

## reda.014

### Linha 2 · &lt;PtyCreReq&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;PtyCreReq&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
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
| Definição | Definition:Point to point reference, as assigned by the sender, to unambiguously identify the message.<br>Usage: The instructing party has to make sure that MessageIdentification is unique per instructed party for a pre-agreed period. |
| Comentários | Identificação única de cada mensagem enviada |
| Regra para o Brasil | Deve ser preenchido no formato padrão Mxxxxxxxxkkkkkkkkkkkkkkkkkkkkkkk (32 caracteres; case sensitive, isso é, diferencia letras maiúsculas e minúsculas). Considerando que:<br>- M: fixo (1 caractere); <br>- xxxxxxxx:  ISPB do emissor da mensagem  (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br>- kkkkkkkkkkkkkkkkkkkkkkk:  23 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9&#93;{23};<br>O participante direto do SPI deve garantir que o &lt;MsgId&gt; gerado por ele seja único, não se repetindo em qualquer outra mensagem enviada ao sistema. |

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

### Linha 6 · Party &lt;Pty&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | Party &lt;Pty&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 7 · PartyIdentification &lt;PtyId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | PartyIdentification &lt;PtyId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique identification of the party within the system. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 8 · Identification &lt;Id&gt;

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
| Definição | Unique identification of the party. |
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
| Definição | Unique identification of the party. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 10 · ProprietaryIdentification &lt;PrtryId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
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

### Linha 11 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | participanteDireto |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Proprietary information, often a code, issued by the data source scheme issuer. |
| Comentários | Identificação do participante que solicita o registro no SPI |
| Regra para o Brasil | O campo deve ser preenchido com o ISPB do participante direto que solicita o registro. |

### Linha 12 · Issuer &lt;Issr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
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

### Linha 13 · Type &lt;Tp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | Type &lt;Tp&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the type classification of the party. |
| Comentários | Especificação do tipo do Participante do SPI |
| Regra para o Brasil |  |

### Linha 14 · Proprietary &lt;Prtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Proprietary &lt;Prtry&gt; |
| Nome no Brasil | tipoParticipanteIndireto |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | System party type, in a proprietary format. |
| Comentários | Tipo do Participante do SPI |
| Regra para o Brasil | O campo deve ser preenchido com as opções estabelecidas na tabela de domínios. |

### Linha 15 · MarketSpecificAttribute &lt;MktSpcfcAttr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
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

### Linha 16 · Name &lt;Nm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Name &lt;Nm&gt; |
| Nome no Brasil | nomeAtributo |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Specifies the name of the market-specific attribute. |
| Comentários | Nome do atributo |
| Regra para o Brasil | O campo deve ser preenchido com as opções estabelecidas na tabela de domínios. |

### Linha 17 · Value &lt;Val&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Value &lt;Val&gt; |
| Nome no Brasil | cnpjParticipanteIndireto |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 14 caracteres alfanuméricos |
| Definição | Specifies the value of the market-specific attribute. |
| Comentários | Número de Inscrição CNPJ do Participante Indireto |
| Regra para o Brasil | O CNPJ deve ser informado com dígitos verificadores, sem pontos ou traços. |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

### Linha 3 · BCB

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Pty&gt; Party<br>        &lt;PtyId&gt; PartyIdentification<br>                &lt;PrtryId&gt; ProprietaryIdentification<br>                                &lt;Issr&gt; Issuer |
| Código | BCB |
| Nome | Banco Central do Brasil |
| Descrição | Entidade Emissora da Identificação ISPB |
| Comentários | Participante que preenche o Erro/Campo: SPI |
| Fonte de referência | IssrType |

### Linha 4 · IDRT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Pty&gt; Party<br>        &lt;Tp&gt; Type<br>                &lt;Prtry&gt; Proprietary |
| Código | IDRT |
| Nome | Participante Indireto sujeito a registro no SPI |
| Descrição | Tipo de Participante sujeito a registro no SPI |
| Comentários |  |
| Fonte de referência | TipoParticipanteIndiretoCode |

### Linha 5 · CNPJIDRT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Pty&gt; Party<br>        &lt;MktSpcfcAttr&gt; MarketSpecificAttribute<br>                &lt;Nm&gt; Name |
| Código | CNPJIDRT |
| Nome | CNPJ do Participante Indireto sujeito a registro no SPI |
| Descrição | Nome do atributo específico do Participante Indireto |
| Comentários |  |
| Fonte de referência | MarketSpecificNmType |

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | reda.014&#95;msg.xml |
