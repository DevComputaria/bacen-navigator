# Listar Marcações de Fraude

`GET /fraud-markers` · [BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html#operation/listFraudMarkers) · [Contrato](contrato.json)



Lista marcações de fraude realizadas pelo participante para um determinado usuário ou chave Pix.

É obrigatório o uso de um dos parâmetros `taxIdNumber`. A chave informada (`key`) deve, obrigatoriamente, pertencer ao usuário informado no `taxIdNumber`.

Assim como nas demais listagens da API, o parâmetro `limit` determina a quantidade máxima de elementos retornados pela consulta.
A paginação é realizada dentro deste conjunto.

Através do parâmetro opcional status é possível filtrar as marcações de fraude que estão ativas (`REGISTERED`) ou canceladas (`CANCELLED`).

## Servidores

- Homologação · `https://dict-h.pi.rsfn.net.br:16522/api/v2`
- Produção · `https://dict.pi.rsfn.net.br:16422/api/v2`

## Políticas

FRAUD_MARKERS_LIST

[Regras e limites](../../politicas.md)

## Parâmetros

- `query` · `Participant` · opcional · ISPB do partipante direto ou indireto interessado. `{"type": "string", "pattern": "^[A-Z0-9]{8}$"}`

- `query` · `TaxIdNumber` · obrigatório · CPF ou CNPJ do usuário ao qual será associada a marcação de fraude. `{"type": "string", "pattern": "^([0-9]{11}|[A-Z0-9]{12}[0-9]{2})$", "example": "12345678901"}`

- `query` · `Key` · opcional · Chave à qual está associada a marcação de fraude. `{"type": "string", "maxLength": 77, "example": "12345678901"}`

- `query` · `ModifiedAfter` · opcional · Filtra marcações de fraude com data-hora de modificação maior ou igual a `modifiedAfter` `{"type": "string", "format": "date-time"}`

- `query` · `ModifiedBefore` · opcional · Filtra marcações de fraude com data-hora de modificação menor ou igual a `modifiedBefore` `{"type": "string", "format": "date-time"}`

- `query` · `Limit` · opcional · Número limite de marcações de fraude a retornar `{"type": "integer", "default": 20, "maximum": 200}`

- `query` · `page.pageNumber` · opcional · Pagina de elementos a serem retornados na paginação. Valor padrão é 0. `{"type": "integer", "maximum": 200, "default": 0}`

- `query` · `page.itemsPerPage` · opcional · Items por pagina a ser exibido na paginação. Valor padrão é 10. `{"type": "integer", "maximum": 200, "default": 10}`

- `query` · `Status` · opcional · Filtra marcações de fraude com status `REGISTERED` ou `CANCELLED`. `{"$ref": "#/components/schemas/FraudMarkerStatus"}`

## Requisição



Sem corpo documentado.

## Resposta HTTP 200

OK

`application/xml` · [Estrutura de ListFraudMarkersResponse](../../modelos/ListFraudMarkersResponse.md)

[Exemplo example](200-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<ListFraudMarkersResponse>
    <Signature></Signature>
    <ResponseTime>2020-01-10T10:00:00.000Z</ResponseTime>
    <CorrelationId>a9f13566e19f5ca51329479a5bae60c5</CorrelationId>
    <HasMoreElements>true</HasMoreElements>
    <Total>1</Total>
    <FraudMarkers>
        <FraudMarker>
            <Id>91d65e98-97c0-4b0f-b577-73625da1f9fc</Id>
            <Status>REGISTERED</Status>
            <TaxIdNumber>01234567890</TaxIdNumber>
            <FraudType>MULE_ACCOUNT</FraudType>
            <Key>abc@pix.br</Key>
            <CreationTime>2020-01-17T10:00:00.000Z</CreationTime>
            <LastModified>2020-01-17T10:00:00.000Z</LastModified>
            <InfractionReport>
                <Id>91d65e98-97c0-4b0f-b577-73625da1f9fc</Id>
            </InfractionReport>
        </FraudMarker>
    </FraudMarkers>
</ListFraudMarkersResponse>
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
