# GetEntryResponse



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ResponseTime | Sim |  | {"type": "string", "format": "date-time"} |  |
| /CorrelationId | Sim |  | {"type": "string", "pattern": "^[0-9a-fA-F]{32}$"} | Identificador de correlação para suporte operacional |
| /Entry | Sim |  | {} |  |
| /Entry/Key | Não |  | {"type": "string", "maxLength": 77} |  |
| /Entry/KeyType | Sim |  | {"type": "string", "enum": ["CPF", "CNPJ", "PHONE", "EMAIL", "EVP"]} | Tipo de chave. _Novos tipos podem surgir_. |
| /Entry/Account | Sim |  | {"type": "object"} | Dados de conta transacional no Brasil. |
| /Entry/Account/Participant | Sim |  | {} |  |
| /Entry/Account/Branch | Não |  | {"type": "string", "pattern": "^[0-9]{1,4}$"} | Agência, sem dígito verificador. |
| /Entry/Account/AccountNumber | Sim |  | {"type": "string", "pattern": "^[A-Z0-9]{1,20}$"} | Número de conta, incluindo verificador. Se verificador for letra, substituir por 0. |
| /Entry/Account/AccountType | Sim |  | {"enum": ["CACC", "TRAN", "SLRY", "SVGS", "OTHR"], "type": "string", "pattern": "^[A-Z]{4}$"} | Tipo de conta, conforme dicionário de domínio para a mensagem pacs.008 do SPI. |
| /Entry/Account/OpeningDate | Sim |  | {"type": "string", "format": "date-time"} | Data de abertura da conta. Para o horário, caso não seja conhecido, convenciona-se o início do dia em BRT |
| /Entry/Owner | Sim |  | {"type": "object"} | Dados de pessoa física ou jurídica |
| /Entry/Owner/Type | Sim | oneOf NATURAL_PERSON | {"type": "string"} | Tipo de pessoa |
| /Entry/Owner/TaxIdNumber | Sim | oneOf NATURAL_PERSON | {"type": "string", "pattern": "^[0-9]{11}$"} | CPF - Cadastro de Pessoa Física |
| /Entry/Owner/Name | Sim | oneOf NATURAL_PERSON | {"type": "string", "maxLength": 150, "pattern": "^([A-Za-zÀ-ÖØ-öø-ÿ' -]+)$"} | Nome completo |
| /Entry/Owner/Type | Sim | oneOf LEGAL_PERSON | {"type": "string"} | Tipo de pessoa |
| /Entry/Owner/TaxIdNumber | Sim | oneOf LEGAL_PERSON | {"type": "string", "pattern": "^[A-Z0-9]{12}[0-9]{2}$"} | CNPJ - Cadastro Nacional de Pessoa Jurídica |
| /Entry/Owner/Name | Sim | oneOf LEGAL_PERSON | {"type": "string", "maxLength": 150, "pattern": "^[\\u0020-\\u007E\\u00A1-\\u00FF]+$"} | Razão social. |
| /Entry/Owner/TradeName | Não | oneOf LEGAL_PERSON | {"type": "string", "maxLength": 100, "pattern": "^(?!\\*+$)[\\u0020-\\u007E\\u00A1-\\u00FF]+$"} | Nome fantasia. |
| /Entry/CreationDate | Sim |  | {"type": "string", "format": "date-time"} | Data de criação do vínculo. |
| /Entry/KeyOwnershipDate | Sim |  | {"type": "string", "format": "date-time"} | Data a partir da qual o dono tem posse ininterrupta da chave de endereçamento.<br>Posse da chave aqui é definida pela existência de um vínculo associando a chave ao dono,<br>possivelmente com contas distintas. |
| /Entry/OpenClaimCreationDate | Não |  | {"type": "string", "format": "date-time"} | Caso a chave esteja, no momento, em processo de reivindicação de posse ou portabilidade,<br>este campo informa quando o processo começou. |
| /OwnerStatistics | Não |  | {"type": "object"} | Estatísticas associadas a pessoa física ou pessoa jurídica |
| /OwnerStatistics/Spi | Não |  | {"type": "object"} |  |
| /OwnerStatistics/Spi/Watermark | Não |  | {"type": "string", "format": "date-time"} | data-hora do último evento considerado |
| /OwnerStatistics/Spi/Settlements | Não |  | {} |  |
| /OwnerStatistics/Spi/Settlements/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /OwnerStatistics/Spi/Settlements/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /OwnerStatistics/Spi/Settlements/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /OwnerStatistics/FraudMarkers | Sim |  | {"type": "object"} |  |
| /OwnerStatistics/FraudMarkers/Watermark | Não |  | {"type": "string", "format": "date-time"} | data-hora do último evento considerado |
| /OwnerStatistics/FraudMarkers/ApplicationFrauds | Não |  | {} |  |
| /OwnerStatistics/FraudMarkers/ApplicationFrauds/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /OwnerStatistics/FraudMarkers/ApplicationFrauds/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /OwnerStatistics/FraudMarkers/ApplicationFrauds/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /OwnerStatistics/FraudMarkers/MuleAccounts | Não |  | {} |  |
| /OwnerStatistics/FraudMarkers/MuleAccounts/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /OwnerStatistics/FraudMarkers/MuleAccounts/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /OwnerStatistics/FraudMarkers/MuleAccounts/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /OwnerStatistics/FraudMarkers/ScammerAccounts | Não |  | {} |  |
| /OwnerStatistics/FraudMarkers/ScammerAccounts/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /OwnerStatistics/FraudMarkers/ScammerAccounts/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /OwnerStatistics/FraudMarkers/ScammerAccounts/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /OwnerStatistics/FraudMarkers/OtherFrauds | Não |  | {} |  |
| /OwnerStatistics/FraudMarkers/OtherFrauds/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /OwnerStatistics/FraudMarkers/OtherFrauds/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /OwnerStatistics/FraudMarkers/OtherFrauds/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /OwnerStatistics/FraudMarkers/UnknownFrauds | Não |  | {} |  |
| /OwnerStatistics/FraudMarkers/UnknownFrauds/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /OwnerStatistics/FraudMarkers/UnknownFrauds/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /OwnerStatistics/FraudMarkers/UnknownFrauds/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /OwnerStatistics/FraudMarkers/TotalFraudTransactionAmount | Não |  | {} |  |
| /OwnerStatistics/FraudMarkers/TotalFraudTransactionAmount/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /OwnerStatistics/FraudMarkers/TotalFraudTransactionAmount/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /OwnerStatistics/FraudMarkers/TotalFraudTransactionAmount/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /OwnerStatistics/FraudMarkers/DistinctFraudReporters | Não |  | {} |  |
| /OwnerStatistics/FraudMarkers/DistinctFraudReporters/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /OwnerStatistics/FraudMarkers/DistinctFraudReporters/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /OwnerStatistics/FraudMarkers/DistinctFraudReporters/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /OwnerStatistics/InfractionReports | Sim |  | {"type": "object"} |  |
| /OwnerStatistics/InfractionReports/Watermark | Não |  | {"type": "string", "format": "date-time"} | data-hora do último evento considerado |
| /OwnerStatistics/InfractionReports/OpenReports | Não |  | {"type": "integer"} | Número de notificações de infração ainda não concluídas nem canceladas |
| /OwnerStatistics/InfractionReports/OpenReportsDistinctReporters | Não |  | {"type": "integer"} | Número de participantes distintos criadores de notificações de infração ainda não concluídas nem canceladas |
| /OwnerStatistics/InfractionReports/RejectedReports | Não |  | {} |  |
| /OwnerStatistics/InfractionReports/RejectedReports/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /OwnerStatistics/InfractionReports/RejectedReports/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /OwnerStatistics/InfractionReports/RejectedReports/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /OwnerStatistics/Entries | Sim |  | {"type": "object"} |  |
| /OwnerStatistics/Entries/Watermark | Não |  | {"type": "string", "format": "date-time"} | data-hora do último evento considerado |
| /OwnerStatistics/Entries/RegisteredAccounts | Não |  | {"type": "integer"} | Número de contas da pessoa associadas a chaves atualmente registradas |
| /KeyStatistics | Não |  | {"type": "object"} | Estatísticas associadas à chave. |
| /KeyStatistics/Spi | Não |  | {"type": "object"} |  |
| /KeyStatistics/Spi/Watermark | Não |  | {"type": "string", "format": "date-time"} | data-hora do último evento considerado |
| /KeyStatistics/Spi/Settlements | Não |  | {} |  |
| /KeyStatistics/Spi/Settlements/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /KeyStatistics/Spi/Settlements/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /KeyStatistics/Spi/Settlements/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /KeyStatistics/FraudMarkers | Não |  | {"type": "object"} |  |
| /KeyStatistics/FraudMarkers/Watermark | Não |  | {"type": "string", "format": "date-time"} | data-hora do último evento considerado |
| /KeyStatistics/FraudMarkers/ApplicationFrauds | Não |  | {} |  |
| /KeyStatistics/FraudMarkers/ApplicationFrauds/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /KeyStatistics/FraudMarkers/ApplicationFrauds/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /KeyStatistics/FraudMarkers/ApplicationFrauds/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /KeyStatistics/FraudMarkers/MuleAccounts | Não |  | {} |  |
| /KeyStatistics/FraudMarkers/MuleAccounts/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /KeyStatistics/FraudMarkers/MuleAccounts/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /KeyStatistics/FraudMarkers/MuleAccounts/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /KeyStatistics/FraudMarkers/ScammerAccounts | Não |  | {} |  |
| /KeyStatistics/FraudMarkers/ScammerAccounts/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /KeyStatistics/FraudMarkers/ScammerAccounts/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /KeyStatistics/FraudMarkers/ScammerAccounts/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /KeyStatistics/FraudMarkers/OtherFrauds | Não |  | {} |  |
| /KeyStatistics/FraudMarkers/OtherFrauds/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /KeyStatistics/FraudMarkers/OtherFrauds/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /KeyStatistics/FraudMarkers/OtherFrauds/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /KeyStatistics/FraudMarkers/UnknownFrauds | Não |  | {} |  |
| /KeyStatistics/FraudMarkers/UnknownFrauds/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /KeyStatistics/FraudMarkers/UnknownFrauds/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /KeyStatistics/FraudMarkers/UnknownFrauds/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /KeyStatistics/FraudMarkers/TotalFraudTransactionAmount | Não |  | {} |  |
| /KeyStatistics/FraudMarkers/TotalFraudTransactionAmount/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /KeyStatistics/FraudMarkers/TotalFraudTransactionAmount/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /KeyStatistics/FraudMarkers/TotalFraudTransactionAmount/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /KeyStatistics/FraudMarkers/DistinctFraudReporters | Não |  | {} |  |
| /KeyStatistics/FraudMarkers/DistinctFraudReporters/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /KeyStatistics/FraudMarkers/DistinctFraudReporters/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /KeyStatistics/FraudMarkers/DistinctFraudReporters/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /KeyStatistics/InfractionReports | Sim |  | {"type": "object"} |  |
| /KeyStatistics/InfractionReports/Watermark | Não |  | {"type": "string", "format": "date-time"} | data-hora do último evento considerado |
| /KeyStatistics/InfractionReports/OpenReports | Não |  | {"type": "integer"} | Número de notificações de infração ainda não concluídas nem canceladas |
| /KeyStatistics/InfractionReports/OpenReportsDistinctReporters | Não |  | {"type": "integer"} | Número de participantes distintos criadores de notificações de infração ainda não concluídas nem canceladas |
| /KeyStatistics/InfractionReports/RejectedReports | Não |  | {} |  |
| /KeyStatistics/InfractionReports/RejectedReports/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /KeyStatistics/InfractionReports/RejectedReports/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /KeyStatistics/InfractionReports/RejectedReports/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /KeyStatistics/Entries | Sim |  | {"type": "object"} |  |
| /KeyStatistics/Entries/Watermark | Não |  | {"type": "string", "format": "date-time"} | data-hora do último evento considerado |
| /KeyStatistics/Entries/DistinctAccounts | Não |  | {} |  |
| /KeyStatistics/Entries/DistinctAccounts/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /KeyStatistics/Entries/DistinctAccounts/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /KeyStatistics/Entries/DistinctAccounts/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |

## Esquema original

```json
{
  "type": "object",
  "properties": {
    "Signature": {
      "type": "object",
      "xml": {
        "prefix": "ds",
        "namespace": "http://www.w3.org/2000/09/xmldsig#"
      }
    },
    "ResponseTime": {
      "type": "string",
      "format": "date-time"
    },
    "CorrelationId": {
      "$ref": "#/components/schemas/CorrelationId"
    },
    "Entry": {
      "$ref": "#/components/schemas/ExtendedEntry"
    },
    "OwnerStatistics": {
      "$ref": "#/components/schemas/PersonStatistics"
    },
    "KeyStatistics": {
      "$ref": "#/components/schemas/KeyStatistics"
    }
  },
  "required": [
    "ResponseTime",
    "CorrelationId",
    "Entry"
  ]
}
```
