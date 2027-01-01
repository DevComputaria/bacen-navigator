# FraudMarker

A marcação de fraude deve ser criada pelo PSP quando há fundada suspeita de cometimento de fraude por um
usuário seu em transações Pix liquidadas fora do SPI ou que tenham sido rejeitadas no SPI ou fora do SPI.

Quando a intenção for marcar um usuário de outro PSP e recuperar os recursos liquidados no SPI, deve ser
criada uma [notificação de infração](#operation/createInfractionReport).
O fechamento da notificação com concordância da contraparte gera automaticamente uma marcação de fraude.

As marcações de fraude sensibilizam contadores que compõem as informações para fins de segurança do Pix.

O criador da marcação de fraude pode cancelá-la a qualquer momento após sua criação. O cancelamento da marcação
de fraude sensibiliza os contadores associados ao usuário, diminuindo-os.

Todas as marcações de fraude criadas são contabilizadas e retornadas ao [consultar estatísticas](#operation/getEntryStatistics).
