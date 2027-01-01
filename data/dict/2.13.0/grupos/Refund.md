# Refund

A solicitação de devolução pode ser criada pelo PSP do usuário pagador nos casos em que se verifique falha operacional no sistema de quaisquer dos participantes
envolvidos na transação.

A solicitação de devolução por fraude será criada automaticamente pelo DICT no contexto da Recuperação de Valores.

Uma solicitação de devolução pode ter os seguintes estados:
  - `OPEN` - a solicitação foi criada pelo PSP do usuário pagador
  - `CLOSED` - a solicitação foi analisada pelo PSP do usuário recebedor
  - `CANCELLED` - a solicitação foi cancelada pelo PSP do pagador
