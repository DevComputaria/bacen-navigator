# reda.041 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/REDA041.xlsx) · [YAML](reda.041.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `reda.041.001.01`

[XSD SPI 1.7](../xsd/reda.041.spi.1.7.xsd)

## reda.041

### Linha 2 · &lt;PtyActvtyAdvc&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;PtyActvtyAdvc&gt; |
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
| Definição | Definition:Point to point reference, as assigned by the sender, to unambiguously identify the message.<br>Usage: The instructing party has to make sure that MessageIdentification is unique per instructed party for a pre-agreed period." |
| Comentários | Identificação única de cada mensagem enviada |
| Regra para o Brasil | Deve ser preenchido no formato padrão Mxxxxxxxxkkkkkkkkkkkkkkkkkkkkkkk (32 caracteres; case sensitive, isso é, diferencia letras maiúsculas e minúsculas). Considerando que:<br> - M:  fixo (1 caractere); <br> - xxxxxxxx:  ISPB do emissor da mensagem  (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br>-  kkkkkkkkkkkkkkkkkkkkkkk:  23 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9&#93;{23};<br>O participante direto do SPI deve garantir que o &lt;MsgId&gt; gerado por ele seja único, não se repetindo em qualquer outra mensagem enviada ao sistema. |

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

### Linha 6 · PartyActivity &lt;PtyActvty&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | PartyActivity &lt;PtyActvty&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Activity report of changes occurred for a party defined in the system. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 7 · Change &lt;Chng&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | Change &lt;Chng&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides information on the actual change occurred to a party. |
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
| Definição | Identifies the party for which the changes are listed in the advice. |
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
| Nome no Brasil | participante |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Proprietary information, often a code, issued by the data source scheme issuer. |
| Comentários | Identificação do participante com os dados alterados. |
| Regra para o Brasil | O campo deve ser preenchido com o ISPB do participante com os dados alterados. |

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
| Comentários | Entidade que emite a identificação |
| Regra para o Brasil | Deve ser preenchido com a opção estabelecida na tabela de domínios. |

### Linha 14 · Record &lt;Rcrd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | Record &lt;Rcrd&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Provides the party data record for which details of the change are provided. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 15 · Other &lt;Othr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Other &lt;Othr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;1..3&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies a proprietary update type. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 16 · FieldName &lt;FldNm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | FieldName &lt;FldNm&gt; |
| Nome no Brasil | valorAlterado |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Name of the field whose value has been changed. |
| Comentários |  |
| Regra para o Brasil | Preenchido com uma das opções da Tabela de Domínios |

### Linha 17 · OldFieldValue &lt;OdFldVal&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | OldFieldValue &lt;OdFldVal&gt; |
| Nome no Brasil | valorAntigo |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 350 caracteres alfanuméricos |
| Definição | Value of the field before the change. |
| Comentários |  |
| Regra para o Brasil | Preenchido com o antigo nome do participante do SPI /<br>Preenchido com o antigo nome reduzido do participante do SPI /<br>Preenchido com a antiga modalidade de participação no Pix. |

### Linha 18 · NewFieldValue &lt;NewFldVal&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | NewFieldValue &lt;NewFldVal&gt; |
| Nome no Brasil | valorNovo |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 350 caracteres alfanuméricos |
| Definição | Value of the field after the change. |
| Comentários |  |
| Regra para o Brasil | Preenchido com o novo nome do participante do SPI /<br>Preenchido com o novo nome reduzido do participante do SPI /<br>Preenchido com a nova modalidade de participação no Pix. |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

### Linha 3 · BCB

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtyActvty&gt; PartyActivity<br>        &lt;Chng&gt; Change<br>                &lt;PtyId&gt; PartyIdentification<br>                                &lt;PrtryId&gt; ProprietaryIdentification<br>                                                                &lt;Issr&gt; Issuer |
| Código | BCB |
| Nome | Banco Central do Brasil |
| Descrição | Entidade Emissora da Identificação ISPB |
| Comentários | Participante que preenche o Erro/Campo: SPI |
| Fonte de referência | IssrType |

### Linha 4 · MODP

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtyActvty&gt; PartyActivity<br>        &lt;Rcrd&gt; Record<br>                &lt;Othr&gt; Other<br>                                &lt;FldNm&gt; FieldName |
| Código | MODP |
| Nome | Modalidade de Participação no Pix |
| Descrição | Modalidade de participação no Arranjo Pix |
| Comentários | O SPI preenche o Campo |
| Fonte de referência | valorAlteradoCode |

### Linha 5 · NOME

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtyActvty&gt; PartyActivity<br>        &lt;Rcrd&gt; Record<br>                &lt;Othr&gt; Other<br>                                &lt;FldNm&gt; FieldName |
| Código | NOME |
| Nome | Nome participante |
| Descrição | Nome completo do participante |
| Comentários | O SPI preenche o Campo |
| Fonte de referência |  |

### Linha 6 · NOMR

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtyActvty&gt; PartyActivity<br>        &lt;Rcrd&gt; Record<br>                &lt;Othr&gt; Other<br>                                &lt;FldNm&gt; FieldName |
| Código | NOMR |
| Nome | Nome Reduzido participante |
| Descrição | Nome reduzido do participante |
| Comentários | O SPI preenche o Campo |
| Fonte de referência |  |

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | reda.041&#95;msg.xml |
