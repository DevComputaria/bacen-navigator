# Cancelar Recuperação de Valores

`POST /funds-recoveries/{FundsRecoveryId}/cancel` · [BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html#operation/cancelFundsRecovery) · [Contrato](contrato.json)



Cancela uma recuperação de valores.

Somente o participante criador da recuperação pode solicitar o cancelamento.

O cancelamento da recuperação de valores cancelará todas as notificações de infração vinculadas, independente do estado, e todas as solicitações de devolução devoluções vinculadas a ela que ainda não estejam fechadas.

  ### Erros
  - `FundsRecoveryOperationInvalid`

## Servidores

- Homologação · `https://dict-h.pi.rsfn.net.br:16522/api/v2`
- Produção · `https://dict.pi.rsfn.net.br:16422/api/v2`

## Políticas

Sem associação literal na tabela oficial. Consultar o backlog.

[Regras e limites](../../politicas.md)

## Parâmetros

- `path` · `FundsRecoveryId` · obrigatório ·  `{"type": "string", "format": "uuid"}`

## Requisição



`application/xml` · [Estrutura de CancelFundsRecoveryRequest](../../modelos/CancelFundsRecoveryRequest.md)

[Exemplo example](request-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<CancelFundsRecoveryRequest>
    <Signature></Signature>
    <Participant>99999010</Participant>
    <FundsRecoveryId>91d65e98-97c0-4b0f-b577-73625da1f9fc</FundsRecoveryId>
</CancelFundsRecoveryRequest>
```

## Resposta HTTP 200

OK

`application/xml` · [Estrutura de CancelFundsRecoveryResponse](../../modelos/CancelFundsRecoveryResponse.md)

[Exemplo example](200-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<CancelFundsRecoveryResponse>
    <Signature></Signature>
    <ResponseTime>2020-01-10T10:00:00.000Z</ResponseTime>
    <CorrelationId>a9f13566e19f5ca51329479a5bae60c5</CorrelationId>
    <FundsRecovery>
        <RootTransactionId>E9999901012341234123412345678900</RootTransactionId>
        <SituationType>SCAM</SituationType>
        <Id>91d65e98-97c0-4b0f-b577-73625da1f9fc</Id>
        <Status>CANCELLED</Status>
        <ReporterParticipant>99999010</ReporterParticipant>
        <CreationTime>2020-01-17T10:00:00.000Z</CreationTime>
        <LastModified>2020-01-17T10:00:00.000Z</LastModified>
    </FundsRecovery>
</CancelFundsRecoveryResponse>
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
