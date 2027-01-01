# FundsRecovery

A recuperação de valores permite devolver à vítima recursos desviados em fraudes e golpes. Esse
processo envolve o rastreamento de transações, bloqueio de saldos, análise das transações pelos
recebedores e devolução dos recursos bloqueados à conta da vítima.

O participante pagador da transação fraudulenta (transação raiz) é quem deve criar a recuperação de
valores da forma mais tempestiva possível.

Os estados possíveis da recuperação de valores são:
  - `CREATED` - recuperação de valores criada.
  - `TRACKED` - grafo de rastreamento de transações criado.
  - `AWAITING_ANALYSIS` - notificações de infração geradas, análise pelos participantes recebedores em andamento.
  - `ANALYSED` - notificações de infração analisadas e fechadas.
  - `REFUNDING` - processo de devolução em andamento.
  - `COMPLETED` - recuperação de valores finalizada.
  - `CANCELLED`- recuperação de valores cancelada.

Ao criar uma recuperação de valores (`CREATED`), uma notificação de infração para a transação raiz é
imediatamente gerada. Dependendo de características da transação, a recuperação de valores poderá envolver
o rastreamento de transações (MED 2.0) ou seguir para a fase de análise.

O DICT iniciará o fluxo automatizado. O rastreamento e o bloqueio utilizam um algoritmo padrão de priorização e são comandados automaticamente pelo
DICT.

O rastreamento envolve a criação de um grafo de rastreamento das transações (`TRACKED`) e a priorização dos
caminhos para bloqueio de saldos.

Quando o bloqueio é comandado, são geradas notificações de infração para as transações suspeitas de fraude
(`AWAITING_ANALYSIS`). Ao receber uma notificação, o participante deve bloquear o saldo e analisar a transação
notificada.

Após a análise de todas as notificações (`ANALYSED`),se a notificação da transação raiz não tiver sido fechada
com `DISAGREED` pelo recebedor, o criador pode iniciar a devolução, que é sempre comandada por ele, entrando no estado `REFUNDING` .

A recuperação de valores é finalizada (`COMPLETED`) quando todas as solicitações de devolução geradas forem fechadas ou quando, após a análise de
todas as notificações, a da transação raiz tiver sido fechada com `DISAGREED`.
