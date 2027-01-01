# Backlog de revisão do Navigator

A documentação consultada publica um [histórico](historico.md). As tarefas abaixo são do projeto.

- [ ] Confirmar com o BCB os nomes da tabela de políticas sem operationId correspondente. getBucketState, listBucketStates, listInfractionReports, listRefunds.
- [ ] Verificar se POLICIES_READ e POLICIES_LIST correspondem a getPolicy e bucketStates. A associação ainda é uma hipótese.
- [ ] Conferir os pares listInfractionReports/listInfractionReport e listRefunds/listRefund antes de associar limites.
- [ ] Confirmar os limites das operações sem associação literal. A ausência na tabela não implica uso ilimitado.
  - [createFundsRecovery](operacoes/createFundsRecovery/README.md)
  - [getFundsRecovery](operacoes/getFundsRecovery/README.md)
  - [updateFundsRecovery](operacoes/updateFundsRecovery/README.md)
  - [createTrackingGraph](operacoes/createTrackingGraph/README.md)
  - [getTrackingGraph](operacoes/getTrackingGraph/README.md)
  - [blockFundsRecovery](operacoes/blockFundsRecovery/README.md)
  - [listFundsRecoveryInfractionReports](operacoes/listFundsRecoveryInfractionReports/README.md)
  - [refundFundsRecovery](operacoes/refundFundsRecovery/README.md)
  - [listFundsRecoveryRefunds](operacoes/listFundsRecoveryRefunds/README.md)
  - [cancelFundsRecovery](operacoes/cancelFundsRecovery/README.md)
  - [listInfractionReport](operacoes/listInfractionReport/README.md)
  - [listRefund](operacoes/listRefund/README.md)
  - [bucketStates](operacoes/bucketStates/README.md)
  - [getPolicy](operacoes/getPolicy/README.md)
- [ ] Revisar a migração das operações marcadas como obsoletas antes de modelar novos fluxos.
  - [createTrackingGraph](operacoes/createTrackingGraph/README.md)
  - [blockFundsRecovery](operacoes/blockFundsRecovery/README.md)
  - [createInfractionReport](operacoes/createInfractionReport/README.md)
  - [updateInfractionReport](operacoes/updateInfractionReport/README.md)
- [ ] Correlacionar FundsRecovery com o capítulo 20 do Manual Operacional do DICT e o art. 78-N do Regulamento do Pix.
