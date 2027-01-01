# Listar Notificações de Infração

`GET /infraction-reports` · [BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html#operation/listInfractionReport) · [Contrato](contrato.json)



Obtém lista de notificações de infração em que o participante é parte.

Lista de notificações é ordenada de forma crescente pelo campo `LastModified`.

## Servidores

- Homologação · `https://dict-h.pi.rsfn.net.br:16522/api/v2`
- Produção · `https://dict.pi.rsfn.net.br:16422/api/v2`

## Políticas

Sem associação literal na tabela oficial. Consultar o backlog.

[Regras e limites](../../politicas.md)

## Parâmetros

- `query` · `Participant` · obrigatório · ISPB do partipante direto ou indireto interessado `{"type": "string", "pattern": "^[A-Z0-9]{8}$"}`

- `query` · `IncludeIndirectParticipants` · opcional · Inclui adicionalmente as notificações de infração de participantes indiretos `{"type": "boolean", "default": false}`

- `query` · `IsReporter` · opcional · Restringe a notificações em que o participante é o criador `{"type": "boolean"}`

- `query` · `IsCounterparty` · opcional · Restringe a notificações em que o participante é contraparte `{"type": "boolean"}`

- `query` · `Status` · opcional · Lista de Status a serem pesquisados `{"type": "array", "items": {"$ref": "#/components/schemas/InfractionReportStatus"}}`

- `query` · `IncludeDetails` · opcional · Inclui os detalhes da notificação (campos Details) `{"type": "boolean", "default": false}`

- `query` · `ModifiedAfter` · opcional · Filtra notificações com data-hora de modificação maior ou igual a `modifiedAfter` `{"type": "string", "format": "date-time"}`

- `query` · `ModifiedBefore` · opcional · Filtra notificações com data-hora de modificação menor ou igual a `modifiedBefore` `{"type": "string", "format": "date-time"}`

- `query` · `Limit` · opcional · Número limite de notificações a retornar `{"type": "integer", "default": 20, "maximum": 200}`

## Requisição



Sem corpo documentado.

## Resposta HTTP 200

OK

`application/xml` · [Estrutura de ListInfractionReportsResponse](../../modelos/ListInfractionReportsResponse.md)

[Exemplo example](200-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<ListInfractionReportsResponse>
    <Signature></Signature>
    <ResponseTime>2020-01-10T10:00:00.000Z</ResponseTime>
    <CorrelationId>a9f13566e19f5ca51329479a5bae60c5</CorrelationId>
    <HasMoreElements>true</HasMoreElements>
    <InfractionReports>
        <InfractionReport>
            <TransactionId>E9999901012341234123412345678900</TransactionId>
            <Reason>REFUND_REQUEST</Reason>
            <SituationType>SCAM</SituationType>
            <ReportDetails>Transação feita através de QR Code falso em boleto</ReportDetails>
            <Id>91d65e98-97c0-4b0f-b577-73625da1f9fc</Id>
            <FundsRecoveryId>ca1b9c01-ff9e-4a58-90ab-d31512e15ce0</FundsRecoveryId>
            <Status>CLOSED</Status>
            <ReporterParticipant>99999010</ReporterParticipant>
            <CounterpartyParticipant>99999011</CounterpartyParticipant>
            <FraudMarkerId>91d65e98-97c0-4b0f-b577-73625da1f9fc</FraudMarkerId>
            <AnalysisResult>AGREED</AnalysisResult>
            <AnalysisDetails>
                Valor bloqueado. Para mais informações, contactar central antifraude em
                11 3000-00000, informando ID 9999.
            </AnalysisDetails>
            <ContactInformation>
                <Email>abc@pix.br</Email>
                <Phone>+5561988887777</Phone>
            </ContactInformation>
            <InfractionAmount>200.00</InfractionAmount>
            <CreationTime>2020-01-17T10:00:00.000Z</CreationTime>
            <LastModified>2020-01-17T10:00:00.000Z</LastModified>
        </InfractionReport>
    </InfractionReports>
</ListInfractionReportsResponse>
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
