# head.001 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/HEAD001.xlsx) · [YAML](head.001.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `head.001.001.01`

## head.001

### Linha 2 · &lt;AppHdr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| MessageElement/BuildingBlock &lt;XML Tag&gt; | &lt;AppHdr&gt; |
| Nome no Brasil |  |
| Mult. | &#91;1..1&#93; |
| Type |  |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários | Elemento raiz do BAH |
| Regra para o Brasil |  |

### Linha 3 · From &lt;Fr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| MessageElement/BuildingBlock &lt;XML Tag&gt; | From &lt;Fr&gt; |
| Nome no Brasil |  |
| Mult. | &#91;1..1&#93; |
| Type |  |
| Tamanho no Brasil |  |
| Definição | Identification of a person, an organisation or a financial institution. |
| Comentários | Conjunto de elementos do participante pagador |
| Regra para o Brasil |  |

### Linha 4 · FinancialInstitutionIdentification &lt;FIId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| MessageElement/BuildingBlock &lt;XML Tag&gt; | FinancialInstitutionIdentification &lt;FIId&gt; |
| Nome no Brasil |  |
| Mult. | &#91;1..1&#93; |
| Type |  |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 5 · FinancialInstitutionIdentification &lt;FinInstnId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| MessageElement/BuildingBlock &lt;XML Tag&gt; | FinancialInstitutionIdentification &lt;FinInstnId&gt; |
| Nome no Brasil |  |
| Mult. | &#91;1..1&#93; |
| Type |  |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 6 · Other &lt;Othr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| MessageElement/BuildingBlock &lt;XML Tag&gt; | Other &lt;Othr&gt; |
| Nome no Brasil |  |
| Mult. | &#91;1..1&#93; |
| Type |  |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 7 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| MessageElement/BuildingBlock &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | ispbRemetente |
| Mult. | &#91;1..1&#93; |
| Type | string |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Unique and unambiguous identification of a person. |
| Comentários |  |
| Regra para o Brasil | ISPB do remetente da mensagem. Deve ser preenchido com o ISPB do participante direto que enviou a mensagem ao SPI. Caso a mensagem tenha sido enviada pelo próprio SPI, estará preenchido com 00038166. |

### Linha 8 · To &lt;To&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| MessageElement/BuildingBlock &lt;XML Tag&gt; | To &lt;To&gt; |
| Nome no Brasil |  |
| Mult. | &#91;1..1&#93; |
| Type |  |
| Tamanho no Brasil |  |
| Definição | Identification of a person, an organisation or a financial institution. |
| Comentários | Conjunto de elementos do participante recebedor |
| Regra para o Brasil |  |

### Linha 9 · FinancialInstitutionIdentification &lt;FIId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| MessageElement/BuildingBlock &lt;XML Tag&gt; | FinancialInstitutionIdentification &lt;FIId&gt; |
| Nome no Brasil |  |
| Mult. | &#91;1..1&#93; |
| Type |  |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 10 · FinancialInstitutionIdentification &lt;FinInstnId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| MessageElement/BuildingBlock &lt;XML Tag&gt; | FinancialInstitutionIdentification &lt;FinInstnId&gt; |
| Nome no Brasil |  |
| Mult. | &#91;1..1&#93; |
| Type |  |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 11 · Other &lt;Othr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| MessageElement/BuildingBlock &lt;XML Tag&gt; | Other &lt;Othr&gt; |
| Nome no Brasil |  |
| Mult. | &#91;1..1&#93; |
| Type |  |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 12 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| MessageElement/BuildingBlock &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | ispbDestinatario |
| Mult. | &#91;1..1&#93; |
| Type | string |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Unique and unambiguous identification of a person. |
| Comentários |  |
| Regra para o Brasil | ISPB do destinatário da mensagem. Ao enviar a mensagem ao SPI, o participante direto deve preencher o campo com 00038166. Caso a mensagem tenha sido enviada pelo próprio SPI, estará preenchido com o ISPB do participante direto ao qual a mensagem se destina. |

### Linha 13 · BusinessMessageIdentifier &lt;BizMsgIdr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| MessageElement/BuildingBlock &lt;XML Tag&gt; | BusinessMessageIdentifier &lt;BizMsgIdr&gt; |
| Nome no Brasil | tipoMensagem |
| Mult. | &#91;1..1&#93; |
| Type | string |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Unambiguously identifies the Business Message to the MessagingEndpoint that has created the Business Message. |
| Comentários |  |
| Regra para o Brasil | Mesmo valor do campo &lt;MsgId&gt; |

### Linha 14 · MessageDefinitionIdentifier &lt;MsgDefIdr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| MessageElement/BuildingBlock &lt;XML Tag&gt; | MessageDefinitionIdentifier &lt;MsgDefIdr&gt; |
| Nome no Brasil | idMensagem |
| Mult. | &#91;1..1&#93; |
| Type | string |
| Tamanho no Brasil | Máximo 35 caracteres alfanuméricos |
| Definição | Contains the MessageIdentifier that defines the BusinessMessage. It must contain a MessageIdentifier published on the ISO 20022 website. example camt.001.001.03. |
| Comentários |  |
| Regra para o Brasil | Identificador da mensagem ISO SPI Brasil enviada. Ex. pacs.002.spi.20191108 |

### Linha 15 · CreationDate &lt;CreDt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| MessageElement/BuildingBlock &lt;XML Tag&gt; | CreationDate &lt;CreDt&gt; |
| Nome no Brasil | dataHoraCriacaoParaEmissao |
| Mult. | &#91;1..1&#93; |
| Type | dateTime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição | Date and time when this Business Message (header) was created. Note Times must be normalized, using the "Z" annotation. |
| Comentários | Padrão UTC. Ex: 2019-10-21T12:08:15.780Z |
| Regra para o Brasil | Data e Hora de criação da mensagem pelo participante durante o processo de emissão ao sistema de liquidação, ou data e hora de criação da mensagem pelo sistema de liquidação durante o processo de emissão ao participante. Pode conter o mesmo valor do CreationDateTime &lt;CreDtTm&gt; da mensagem, quando existente. |

### Linha 16 · Signature &lt;Sgntr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| MessageElement/BuildingBlock &lt;XML Tag&gt; | Signature &lt;Sgntr&gt; |
| Nome no Brasil | assinatura |
| Mult. | &#91;1..1&#93; |
| Type |  |
| Tamanho no Brasil |  |
| Definição | Contains the digital signature of the Business Entity authorised to sign this Business Message. |
| Comentários | The XML Signature namespace ("http://www.w3.org/2000/09/xmldsig#") allows for different XML elements to be root elements. This means the user has to choose amongst these global elements which one to use as the root element. Only the XML element Signature is allowed. |
| Regra para o Brasil | Assinatura da mensagem no padrão XMLDSIG |

## Exemplos

| Linha | Nome |
| ---: | --- |
