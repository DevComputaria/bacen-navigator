# Criar Notificação de Infração

`POST /infraction-reports` · [BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html#operation/createInfractionReport) · [Contrato](contrato.json)

**Operação obsoleta segundo o BCB.**

Cria uma notificação de infração.

Quando o objetivo da notificação de infração for solicitação de devolução,
quem deve criar a notificação é o PSP do pagador da transação original.
Para o cancelamento de devolução, quem deve criar é o PSP do recebedor da transação original.

### Erros
- `DeprecatedResource`

## Servidores

- Homologação · `https://dict-h.pi.rsfn.net.br:16522/api/v2`
- Produção · `https://dict.pi.rsfn.net.br:16422/api/v2`

## Políticas

INFRACTION_REPORTS_WRITE

[Regras e limites](../../politicas.md)

## Parâmetros

Sem parâmetros declarados.

## Requisição



`application/xml` · [Estrutura de CreateInfractionReportRequest](../../modelos/CreateInfractionReportRequest.md)

[Exemplo SPI](request-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<CreateInfractionReportRequest>
    <Signature></Signature>
    <Participant>99999010</Participant>
    <InfractionReport>
        <TransactionId>E9999901012341234123412345678900</TransactionId>
        <Reason>REFUND_REQUEST</Reason>
        <SituationType>SCAM</SituationType>
        <ReportDetails>Transação feita através de QR Code falso em boleto</ReportDetails>
        <ContactInformation>
            <Email>abc@pix.br</Email>
            <Phone>+5561988887777</Phone>
        </ContactInformation>
    </InfractionReport>
</CreateInfractionReportRequest>
```

## Resposta HTTP 201

Created

`application/xml` · [Estrutura de CreateInfractionReportResponse](../../modelos/CreateInfractionReportResponse.md)

[Exemplo SPI](201-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<CreateInfractionReportResponse>
    <Signature></Signature>
    <ResponseTime>2020-01-10T10:00:00.000Z</ResponseTime>
    <CorrelationId>a9f13566e19f5ca51329479a5bae60c5</CorrelationId>
    <InfractionReport>
        <TransactionId>E9999901012341234123412345678900</TransactionId>
        <Reason>REFUND_REQUEST</Reason>
        <SituationType>SCAM</SituationType>
        <ReportDetails>Transação feita através de QR Code falso em boleto</ReportDetails>
        <Id>91d65e98-97c0-4b0f-b577-73625da1f9fc</Id>
        <Status>OPEN</Status>
        <ReporterParticipant>99999010</ReporterParticipant>
        <CounterpartyParticipant>99999011</CounterpartyParticipant>
        <ContactInformation>
            <Email>abc@pix.br</Email>
            <Phone>+5561988887777</Phone>
        </ContactInformation>
        <CreationTime>2020-01-17T10:00:00.000Z</CreationTime>
        <LastModified>2020-01-17T10:00:00.000Z</LastModified>
    </InfractionReport>
</CreateInfractionReportResponse>
```

## Resposta HTTP 400

Bad Request

`application/problem+xml` · [Estrutura de Problem](../../modelos/Problem.md)

[Exemplo example](400-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<problem xmlns="urn:ietf:rfc:7807">
    <type>https://dict.pi.rsfn.net.br/api/v2/error/BadRequest</type>
    <title>Bad Request</title>
    <status>400</status>
    <detail>Could not parse request body</detail>
</problem>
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
