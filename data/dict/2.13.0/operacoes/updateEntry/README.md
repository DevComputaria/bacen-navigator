# Atualizar Vínculo

`PUT /entries/{Key}` · [BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html#operation/updateEntry) · [Contrato](contrato.json)



Atualiza um vínculo.

A ser utilizado no cenário de atualização da informação da conta, nome e nome fantasia de um cliente, permanecendo este no mesmo PSP.
Somente podem ser atualizadas as informações de conta do vínculo, nome e nome fantasia do cliente. Outras atualizações do vínculo
devem ser feitas por exclusão/inclusão do vínculo, portabilidade ou reivindicação de posse, a depender da situação.

### Restrições
As seguintes restrições devem ser obedecidas na atualização de vínculo, de acordo com o tipo de chave:
  - Chaves `EVP` (aleatórias) - É permitida a alteração  com os motivos: `BRANCH_TRANSFER`, `RECONCILIATION` e `RFB_VALIDATION`.
  - Demais chaves - É permitida a alteração com os motivos: `USER_REQUESTED`, `BRANCH_TRANSFER`, `RECONCILIATION`, `RFB_VALIDATION`.

## Servidores

- Homologação · `https://dict-h.pi.rsfn.net.br:16522/api/v2`
- Produção · `https://dict.pi.rsfn.net.br:16422/api/v2`

## Políticas

ENTRIES_UPDATE

[Regras e limites](../../politicas.md)

## Parâmetros

- `path` · `Key` · obrigatório ·  `{"$ref": "#/components/schemas/Key"}`

## Requisição



`application/xml` · [Estrutura de UpdateEntryRequest](../../modelos/UpdateEntryRequest.md)

[Exemplo example](request-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<UpdateEntryRequest>
    <Signature></Signature>
    <Key>+5561988887777</Key>
    <Account>
        <Participant>12345678</Participant>
        <Branch>0001</Branch>
        <AccountNumber>0007654321</AccountNumber>
        <AccountType>CACC</AccountType>
        <OpeningDate>2010-01-10T03:00:00Z</OpeningDate>
    </Account>
    <Owner>
        <Type>NATURAL_PERSON</Type>
        <TaxIdNumber>11122233300</TaxIdNumber>
        <Name>João Silva</Name>
    </Owner>
    <Reason>USER_REQUESTED</Reason>
</UpdateEntryRequest>
```

## Resposta HTTP 200

OK

`application/xml` · [Estrutura de UpdateEntryResponse](../../modelos/UpdateEntryResponse.md)

[Exemplo example](200-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<UpdateEntryResponse>
    <Signature></Signature>
    <ResponseTime>2020-01-10T10:00:00.000Z</ResponseTime>
    <CorrelationId>a9f13566e19f5ca51329479a5bae60c5</CorrelationId>
    <Entry>
        <Key>11122233300</Key>
        <KeyType>CPF</KeyType>
        <Account>
            <Participant>12345678</Participant>
            <Branch>0001</Branch>
            <AccountNumber>0007654321</AccountNumber>
            <AccountType>CACC</AccountType>
            <OpeningDate>2010-01-10T03:00:00.000Z</OpeningDate>
        </Account>
        <Owner>
            <Type>NATURAL_PERSON</Type>
            <TaxIdNumber>11122233300</TaxIdNumber>
            <Name>João Silva</Name>
        </Owner>
        <CreationDate>2019-11-18T03:00:00.000Z</CreationDate>
        <KeyOwnershipDate>2019-11-18T03:00:00.000Z</KeyOwnershipDate>
    </Entry>
</UpdateEntryResponse>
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
