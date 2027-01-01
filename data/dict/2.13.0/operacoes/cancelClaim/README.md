# Cancelar Reivindicação

`POST /claims/{ClaimId}/cancel` · [BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html#operation/cancelClaim) · [Contrato](contrato.json)



Cancela uma portabilidade ou reivindicação de posse.

### Portabilidade

Status deve ser `OPEN` ou `WAITING_RESOLUTION`. <small>_Ver exceções abaixo_</small>

Se razão de cancelamento for `DEFAULT_OPERATION`, prazo definido pelo campo `ResolutionPeriodEnd` deve ter passado.

A tabela abaixo define, a depender da razão, quem pode cancelar uma portabilidade.

<table>
  <thead>
    <tr>
      <th>Razão</th>
      <th style="text-align: center">Doador</th>
      <th style="text-align: center">Reivindicador</th>
    </tr>
  </thead>
  <tbody style="text-align: center">
    <tr>
      <td style="text-align: left">USER_REQUESTED</td>
      <td>✓</td>
      <td>✓</td>
    </tr>
    <tr>
      <td style="text-align: left">ACCOUNT_CLOSURE</td>
      <td></td>
      <td>✓</td>
    </tr>
    <tr>
      <td style="text-align: left">COURT_ORDER </td>
      <td>✓</td>
      <td></td>
    </tr>
    <tr>
      <td style="text-align: left">DEFAULT_OPERATION</td>
      <td>✓</td>
      <td></td>
    </tr>
    <tr>
      <td style="text-align: left">FRAUD</td>
      <td>✓</td>
      <td>✓</td>
    </tr>
   <tr>
      <td style="text-align: left">RECONCILIATION</td>
      <td></td>
      <td>✓</td>
    </tr>
   <tr>
      <td style="text-align: left">RFB_VALIDATION</td>
      <td></td>
      <td>✓</td>
    </tr>
    <tr>
      <td style="text-align: left">PARTICIPANT_EXCLUSION*</td>
      <td></td>
      <td></td>
    </tr>
  </tbody>
</table>

_Exceções_ : <ul>
            <li>Caso razão seja: FRAUD, RECONCILIATION ou RFB_VALIDATION, reivindicador poderá adicionalmente cancelar portabilidade com status CONFIRMED.</li>
            <li>Caso o status seja `WAITING_RESOLUTION`, não é permitido cancelamento com a razão RECONCILIATION.</li>
            <li>* A razão PARTICIPANT_EXCLUSION é exclusiva de uso interno do DICT, utilizada em casos de cancelamento por inativação do participante.</li>
            </ul>
</br>

### Reivindicação de posse

Status deve ser `OPEN`, `WAITING_RESOLUTION` ou `CONFIRMED`.

Se razão de cancelamento for `DEFAULT_OPERATION`, prazo de validação de posse da chave do usuário
reivindicador deve ter passado.

Reivindicador é quem pode cancelar uma reivindicação de posse. <small>_Ver exceções abaixo_</small>

 _Exceções_ : <ul>
            <li>Caso razão seja `FRAUD`, doador poderá adicionalmente cancelar reivindicação de posse.</li>
            <li>Caso razão seja `COURT_ORDER`, o cancelamento da reivindicação de posse poderá ser realizado apenas pelo doador.</li>
            </ul>

<br/>

### Idempotência
  A operação é idempotente. Caso reivindicação já tenha sido cancelada com os mesmos parâmetros,
será retornada resposta equivalente à primeira requisição.

## Servidores

- Homologação · `https://dict-h.pi.rsfn.net.br:16522/api/v2`
- Produção · `https://dict.pi.rsfn.net.br:16422/api/v2`

## Políticas

CLAIMS_WRITE

[Regras e limites](../../politicas.md)

## Parâmetros

- `path` · `ClaimId` · obrigatório ·  `{"type": "string", "format": "uuid"}`

## Requisição



`application/xml` · [Estrutura de CancelClaimRequest](../../modelos/CancelClaimRequest.md)

[Exemplo example](request-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<CancelClaimRequest>
    <Signature></Signature>
    <ClaimId>123e4567-e89b-12d3-a456-426655440000</ClaimId>
    <Participant>12345678</Participant>
    <Reason>USER_REQUESTED</Reason>
</CancelClaimRequest>
```

## Resposta HTTP 200

OK

`application/xml` · [Estrutura de CancelClaimResponse](../../modelos/CancelClaimResponse.md)

[Exemplo example](200-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<CancelClaimResponse>
    <Signature></Signature>
    <ResponseTime>2020-01-10T10:00:00.000Z</ResponseTime>
    <CorrelationId>a9f13566e19f5ca51329479a5bae60c5</CorrelationId>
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
        <CancelReason>FRAUD</CancelReason>
        <CancelledBy>CLAIMER</CancelledBy>
    </Claim>
</CancelClaimResponse>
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
