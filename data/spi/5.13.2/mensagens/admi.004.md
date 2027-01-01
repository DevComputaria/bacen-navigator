# admi.004 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/ADMI004.xlsx) · [YAML](admi.004.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `admi.004.001.02`

[XSD SPI 1.2](../xsd/admi.004.spi.1.2.xsd)

## admi.004

### Linha 2 · &lt;SysEvtNtfctn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;SysEvtNtfctn&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 3 · EventInformation &lt;EvtInf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | EventInformation &lt;EvtInf&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Detailed information about a system event. |
| Comentários | Informações detalhadas sobre um evento do sistema. |
| Regra para o Brasil |  |

### Linha 4 · EventCode &lt;EvtCd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | EventCode &lt;EvtCd&gt; |
| Nome no Brasil | SPI |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 3 caracteres alfanuméricos |
| Definição | Proprietary code used to specify an event that occurred in a system. |
| Comentários | Código proprietário para especificar um evento ocorrido no sistema |
| Regra para o Brasil | Campo de uso exclusivo do SPI. Deve ser preenchido com o valor = 'SPI'. |

### Linha 5 · EventDescription &lt;EvtDesc&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | EventDescription &lt;EvtDesc&gt; |
| Nome no Brasil | aviso |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 1000 caracteres alfanuméricos |
| Definição | Free text used to describe an event which occurred in a system. |
| Comentários | Descrição de evento ocorrido no sistema |
| Regra para o Brasil | Campo de uso exclusivo do SPI. Descrição detalhada do evento ocorrido no SPI. |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

### Linha 3 · SPI

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;EvtCd&gt; EventCode |
| Código | SPI |
| Nome |  |
| Descrição |  |
| Comentários |  |
| Fonte de referência | EvtCdType |

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | admi.004&#95;msg.xml |
