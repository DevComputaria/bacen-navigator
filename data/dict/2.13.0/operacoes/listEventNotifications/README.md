# Listar Notificações de Eventos

`GET /event-notifications` · [BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html#operation/listEventNotifications) · [Contrato](contrato.json)



Lista notificações de eventos.

Opera com mecanismo de paginação, onde o parâmetro `Cursor` é utilizado para navegar entre as páginas.

Cada página contém até 200 notificações de eventos e o cursor é retornado na resposta para a próxima página,
quando houver.

A janela de eventos é de 7 dias a partir do momento da requisição.

## Servidores

- Homologação · `https://dict-h.pi.rsfn.net.br:16522/api/v2`
- Produção · `https://dict.pi.rsfn.net.br:16422/api/v2`

## Políticas

EVENT_LIST

[Regras e limites](../../politicas.md)

## Parâmetros

- `query` · `Participant` · obrigatório · ISPB do partipante direto ou indireto interessado `{"type": "string", "pattern": "^[A-Z0-9]{8}$"}`

- `query` · `IncludeIndirectParticipants` · opcional · Inclui adicionalmente os eventos de participantes indiretos `{"type": "boolean", "default": false}`

- `query` · `Cursor` · opcional · Cursor `{"type": "string"}`

## Requisição



Sem corpo documentado.

## Resposta HTTP 200

OK

`application/xml` · [Estrutura de ListEventNotificationsResponse](../../modelos/ListEventNotificationsResponse.md)

[Exemplo example](200-1.xml)

```xml
<ListEventNotificationsResponse>
    <Signature></Signature>
    <ResponseTime>2020-01-10T10:00:00.000Z</ResponseTime>
    <CorrelationId>a9f13566e19f5ca51329479a5bae60c5</CorrelationId>
    <HasMoreElements>true</HasMoreElements>
    <NextCursor>baARacfFF3fcxlasTRN6</NextCursor>
    <EventNotifications>
        <EventNotification>
            <Id>10000</Id>
            <Event>FUNDS_RECOVERY_ANALYSED</Event>
            <EntityType>FUNDS_RECOVERY</EntityType>
            <EntityId>91d65e98-97c0-4b0f-b577-73625da1f9fc</EntityId>
            <Timestamp>2025-01-10T10:00:00.000Z</Timestamp>
            <Participant>12345678</Participant>
        </EventNotification>
        <EventNotification>
            <Id>10001</Id>
            <Event>FUNDS_RECOVERY_COMPLETED</Event>
            <EntityType>FUNDS_RECOVERY</EntityType>
            <EntityId>91d65e98-97c0-4b0f-b577-73625da1f9fc</EntityId>
            <Timestamp>2025-01-11T10:00:00.000Z</Timestamp>
            <Participant>12345678</Participant>
        </EventNotification>
    </EventNotifications>
</ListEventNotificationsResponse>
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
