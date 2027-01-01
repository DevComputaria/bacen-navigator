# InfractionReport

Uma notificação de infração é utilizada exclusivamente para transações Pix com fundada suspeita de fraude. Elas são originadas pelo DICT no fluxo de [Criação de Recuperação de Valores](#operation/createFundsRecovery).

Uma notificação de infração pode estar em um dos seguintes estados:
  - `OPEN` - a notificação foi criada.
  - `ACKNOWLEDGED` - a notificação foi recebida pelo PSP contraparte.
  - `CLOSED` - a notificação foi analisada pelo PSP e o resultado está disponível.
  - `CANCELLED` - a notificação foi cancelada.

Após aberta (`OPEN`), a notificação de infração deve ser recebida (`ACKNOWLEDGED`) pelo PSP contraparte. Este fará
uma análise e a fechará (`CLOSED`), concordando ou discordando com a notificação de infração.

O fechamento da notificação com concordância do PSP contraparte é pré-condição para que se possa [criar uma solicitação de devolução](#operation/createRefund).
Adicionalmente, o fechamento da notificação com concordância criará uma [marcação de fraude](#operation/createFraudMarker)
associada ao usuário infrator e à chave. Essa marcação pode posteriormente ser [cancelada](#operation/cancelFraudMarker) pelo participante responsável,
nos casos previstos pelo DICT.

A notificação de infração pode ser cancelada (`CANCELLED`) apenas pelo PSP que a abriu, a qualquer momento.
  Notificações de infração vinculadas a uma Recuperação de Valores não podem ser canceladas individualmente.
  Elas são canceladas automaticamente pelo DICT quando a respectiva Recuperação de Valores é cancelada.
  Caso uma notificação já fechada seja cancelada, a marcação de fraude gerada a partir dela também é cancelada automaticamente.

Notificações de infração são criadas a partir do identificador da transação realizada no SPI (EndToEndId).
O prazo máximo para reportar infração em uma transação está no
[Manual Operacional do DICT](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Regulamento_Pix/X_ManualOperacionaldoDICT.pdf).

Cada participante deve realizar _polling_ periódico na lista de notificações para verificar se
existem novas notificações em que é parte. O recebimento da notificação não implica em concordância.
Os níveis de serviço exigidos para as operações com notificações de infração estão definidos no
[Manual de Tempos do Pix](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Regulamento_Pix/IX_ManualdeTemposdoPix.pdf).

> ### 🛈 Nota
> As notificações de infração do tipo `FRAUD` criadas na api v1 não estão mais acessíveis na api v2 nos endpoints de
> notificação de infração. Caso essas notificações sejam acessadas na api v2, será retornado erro _Gone_ com status 410.
> Durante o período de convivência da api v1 e v2, essas notificações deverão ser fechadas ou canceladas via api v1.
> Na api v2, essas notificações podem ser [consultadas](#operation/getFraudMarker) ou [canceladas](#operation/cancelFraudMarker)
> como _marcações de fraude_. Para isso, basta utilizar o id da notificação de infração.
