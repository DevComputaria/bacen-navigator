# Consultar Marcação de Fraude

`GET /fraud-markers/{FraudMarkerId}` · [BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html#operation/getFraudMarker) · [Contrato](contrato.json)



Obtém detalhes de uma marcação de fraude.

## Servidores

- Homologação · `https://dict-h.pi.rsfn.net.br:16522/api/v2`
- Produção · `https://dict.pi.rsfn.net.br:16422/api/v2`

## Políticas

FRAUD_MARKERS_READ

[Regras e limites](../../politicas.md)

## Parâmetros

- `path` · `FraudMarkerId` · obrigatório ·  `{"type": "string", "format": "uuid"}`

- `header` · `PI-RequestingParticipant` · obrigatório · Identificador SPB do participante (direto ou indireto) que faz a requisição. `{"type": "string", "pattern": "^[A-Z0-9]{8}$", "example": "12345678"}`

## Requisição



Sem corpo documentado.

## Resposta HTTP 200

OK

`application/xml` · [Estrutura de GetFraudMarkerResponse](../../modelos/GetFraudMarkerResponse.md)

[Exemplo example](200-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<GetFraudMarkerResponse>
    <Signature></Signature>
    <ResponseTime>2020-01-10T10:00:00.000Z</ResponseTime>
    <CorrelationId>a9f13566e19f5ca51329479a5bae60c5</CorrelationId>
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
            <ReporterParticipant>99999010</ReporterParticipant>
        </InfractionReport>
    </FraudMarker>
</GetFraudMarkerResponse>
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
