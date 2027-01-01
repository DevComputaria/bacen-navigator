# Consultar Grafo de Rastreamento

`GET /funds-recoveries/{FundsRecoveryId}/tracking-graph` · [BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html#operation/getTrackingGraph) · [Contrato](contrato.json)



Obtém grafo de rastreamento da recuperação de valores.

Participante criador da recuperação de valores e contrapartes nas notificações de infração
podem acessar o grafo de rastreamento.

## Servidores

- Homologação · `https://dict-h.pi.rsfn.net.br:16522/api/v2`
- Produção · `https://dict.pi.rsfn.net.br:16422/api/v2`

## Políticas

Sem associação literal na tabela oficial. Consultar o backlog.

[Regras e limites](../../politicas.md)

## Parâmetros

- `path` · `FundsRecoveryId` · obrigatório ·  `{"type": "string", "format": "uuid"}`

- `header` · `PI-RequestingParticipant` · obrigatório · Identificador SPB do participante (direto ou indireto) que faz a requisição. `{"type": "string", "pattern": "^[A-Z0-9]{8}$", "example": "12345678"}`

## Requisição



Sem corpo documentado.

## Resposta HTTP 200

OK

`application/xml` · [Estrutura de GetTrackingGraphResponse](../../modelos/GetTrackingGraphResponse.md)

[Exemplo example](200-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<GetTrackingGraphResponse>
    <Signature></Signature>
    <ResponseTime>2020-01-10T10:00:00.000Z</ResponseTime>
    <CorrelationId>a9f13566e19f5ca51329479a5bae60c5</CorrelationId>
    <TrackingGraph>
        <FundsRecoveryId>ca1b9c01-ff9e-4a58-90ab-d31512e15ce0</FundsRecoveryId>
        <RootTransactionId>E9999901012341234123412345678900</RootTransactionId>
        <CreationTime>2020-01-17T10:00:00.000Z</CreationTime>
        <Parameters>
            <MinTransactionAmount>200.00</MinTransactionAmount>
            <MaxTransactions>500</MaxTransactions>
            <HopWindow>PT24H</HopWindow>
            <MaxHops>5</MaxHops>
        </Parameters>
        <Persons>
            <Person>
                <Id>1</Id>
                <Type>NATURAL_PERSON</Type>
            </Person>
            <Person>
                <Id>2</Id>
                <Type>LEGAL_PERSON</Type>
                <EntityCreationDate>2010-01-10T03:00:00Z</EntityCreationDate>
            </Person>
        </Persons>
        <Accounts>
            <Account>
                <Id>1</Id>
                <OwnerId>1</OwnerId>
                <Participant>99999010</Participant>
                <OpeningDate>2010-01-10T03:00:00Z</OpeningDate>
            </Account>
            <Account>
                <Id>2</Id>
                <OwnerId>2</OwnerId>
                <Participant>99999010</Participant>
                <OpeningDate>2010-01-10T03:00:00Z</OpeningDate>
            </Account>
            <Account>
                <Id>3</Id>
                <OwnerId>2</OwnerId>
                <Participant>88888888</Participant>
                <OpeningDate>2010-01-10T03:00:00Z</OpeningDate>
            </Account>
        </Accounts>
        <Transactions>
            <Transaction>
                <Id>E9999901012341234123412345678900</Id>
                <DebtorAccountId>1</DebtorAccountId>
                <CreditorAccountId>2</CreditorAccountId>
                <Amount>1000.20</Amount>
                <RefundableAmount>900.10</RefundableAmount>
                <SettlementTime>2024-10-01T10:00:00.000Z</SettlementTime>
            </Transaction>
            <Transaction>
                <Id>E9999901012341234123412345678901</Id>
                <DebtorAccountId>2</DebtorAccountId>
                <CreditorAccountId>3</CreditorAccountId>
                <Amount>2000.50</Amount>
                <RefundableAmount>2000.50</RefundableAmount>
                <SettlementTime>2024-10-01T10:00:00.000Z</SettlementTime>
            </Transaction>
            <Transaction>
                <Id>E9999901012341234123412345678902</Id>
                <DebtorAccountId>2</DebtorAccountId>
                <CreditorAccountId>3</CreditorAccountId>
                <Amount>9900.00</Amount>
                <RefundableAmount>9900.00</RefundableAmount>
                <SettlementTime>2024-10-01T10:00:00.000Z</SettlementTime>
            </Transaction>
        </Transactions>
    </TrackingGraph>
</GetTrackingGraphResponse>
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
