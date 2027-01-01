# Listar Reivindicações

`GET /claims` · [BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html#operation/listClaims) · [Contrato](contrato.json)



Obtém uma lista de reivindicações, ordenada de forma crescente pelo campo `LastModified`, de acordo com os filtros passados.

Observações:
- Ao percorrer a lista em intervalos de tempo fechados, recomendável para que não se pule nenhum elemento, alguns elementos retornados poderão se repetir.
- O comportamento dos filtros `isDonor` e `isClaimer`, quando os valores passados são iguais, é disjuntivo: são retornadas reinvidicações em que
o participante é doador OU reivindicador.

## Servidores

- Homologação · `https://dict-h.pi.rsfn.net.br:16522/api/v2`
- Produção · `https://dict.pi.rsfn.net.br:16422/api/v2`

## Políticas

CLAIMS_LIST_WITH_ROLE, CLAIMS_LIST_WITHOUT_ROLE

[Regras e limites](../../politicas.md)

## Parâmetros

- `query` · `Participant` · obrigatório · ISPB do partipante direto ou indireto interessado `{"type": "string", "pattern": "^[A-Z0-9]{8}$"}`

- `query` · `IncludeIndirectParticipants` · opcional · Inclui adicionalmente as reivindicações de participantes indiretos `{"type": "boolean", "default": false}`

- `query` · `IsDonor` · opcional · Restringe a reivindicações em que o participante é doador `{"type": "boolean"}`

- `query` · `IsClaimer` · opcional · Restringe a reivindicações em que o participante é reivindicador `{"type": "boolean"}`

- `query` · `Status` · opcional · Lista de ClaimStatus a serem pesquisados `{"type": "array", "items": {"$ref": "#/components/schemas/ClaimStatus"}}`

- `query` · `Type` · opcional · Tipo de reivindicação `{"$ref": "#/components/schemas/ClaimType"}`

- `query` · `ModifiedAfter` · opcional · Filtra reivindicações com data-hora de modificação maior ou igual a `modifiedAfter` `{"type": "string", "format": "date-time"}`

- `query` · `ModifiedBefore` · opcional · Filtra reivindicações com data-hora de modificação menor ou igual a `modifiedBefore` `{"type": "string", "format": "date-time"}`

- `query` · `Limit` · opcional · Número limite de reivindicações a retornar `{"type": "integer", "default": 20, "maximum": 200}`

## Requisição



Sem corpo documentado.

## Resposta HTTP 200

OK

`application/xml` · [Estrutura de ListClaimsResponse](../../modelos/ListClaimsResponse.md)

[Exemplo example](200-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<ListClaimsResponse>
    <Signature></Signature>
    <ResponseTime>2020-01-10T10:00:00.000Z</ResponseTime>
    <CorrelationId>a9f13566e19f5ca51329479a5bae60c5</CorrelationId>
    <HasMoreElements>true</HasMoreElements>
    <Claims>
        <Claim>
            <Type>OWNERSHIP</Type>
            <Key>+5561988887777</Key>
            <KeyType>PHONE</KeyType>
            <ClaimerAccount>
                <Participant>12345678</Participant>
                <Branch>0001</Branch>
                <AccountNumber>0007654321</AccountNumber>
                <AccountType>CACC</AccountType>
                <OpeningDate>2010-01-10T03:00:00.000Z</OpeningDate>
            </ClaimerAccount>
            <Claimer>
                <Type>NATURAL_PERSON</Type>
                <TaxIdNumber>11122233300</TaxIdNumber>
                <Name>João Silva</Name>
            </Claimer>
            <DonorParticipant>87654321</DonorParticipant>
            <Id>123e4567-e89b-12d3-a456-426655440000</Id>
            <Status>CANCELLED</Status>
            <ResolutionPeriodEnd>2020-01-17T10:00:00.000Z</ResolutionPeriodEnd>
            <CompletionPeriodEnd>2020-01-17T10:00:00.000Z</CompletionPeriodEnd>
            <LastModified>2020-01-10T10:00:00.000Z</LastModified>
            <ConfirmReason>DEFAULT_OPERATION</ConfirmReason>
            <CancelReason>FRAUD</CancelReason>
            <CancelledBy>DONOR</CancelledBy>
        </Claim>
    </Claims>
</ListClaimsResponse>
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
