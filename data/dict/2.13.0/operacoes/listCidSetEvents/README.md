# Listar Eventos de CIDs

`GET /cids/events` · [BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html#operation/listCidSetEvents) · [Contrato](contrato.json)



Lista os eventos de CIDs para um tipo de chave do participante, ordenados de forma crescente por `Timestamp`.

A tabela abaixo resume os eventos de CIDs gerados como conseqüência de cada operação.

|  Operação                                            |  Eventos de CID             |
|------------------------------------------------------|-----------------------------|
|  [Criar Vínculo](#operation/createEntry)             | adiciona                    |
|  [Remover Vínculo](#operation/deleteEntry)           | remove                      |
|  [Atualizar Vínculo](#operation/updateEntry)         | remove e adiciona           |
|  [Confirmar Reivindicação](#operation/confirmClaim)  | remove (PSP doador)         |
|  [Concluir Reivindicação](#operation/completeClaim)  | adiciona (PSP reivindicador)|

## Servidores

- Homologação · `https://dict-h.pi.rsfn.net.br:16522/api/v2`
- Produção · `https://dict.pi.rsfn.net.br:16422/api/v2`

## Políticas

CIDS_EVENTS_LIST

[Regras e limites](../../politicas.md)

## Parâmetros

- `query` · `Participant` · obrigatório · ISPB do partipante direto ou indireto interessado `{"type": "string", "pattern": "^[A-Z0-9]{8}$"}`

- `query` · `KeyType` · obrigatório · Tipo de chave `{"$ref": "#/components/schemas/KeyType"}`

- `query` · `StartTime` · opcional · Filtra eventos com data-hora maior ou igual a `StartTime` `{"type": "string", "format": "date-time"}`

- `query` · `EndTime` · opcional · Filtra eventos com data-hora menor ou igual a `EndTime` `{"type": "string", "format": "date-time"}`

- `query` · `Limit` · opcional · Número limite de eventos a retornar `{"type": "integer", "default": 100, "maximum": 200}`

## Requisição



Sem corpo documentado.

## Resposta HTTP 200

OK

`application/xml` · [Estrutura de ListCidSetEventsResponse](../../modelos/ListCidSetEventsResponse.md)

[Exemplo example](200-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<ListCidSetEventsResponse>
    <Signature></Signature>
    <ResponseTime>2020-01-10T10:00:00.000Z</ResponseTime>
    <CorrelationId>a9f13566e19f5ca51329479a5bae60c5</CorrelationId>
    <HasMoreElements>true</HasMoreElements>
    <Participant>12345678</Participant>
    <KeyType>CPF</KeyType>
    <StartTime>2020-01-10T10:00:00.000Z</StartTime>
    <EndTime>2020-01-10T11:00:00.000Z</EndTime>
    <SyncVerifierStart>ed02457b5c41d964dbd2f2a609d63fe1bb7528dbe55e1abf5b52c249cd735797</SyncVerifierStart>
    <SyncVerifierEnd>a592f5fb5bef95a3ec8431ebaf609e1af1e4c1b46edb0475394c5595988c748c</SyncVerifierEnd>
    <CidSetEvents>
        <CidSetEvent>
            <Type>ADDED</Type>
            <Cid>ca978112ca1bbdcafac231b39a23dc4da786eff8147c4e72b9807785afee48bb</Cid>
            <Timestamp>2020-01-10T10:00:00.000Z</Timestamp>
        </CidSetEvent>
        <CidSetEvent>
            <Type>REMOVED</Type>
            <Cid>961b6dd3ede3cb8ecbaacbd68de040cd78eb2ed5889130cceb4c49268ea4d506</Cid>
            <Timestamp>2020-01-10T11:11:11.000Z</Timestamp>
        </CidSetEvent>
    </CidSetEvents>
</ListCidSetEventsResponse>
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
