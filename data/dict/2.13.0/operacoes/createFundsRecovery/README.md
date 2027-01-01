# Criar Recuperação de Valores

`POST /funds-recoveries` · [BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html#operation/createFundsRecovery) · [Contrato](contrato.json)



Cria uma recuperação de valores.

Participante pagador da transação reportada como fraude é quem cria a recuperação de valores.

### Erros
- `FundsRecoveryInvalid`
- `FundsRecoveryForTransactionAlreadyExists` - Caso já tenha sido criada uma recuperação de valores sobre
  a transação, não será possível criar outra, ainda que a anterior tenha sido cancelada.
- `FundsRecoveryTransactionNotEligible`
- `FundsRecoveryTrackingGraphParameterInvalid` - Existem campos inválidos nos parâmetros de geração do grafo de rastreamento.
   Nesse cenário, **deve ser feita uma nova tentativa**, ajustando os parâmetros para valores dentro do intervalo permitido
   ou omitindo-os para que sejam usados os valores padrão.
- `FundsRecoveryTransactionNotIndexed` - A transação raiz da recuperação de valores não existe, ainda não foi indexada caso seja um booktransfer, ou não atende aos parâmetros do grafo de rastreio informados.
- `FundsRecoveryTrackingTimeout` - Há possibilidade de ocorrência de
  _timeout_ no rastreamento. Nesse cenário, **deve ser feita nova tentativa**, ajustando os parâmetros
  de geração do grafo de rastreamento com valores mais conservadores.

## Servidores

- Homologação · `https://dict-h.pi.rsfn.net.br:16522/api/v2`
- Produção · `https://dict.pi.rsfn.net.br:16422/api/v2`

## Políticas

Sem associação literal na tabela oficial. Consultar o backlog.

[Regras e limites](../../politicas.md)

## Parâmetros

Sem parâmetros declarados.

## Requisição



`application/xml` · [Estrutura de CreateFundsRecoveryRequest](../../modelos/CreateFundsRecoveryRequest.md)

[Exemplo example](request-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<CreateFundsRecoveryRequest>
    <Signature></Signature>
    <Participant>99999010</Participant>
    <FundsRecovery>
        <RootTransactionId>E9999901012341234123412345678900</RootTransactionId>
        <SituationType>SCAM</SituationType>
        <ReportDetails>Transação feita através de QR Code falso em boleto</ReportDetails>
        <ContactInformation>
            <Email>abc@pix.br</Email>
            <Phone>+5561988887777</Phone>
        </ContactInformation>
    </FundsRecovery>
    <TrackingGraphParameters>
        <MinTransactionAmount>200.00</MinTransactionAmount>
        <MaxTransactions>500</MaxTransactions>
        <HopWindow>PT24H</HopWindow>
        <MaxHops>5</MaxHops>
    </TrackingGraphParameters>
</CreateFundsRecoveryRequest>
```

## Resposta HTTP 201

Created

`application/xml` · [Estrutura de CreateFundsRecoveryResponse](../../modelos/CreateFundsRecoveryResponse.md)

[Exemplo example](201-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<CreateFundsRecoveryResponse>
    <Signature></Signature>
    <ResponseTime>2020-01-10T10:00:00.000Z</ResponseTime>
    <CorrelationId>a9f13566e19f5ca51329479a5bae60c5</CorrelationId>
    <FundsRecovery>
        <RootTransactionId>E9999901012341234123412345678900</RootTransactionId>
        <SituationType>SCAM</SituationType>
        <Id>ca1b9c01-ff9e-4a58-90ab-d31512e15ce0</Id>
        <Status>CREATED</Status>
        <ReporterParticipant>99999010</ReporterParticipant>
        <CreationTime>2020-01-17T10:00:00.000Z</CreationTime>
        <LastModified>2020-01-17T10:00:00.000Z</LastModified>
    </FundsRecovery>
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
</CreateFundsRecoveryResponse>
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
