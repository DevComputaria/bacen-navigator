# Solicitar Bloqueio em Recuperação de Valores

`POST /funds-recoveries/{FundsRecoveryId}/block` · [BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html#operation/blockFundsRecovery) · [Contrato](contrato.json)

**Operação obsoleta segundo o BCB.**

Solicita bloqueio em uma recuperação de valores.

Fluxo da recuperação de valores deve ser `INTERACTIVE` e status deve estar
em `TRACKED`. Participante criador da recuperação é quem pode solicitar o bloqueio.

Caso seja escolhida a estratégia de priorização `TRANSACTION_LIST`, deverá ser passada
uma lista de transações (um subgrafo do grafo de rastreamento) que atenda aos seguinte critérios:

- A transação raiz está presente.
- As transações são um subconjunto das transações do grafo de rastreamento.
- Não existem ciclos envolvendo as transações.
- Partindo da transação raiz, todas as transações são alcançáveis por algum caminho.
- A ordenação das transações obedece a uma exploração em largura (_Breadth-First Search_), começando pela transação raiz.

### Erros
- `DeprecatedResource`
- `FundsRecoveryOperationInvalid`
- `FundsRecoveryPrioritizationInvalid`

## Servidores

- Homologação · `https://dict-h.pi.rsfn.net.br:16522/api/v2`
- Produção · `https://dict.pi.rsfn.net.br:16422/api/v2`

## Políticas

Sem associação literal na tabela oficial. Consultar o backlog.

[Regras e limites](../../politicas.md)

## Parâmetros

- `path` · `FundsRecoveryId` · obrigatório ·  `{"type": "string", "format": "uuid"}`

## Requisição



`application/xml` · [Estrutura de BlockFundsRecoveryRequest](../../modelos/BlockFundsRecoveryRequest.md)

[Exemplo example](request-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<BlockFundsRecoveryRequest>
    <Signature></Signature>
    <Participant>99999010</Participant>
    <FundsRecoveryId>91d65e98-97c0-4b0f-b577-73625da1f9fc</FundsRecoveryId>
    <PrioritizationStrategy>TRANSACTION_LIST</PrioritizationStrategy>
    <Transactions>
        <TransactionId>E9999999900991234123412345543001</TransactionId>
        <TransactionId>E9999999900991234123412345543002</TransactionId>
        <TransactionId>E9999999900991234123412345543003</TransactionId>
    </Transactions>
</BlockFundsRecoveryRequest>
```

## Resposta HTTP 200

OK

`application/xml` · [Estrutura de BlockFundsRecoveryResponse](../../modelos/BlockFundsRecoveryResponse.md)

[Exemplo example](200-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<BlockFundsRecoveryResponse>
    <Signature></Signature>
    <ResponseTime>2020-01-10T10:00:00.000Z</ResponseTime>
    <CorrelationId>a9f13566e19f5ca51329479a5bae60c5</CorrelationId>
    <FundsRecovery>
        <RootTransactionId>E9999901012341234123412345678900</RootTransactionId>
        <SituationType>SCAM</SituationType>
        <Id>91d65e98-97c0-4b0f-b577-73625da1f9fc</Id>
        <Status>BLOCKING</Status>
        <ReporterParticipant>99999010</ReporterParticipant>
        <CreationTime>2020-01-17T10:00:00.000Z</CreationTime>
        <LastModified>2020-01-17T10:00:00.000Z</LastModified>
    </FundsRecovery>
</BlockFundsRecoveryResponse>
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
