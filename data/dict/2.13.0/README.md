# DICT 2.13.0

[BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html) · [OpenAPI](openapi.json) · [Manifesto](manifest.json) · [Políticas e erros](politicas.md) · [Histórico](historico.md) · [Backlog](backlog.md)

Os contratos JSON listam parâmetros, respostas, exemplos e caminhos XML observados. Os modelos incluem campos opcionais e variantes da especificação.

## [Vínculo](grupos/Entry.md)

- [createEntry](operacoes/createEntry/README.md) · `POST /entries`
- [getEntry](operacoes/getEntry/README.md) · `GET /entries/{Key}`
- [updateEntry](operacoes/updateEntry/README.md) · `PUT /entries/{Key}`
- [deleteEntry](operacoes/deleteEntry/README.md) · `POST /entries/{Key}/delete`
- [checkKeys](operacoes/checkKeys/README.md) · `POST /keys/check`

## [Reivindicação](grupos/Claim.md)

- [createClaim](operacoes/createClaim/README.md) · `POST /claims`
- [listClaims](operacoes/listClaims/README.md) · `GET /claims`
- [getClaim](operacoes/getClaim/README.md) · `GET /claims/{ClaimId}`
- [acknowledgeClaim](operacoes/acknowledgeClaim/README.md) · `POST /claims/{ClaimId}/acknowledge`
- [confirmClaim](operacoes/confirmClaim/README.md) · `POST /claims/{ClaimId}/confirm`
- [cancelClaim](operacoes/cancelClaim/README.md) · `POST /claims/{ClaimId}/cancel`
- [completeClaim](operacoes/completeClaim/README.md) · `POST /claims/{ClaimId}/complete`

## [Reconciliação](grupos/Reconciliation.md)

- [createSyncVerification](operacoes/createSyncVerification/README.md) · `POST /sync-verifications`
- [createCidSetFile](operacoes/createCidSetFile/README.md) · `POST /cids/files`
- [getCidSetFile](operacoes/getCidSetFile/README.md) · `GET /cids/files/{Id}`
- [listCidSetEvents](operacoes/listCidSetEvents/README.md) · `GET /cids/events`
- [getEntryByCid](operacoes/getEntryByCid/README.md) · `GET /cids/entries/{Cid}`

## [Notificação de Infração](grupos/InfractionReport.md)

- [createInfractionReport](operacoes/createInfractionReport/README.md) · `POST /infraction-reports` · obsoleta
- [listInfractionReport](operacoes/listInfractionReport/README.md) · `GET /infraction-reports`
- [getInfractionReport](operacoes/getInfractionReport/README.md) · `GET /infraction-reports/{InfractionReportId}`
- [updateInfractionReport](operacoes/updateInfractionReport/README.md) · `PUT /infraction-reports/{InfractionReportId}` · obsoleta
- [acknowledgeInfractionReport](operacoes/acknowledgeInfractionReport/README.md) · `POST /infraction-reports/{InfractionReportId}/acknowledge`
- [cancelInfractionReport](operacoes/cancelInfractionReport/README.md) · `POST /infraction-reports/{InfractionReportId}/cancel`
- [closeInfractionReport](operacoes/closeInfractionReport/README.md) · `POST /infraction-reports/{InfractionReportId}/close`

## [Solicitação de Devolução](grupos/Refund.md)

- [createRefund](operacoes/createRefund/README.md) · `POST /refunds`
- [listRefund](operacoes/listRefund/README.md) · `GET /refunds`
- [getRefund](operacoes/getRefund/README.md) · `GET /refunds/{RefundId}`
- [cancelRefund](operacoes/cancelRefund/README.md) · `POST /refunds/{RefundId}/cancel`
- [closeRefund](operacoes/closeRefund/README.md) · `POST /refunds/{RefundId}/close`

## [Recuperação de Valores](grupos/FundsRecovery.md)

- [createFundsRecovery](operacoes/createFundsRecovery/README.md) · `POST /funds-recoveries`
- [getFundsRecovery](operacoes/getFundsRecovery/README.md) · `GET /funds-recoveries/{FundsRecoveryId}`
- [updateFundsRecovery](operacoes/updateFundsRecovery/README.md) · `PUT /funds-recoveries/{FundsRecoveryId}`
- [createTrackingGraph](operacoes/createTrackingGraph/README.md) · `POST /funds-recoveries/{FundsRecoveryId}/tracking-graph` · obsoleta
- [getTrackingGraph](operacoes/getTrackingGraph/README.md) · `GET /funds-recoveries/{FundsRecoveryId}/tracking-graph`
- [blockFundsRecovery](operacoes/blockFundsRecovery/README.md) · `POST /funds-recoveries/{FundsRecoveryId}/block` · obsoleta
- [listFundsRecoveryInfractionReports](operacoes/listFundsRecoveryInfractionReports/README.md) · `GET /funds-recoveries/{FundsRecoveryId}/infraction-reports`
- [refundFundsRecovery](operacoes/refundFundsRecovery/README.md) · `POST /funds-recoveries/{FundsRecoveryId}/refund`
- [listFundsRecoveryRefunds](operacoes/listFundsRecoveryRefunds/README.md) · `GET /funds-recoveries/{FundsRecoveryId}/refunds`
- [cancelFundsRecovery](operacoes/cancelFundsRecovery/README.md) · `POST /funds-recoveries/{FundsRecoveryId}/cancel`

## [Marcação de Fraude](grupos/FraudMarker.md)

- [createFraudMarker](operacoes/createFraudMarker/README.md) · `POST /fraud-markers`
- [listFraudMarkers](operacoes/listFraudMarkers/README.md) · `GET /fraud-markers`
- [getFraudMarker](operacoes/getFraudMarker/README.md) · `GET /fraud-markers/{FraudMarkerId}`
- [cancelFraudMarker](operacoes/cancelFraudMarker/README.md) · `POST /fraud-markers/{FraudMarkerId}/cancel`

## [Estatísticas](grupos/Statistics.md)

- [getPersonStatistics](operacoes/getPersonStatistics/README.md) · `GET /persons/{TaxIdNumber}/statistics`
- [getEntryStatistics](operacoes/getEntryStatistics/README.md) · `GET /entries/{Key}/statistics`

## [Notificação de Evento](grupos/EventNotification.md)

- [listEventNotifications](operacoes/listEventNotifications/README.md) · `GET /event-notifications`

## [Política de Limitação](grupos/Policies.md)

- [bucketStates](operacoes/bucketStates/README.md) · `GET /policies`
- [getPolicy](operacoes/getPolicy/README.md) · `GET /policies/{Policy}`
