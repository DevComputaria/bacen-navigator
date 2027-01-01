# Listar Solicitações de Devolução

`GET /refunds` · [BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html#operation/listRefund) · [Contrato](contrato.json)



Obtém lista de solicitações de devolução em que o participante é parte.

Lista é ordenada de forma crescente pelo campo `LastModified`.

Opera com mecanismo de paginação, onde o parâmetro Cursor é utilizado para navegar entre as páginas.

Cada página contém até 200  solicitações de devolução e o cursor é retornado na resposta para a próxima página, quando houver.

## Servidores

- Homologação · `https://dict-h.pi.rsfn.net.br:16522/api/v2`
- Produção · `https://dict.pi.rsfn.net.br:16422/api/v2`

## Políticas

Sem associação literal na tabela oficial. Consultar o backlog.

[Regras e limites](../../politicas.md)

## Parâmetros

- `query` · `Participant` · obrigatório · ISPB do partipante direto ou indireto responsável `{"type": "string", "pattern": "^[A-Z0-9]{8}$"}`

- `query` · `IncludeIndirectParticipants` · opcional · Inclui adicionalmente as devoluções de participantes indiretos `{"type": "boolean", "default": false}`

- `query` · `ParticipantRole` · obrigatório · Papel do participante na devolução `{"$ref": "#/components/schemas/RefundRequestRole"}`

- `query` · `Status` · opcional · Lista de Status a serem pesquisados `{"type": "array", "items": {"$ref": "#/components/schemas/RefundStatus"}}`

- `query` · `IncludeDetails` · opcional · Inclui os detalhes da devolução (campos Details) `{"type": "boolean", "default": false}`

- `query` · `ModifiedAfter` · opcional · Filtra devoluções com data-hora de modificação maior ou igual a `modifiedAfter` `{"type": "string", "format": "date-time"}`

- `query` · `ModifiedBefore` · opcional · Filtra devoluções com data-hora de modificação menor ou igual a `modifiedBefore` `{"type": "string", "format": "date-time"}`

- `query` · `Limit` · opcional · Número limite de devoluções a retornar `{"type": "integer", "default": 20, "maximum": 200}`

- `query` · `Cursor` · opcional · Cursor `{"type": "string"}`

## Requisição



Sem corpo documentado.

## Resposta HTTP 200

OK

`application/xml` · [Estrutura de ListRefundsResponse](../../modelos/ListRefundsResponse.md)

[Exemplo example](200-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<ListRefundsResponse>
    <Signature></Signature>
    <ResponseTime>2020-01-10T10:00:00.000Z</ResponseTime>
    <CorrelationId>a9f13566e19f5ca51329479a5bae60c5</CorrelationId>
    <HasMoreElements>true</HasMoreElements>
    <NextCursor>ZjlkZDgzNGYtN2E1MC00MWU0LTk1YmQtYTQyNDAzZDAwMmE5eDE3NzgyNDQ4MDI2OTI</NextCursor>
    <Refunds>
        <Refund>
            <TransactionId>E9999901012341234123412345678900</TransactionId>
            <RefundReason>FRAUD</RefundReason>
            <RefundAmount>200.00</RefundAmount>
            <RefundDetails>Transação feita através de QR Code falso em boleto</RefundDetails>
            <Id>91d65e98-97c0-4b0f-b577-73625da1f9fc</Id>
            <FundsRecoveryId>ca1b9c01-ff9e-4a58-90ab-d31512e15ce0</FundsRecoveryId>
            <Status>CLOSED</Status>
            <ContestedParticipant>99999010</ContestedParticipant>
            <RequestingParticipant>99999011</RequestingParticipant>
            <AnalysisResult>TOTALLY_ACCEPTED</AnalysisResult>
            <AnalysisDetails>
                Valor totalmente extornado.
            </AnalysisDetails>
            <RefundTransactionId>D9999901012341234123412345678900</RefundTransactionId>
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
    </Refunds>
</ListRefundsResponse>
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
