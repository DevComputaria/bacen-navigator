# Criar Solicitação de Devolução

`POST /refunds` · [BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html#operation/createRefund) · [Contrato](contrato.json)



Cria uma solicitação de devolução.

Apenas o participante debitado pode criar uma solicitação de devolução.

## Servidores

- Homologação · `https://dict-h.pi.rsfn.net.br:16522/api/v2`
- Produção · `https://dict.pi.rsfn.net.br:16422/api/v2`

## Políticas

REFUNDS_WRITE

[Regras e limites](../../politicas.md)

## Parâmetros

Sem parâmetros declarados.

## Requisição



`application/xml` · [Estrutura de CreateRefundRequest](../../modelos/CreateRefundRequest.md)

[Exemplo example](request-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<CreateRefundRequest>
    <Signature></Signature>
    <Participant>99999010</Participant>
    <Refund>
        <TransactionId>E9999901012341234123412345678900</TransactionId>
        <RefundReason>FRAUD</RefundReason>
        <RefundAmount>100.00</RefundAmount>
        <RefundDetails>Houve fraude confirmada na transação.</RefundDetails>
    </Refund>
</CreateRefundRequest>
```

## Resposta HTTP 201

Created

`application/xml` · [Estrutura de CreateRefundResponse](../../modelos/CreateRefundResponse.md)

[Exemplo example](201-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<CreateRefundResponse>
    <Signature></Signature>
    <ResponseTime>2020-01-10T10:00:00.000Z</ResponseTime>
    <CorrelationId>a9f13566e19f5ca51329479a5bae60c5</CorrelationId>
    <Refund>
        <TransactionId>E9999901012341234123412345678900</TransactionId>
        <RefundReason>FRAUD</RefundReason>
        <RefundAmount>200.00</RefundAmount>
        <RefundDetails>Transação feita através de QR Code falso em boleto</RefundDetails>
        <Id>91d65e98-97c0-4b0f-b577-73625da1f9fc</Id>
        <Status>OPEN</Status>
        <ContestedParticipant>99999010</ContestedParticipant>
        <RequestingParticipant>99999011</RequestingParticipant>
        <MonitorAccount>false</MonitorAccount>
        <RefundAccount>
            <TaxId>12345678909</TaxId>
            <Participant>99999011</Participant>
            <Branch>0001</Branch>
            <AccountNumber>123456</AccountNumber>
            <AccountType>CACC</AccountType>
        </RefundAccount>
        <CreationTime>2020-01-17T10:00:00.000Z</CreationTime>
        <LastModified>2020-01-17T10:00:00.000Z</LastModified>
    </Refund>
</CreateRefundResponse>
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
