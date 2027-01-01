# Consultar Solicitação de Devolução

`GET /refunds/{RefundId}` · [BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html#operation/getRefund) · [Contrato](contrato.json)



Obtém detalhes de uma solicitação de devolução.

## Servidores

- Homologação · `https://dict-h.pi.rsfn.net.br:16522/api/v2`
- Produção · `https://dict.pi.rsfn.net.br:16422/api/v2`

## Políticas

REFUNDS_READ

[Regras e limites](../../politicas.md)

## Parâmetros

- `path` · `RefundId` · obrigatório ·  `{"type": "string", "format": "uuid"}`

- `header` · `PI-RequestingParticipant` · obrigatório · Identificador SPB do participante (direto ou indireto) que faz a requisição. `{"type": "string", "pattern": "^[A-Z0-9]{8}$", "example": "12345678"}`

## Requisição



Sem corpo documentado.

## Resposta HTTP 200

OK

`application/xml` · [Estrutura de GetRefundResponse](../../modelos/GetRefundResponse.md)

[Exemplo example](200-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<GetRefundResponse>
    <Signature></Signature>
    <ResponseTime>2020-01-10T10:00:00.000Z</ResponseTime>
    <CorrelationId>a9f13566e19f5ca51329479a5bae60c5</CorrelationId>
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
</GetRefundResponse>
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
