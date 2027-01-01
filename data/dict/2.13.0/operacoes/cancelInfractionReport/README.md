# Cancelar Notificação de Infração

`POST /infraction-reports/{InfractionReportId}/cancel` · [BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html#operation/cancelInfractionReport) · [Contrato](contrato.json)



Cancela a notificação de infração. Só pode ser realizada pelo participante que criou a notificação.

Não pode ser usado para cancelar notificações de infração oriundas de uma Recuperação de Valores.

O cancelamento de uma notificação de infração fechada com concordância cancelará também a marcação de
fraude associada.

### Idempotência
A operação é idempotente. Caso a notificação já tenha sido cancelada com os mesmos parâmetros,
será retornada resposta equivalente à primeira requisição.

## Servidores

- Homologação · `https://dict-h.pi.rsfn.net.br:16522/api/v2`
- Produção · `https://dict.pi.rsfn.net.br:16422/api/v2`

## Políticas

INFRACTION_REPORTS_WRITE

[Regras e limites](../../politicas.md)

## Parâmetros

- `path` · `InfractionReportId` · obrigatório ·  `{"type": "string", "format": "uuid"}`

## Requisição



`application/xml` · [Estrutura de CancelInfractionReportRequest](../../modelos/CancelInfractionReportRequest.md)

[Exemplo example](request-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<CancelInfractionReportRequest>
    <Signature></Signature>
    <InfractionReportId>91d65e98-97c0-4b0f-b577-73625da1f9fc</InfractionReportId>
    <Participant>12345678</Participant>
</CancelInfractionReportRequest>
```

## Resposta HTTP 200

OK

`application/xml` · [Estrutura de CancelInfractionReportResponse](../../modelos/CancelInfractionReportResponse.md)

[Exemplo example](200-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<CancelInfractionReportResponse>
    <Signature></Signature>
    <ResponseTime>2020-01-10T10:00:00.000Z</ResponseTime>
    <CorrelationId>a9f13566e19f5ca51329479a5bae60c5</CorrelationId>
    <InfractionReport>
        <TransactionId>E9999901012341234123412345678900</TransactionId>
        <Reason>REFUND_REQUEST</Reason>
        <SituationType>SCAM</SituationType>
        <ReportDetails>Transação feita através de QR Code falso em boleto</ReportDetails>
        <Id>91d65e98-97c0-4b0f-b577-73625da1f9fc</Id>
        <FundsRecoveryId>ca1b9c01-ff9e-4a58-90ab-d31512e15ce0</FundsRecoveryId>
        <Status>CANCELLED</Status>
        <ReporterParticipant>99999010</ReporterParticipant>
        <CounterpartyParticipant>99999011</CounterpartyParticipant>
        <ContactInformation>
            <Email>abc@pix.br</Email>
            <Phone>+5561988887777</Phone>
        </ContactInformation>
        <CreationTime>2020-01-17T10:00:00.000Z</CreationTime>
        <LastModified>2020-01-17T10:00:00.000Z</LastModified>
    </InfractionReport>
</CancelInfractionReportResponse>
```

## Resposta HTTP 403

Forbidden

`application/problem+xml` · [Estrutura de Problem](../../modelos/Problem.md)

[Exemplo example](403-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<problem xmlns="urn:ietf:rfc:7807">
  <type>https://dict.pi.rsfn.net.br/api/v2/error/Forbidden</type>
  <title>Forbidden</title>
  <status>403</status>
  <detail>Participant is not allowed to access this resource</detail>
</problem>
```

## Resposta HTTP 404

Not found

`application/problem+xml` · [Estrutura de Problem](../../modelos/Problem.md)

[Exemplo example](404-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<problem xmlns="urn:ietf:rfc:7807">
  <type>https://dict.pi.rsfn.net.br/api/v2/error/NotFound</type>
  <title>Not found</title>
  <status>404</status>
  <detail>Entry associated with given key does not exist</detail>
</problem>
```

## Resposta HTTP 409

Conflict

`application/problem+xml` · [Estrutura de Problem](../../modelos/Problem.md)

[Exemplo example](409-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<problem xmlns="urn:ietf:rfc:7807">
  <type>https://dict.pi.rsfn.net.br/api/v2/error/ResourceConflict</type>
  <title>Conflict</title>
  <status>409</status>
  <detail>This resource is currently being processed by another operation. Please try again in a moment.</detail>
</problem>
```

## Resposta HTTP 503

Service Unavailable

`application/problem+xml` · [Estrutura de Problem](../../modelos/Problem.md)

[Exemplo example](503-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<problem xmlns="urn:ietf:rfc:7807">
  <type>https://dict.pi.rsfn.net.br/api/v2/error/ServiceUnavailable</type>
  <title>Service Unavailable</title>
  <status>503</status>
  <detail>Service is under scheduled maintenance</detail>
</problem>
```
