# admi.002 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/ADMI002.xlsx) · [YAML](admi.002.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `admi.002.001.01`

[XSD SPI 1.5](../xsd/admi.002.spi.1.5.xsd)

## admi.002

### Linha 2 · &lt;admi.002.001.01&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;admi.002.001.01&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários | Código da mensagem |
| Regra para o Brasil |  |

### Linha 3 · RelatedReference &lt;RltdRef&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | RelatedReference &lt;RltdRef&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Refers to the identification of the message previously received and for which the rejection is notified |
| Comentários | Refere-se à identificação da mensagem recebida anteriormente e para o qual o erro é notificado |
| Regra para o Brasil |  |

### Linha 4 · Reference &lt;Ref&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | Reference &lt;Ref&gt; |
| Nome no Brasil | Referencia |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 33 caracteres alfanuméricos |
| Definição | Business reference of the present message assigned by the party issuing the message. This reference must be unique amongst all messages of the same name sent by the same party. |
| Comentários | Referência da presente mensagem atribuída pela parte que emite a mensagem. Esta referência deve ser única entre todas as mensagens com o mesmo nome enviada pela mesma parte. |
| Regra para o Brasil | Pode conter:<br>(1) PI-ResourceId (Número do protocolo de envio ou recepção de mensagem, informado ao participante no momento da interação com o SPI, com 33 caracteres iniciado por R), quando ocorrer um erro na mensagem e não for possível obter o MsgId, por exemplo, no caso de  uma mensagem que não está no formato ISO 20022; ou, <br>(2) MsgId (com 32 caracteres iniciado por M), quando há erros na validação do XSD em que é possível obter o MsgId, por exemplo, algum campo no formato errado. Além disso, pode ser retornado o MsgId quando o problema não for na mensagem e sim em uma operação específica dentro dessa mensagem, nesse caso necessariamente deverá ser preenchido o campo AdditionalData informando qual é a operação com problema. |

### Linha 5 · Reason &lt;Rsn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | Reason &lt;Rsn&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | General information about the reason of the message rejection |
| Comentários | Informações gerais sobre os motivos do erro da mensagem |
| Regra para o Brasil |  |

### Linha 6 · RejectingPartyReason &lt;RjctgPtyRsn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | RejectingPartyReason &lt;RjctgPtyRsn&gt; |
| Nome no Brasil | MotivoDoErro |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 35 caracteres alfanuméricos |
| Definição | Reason of the rejection provided by the rejecting party |
| Comentários | Motivo do erro |
| Regra para o Brasil | Pode conter: <br>(1) Descrição suscinta do motivo do erro, quando forem identificados pela ICOM no processo de comunicação; ou <br>(2) O texto 'Erro no processamento do SPI', quando os erros forem levantados pelo próprio SPI. |

### Linha 7 · RejectionDateTime &lt;RjctnDtTm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | RejectionDateTime &lt;RjctnDtTm&gt; |
| Nome no Brasil | DataHoraDoErro |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | DateTime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição | Date and time at which the rejection was generated |
| Comentários | Data e hora em que o erro foi gerado |
| Regra para o Brasil | Data e hora em que o erro foi gerado, no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z'). |

### Linha 8 · ErrorLocation &lt;ErrLctn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | ErrorLocation &lt;ErrLctn&gt; |
| Nome no Brasil | LocalizacaoDoErro |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 350 caracteres alfanuméricos |
| Definição | Description of the precise location of the potential error in a message |
| Comentários | Descrição da localização precisa do erro potencial em uma mensagem |
| Regra para o Brasil | Opcional, pode conter o elemento XML em que há erro de formatação ou, nos casos onde os problema de formação do XML impedirem a indicação do elemento, a posição onde o erro ocorre. |

### Linha 9 · ReasonDescription &lt;RsnDesc&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | ReasonDescription &lt;RsnDesc&gt; |
| Nome no Brasil | DescricaoDoErro |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 350 caracteres alfanuméricos |
| Definição | Detailed description of the rejection reason |
| Comentários | Descrição detalhada do motivo do erro |
| Regra para o Brasil | Opcional, pode conter a descrição detalhada do erro ocorrido. |

### Linha 10 · AdditionalData &lt;AddtlData&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | AdditionalData &lt;AddtlData&gt; |
| Nome no Brasil | DadosAdicionaisDoErro |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 1.000 caracteres alfanuméricos |
| Definição | Additional information related to the rejection and meant to allow for the precise identification of the rejection reason. This could include a copy of the rejected message in part or in full. |
| Comentários | Informações adicionais relacionadas ao erro e destinadas a permitir a identificação precisa do motivo do erro. Isso pode incluir uma cópia da mensagem parcial ou totalmente errada |
| Regra para o Brasil | Opcional, podendo conter:<br>(1) EndToEndId=&lt;Preenchido com o EndToEndId da operação, obrigatório quando o erro reportado estiver associado a uma operação;ou <br>(2) ReturnId=&lt;Preenchido com o ReturnId da operação de devolução, deve ser preenchido apenas no caso do erro reportado estar associado a uma devolução&gt; |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

Sem registros de domínio nesta aba.

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | admi.002&#95;SPI&#95;M&#95;msg.xml |
| 3 | admi.002&#95;SPI&#95;R&#95;msg.xml |
