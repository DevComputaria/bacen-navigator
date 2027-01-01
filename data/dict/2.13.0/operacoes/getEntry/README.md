# Consultar Vínculo

`GET /entries/{Key}` · [BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html#operation/getEntry) · [Contrato](contrato.json)



Obtém um vínculo contendo os detalhes de conta transacional associados a uma chave de endereçamento.

### Limitação de requisições
A consulta a chaves está sujeita à política de limitação (_rate-limiting_) de requisições.
A limitação funciona com base em cabeçalhos enviados na requisição. Os cabeçalhos de requisição são obrigatórios
para todos os tipos de chaves.

O parâmetro `PI-PayerId` é o identificador do usuário final e é usado para aplicar as políticas de
limitação com escopo de usuário. Deve ser preenchido com o CPF ou CNPJ (apenas dígitos), a depender
do tipo da entidade titular da conta pagadora.

### Cache
Consultas a vínculos podem ter suas respostas _cacheadas_ no PSP, devendo seguir as
diretivas contidas no header [`Cache-Control`](https://tools.ietf.org/html/rfc7234#section-5.2).

_Importante_: Para fazer uso de cache, clientes HTTP geralmente precisam ser configurados. Não
é comum que tenham essa funcionalidade habilitada por padrão.

### Estatísticas
Através do parâmetro opcional `IncludeStatistics`, é possível indicar se as informações de contadores antifraude
devem ou não ser incluídas na resposta.

## Servidores

- Homologação · `https://dict-h.pi.rsfn.net.br:16522/api/v2`
- Produção · `https://dict.pi.rsfn.net.br:16422/api/v2`

## Políticas

ENTRIES_READ_USER_ANTISCAN, ENTRIES_READ_PARTICIPANT_ANTISCAN

[Regras e limites](../../politicas.md)

## Parâmetros

- `path` · `Key` · obrigatório ·  `{"$ref": "#/components/schemas/Key"}`

- `query` · `IncludeStatistics` · opcional · Incluir dados antifraude na resposta. `{"type": "boolean", "default": false}`

- `header` · `PI-RequestingParticipant` · obrigatório · Identificador único do requisitante, podendo ser:
  - ISPB do participante (direto ou indireto) que faz a requisição **OU**
  - 8 primeiros dígitos do CNPJ para Iniciadores de Pagamento `{"type": "string", "pattern": "^[A-Z0-9]{8}$", "example": "12345678"}`

- `header` · `PI-PayerId` · obrigatório · Identificador do pagador que originou a requisição. Usado para _rate-limiting_. `{"type": "string", "pattern": "^([0-9]{11}|[A-Z0-9]{12}[0-9]{2})$"}`

- `header` · `PI-EndToEndId` · obrigatório · Identificador fim-a-fim do pagamento associado a essa requisição. Corresponde ao campo `EndToEndId` na mensagem pacs.008. Usado para _rate-limiting_. `{"type": "string"}`

## Requisição



Sem corpo documentado.

## Resposta HTTP 200

OK

`application/xml` · [Estrutura de GetEntryResponse](../../modelos/GetEntryResponse.md)

[Exemplo entry-include-statistics](200-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<GetEntryResponse>
    <Signature></Signature>
    <ResponseTime>2020-01-10T10:00:00Z</ResponseTime>
    <CorrelationId>a9f13566e19f5ca51329479a5bae60c5</CorrelationId>
    <Entry>
        <Key>11122233300</Key>
        <KeyType>CPF</KeyType>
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
        <CreationDate>2019-11-18T03:00:00Z</CreationDate>
        <KeyOwnershipDate>2019-11-18T03:00:00Z</KeyOwnershipDate>
        <OpenClaimCreationDate>2019-11-19T03:00:00Z</OpenClaimCreationDate>
    </Entry>
    <OwnerStatistics>
        <Spi>
            <Watermark>2023-01-01T10:00:00.000Z</Watermark>
            <Settlements d90="0" m12="0" m60="0"/>
        </Spi>
        <FraudMarkers>
            <Watermark>2023-01-01T10:00:00.000Z</Watermark>
            <ApplicationFrauds d90="0" m12="0" m60="0"/>
            <MuleAccounts d90="0" m12="0" m60="0"/>
            <ScammerAccounts d90="0" m12="0" m60="0"/>
            <OtherFrauds d90="0" m12="0" m60="0"/>
            <UnknownFrauds d90="0" m12="0" m60="0"/>
            <TotalFraudTransactionAmount d90="0" m12="0" m60="0"/>
            <DistinctFraudReporters d90="0" m12="0" m60="0"/>
        </FraudMarkers>
        <InfractionReports>
            <Watermark>2023-01-01T10:00:00.000Z</Watermark>
            <OpenReports>0</OpenReports>
            <OpenReportsDistinctReporters>0</OpenReportsDistinctReporters>
            <RejectedReports d90="0" m12="0" m60="0"/>
        </InfractionReports>
        <Entries>
            <Watermark>2023-01-01T10:00:00.000Z</Watermark>
            <RegisteredAccounts>0</RegisteredAccounts>
        </Entries>
    </OwnerStatistics>
    <KeyStatistics>
        <Spi>
            <Watermark>2023-01-01T10:00:00.000Z</Watermark>
            <Settlements d90="0" m12="0" m60="0"/>
        </Spi>
        <FraudMarkers>
            <Watermark>2023-01-01T10:00:00.000Z</Watermark>
            <ApplicationFrauds d90="0" m12="0" m60="0"/>
            <MuleAccounts d90="0" m12="0" m60="0"/>
            <ScammerAccounts d90="0" m12="0" m60="0"/>
            <OtherFrauds d90="0" m12="0" m60="0"/>
            <UnknownFrauds d90="0" m12="0" m60="0"/>
            <TotalFraudTransactionAmount d90="0" m12="0" m60="0"/>
            <DistinctFraudReporters d90="0" m12="0" m60="0"/>
        </FraudMarkers>
        <InfractionReports>
            <Watermark>2023-01-01T10:00:00.000Z</Watermark>
            <OpenReports>0</OpenReports>
            <OpenReportsDistinctReporters>0</OpenReportsDistinctReporters>
            <RejectedReports d90="0" m12="0" m60="0"/>
        </InfractionReports>
        <Entries>
            <Watermark>2023-01-01T10:00:00.000Z</Watermark>
            <DistinctAccounts d90="0" m12="0" m60="0"/>
        </Entries>
    </KeyStatistics>
</GetEntryResponse>
```

[Exemplo entry](200-2.xml)

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<GetEntryResponse>
    <Signature></Signature>
    <ResponseTime>2020-01-10T10:00:00Z</ResponseTime>
    <CorrelationId>a9f13566e19f5ca51329479a5bae60c5</CorrelationId>
    <Entry>
        <Key>11122233300</Key>
        <KeyType>CPF</KeyType>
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
        <CreationDate>2019-11-18T03:00:00Z</CreationDate>
        <KeyOwnershipDate>2019-11-18T03:00:00Z</KeyOwnershipDate>
        <OpenClaimCreationDate>2019-11-19T03:00:00Z</OpenClaimCreationDate>
    </Entry>
</GetEntryResponse>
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

## Resposta HTTP 429

Rate-Limited

`application/problem+xml` · [Estrutura de Problem](../../modelos/Problem.md)

[Exemplo example](429-1.xml)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<problem xmlns="urn:ietf:rfc:7807">
  <type>https://dict.pi.rsfn.net.br/api/v2/error/RateLimited</type>
  <title>Rate limited</title>
  <status>429</status>
</problem>
```
