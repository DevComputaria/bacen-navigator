# GetEntryStatisticsResponse



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ResponseTime | Sim |  | {"type": "string", "format": "date-time"} |  |
| /CorrelationId | Sim |  | {"type": "string", "pattern": "^[0-9a-fA-F]{32}$"} | Identificador de correlação para suporte operacional |
| /Key | Sim |  | {"type": "string", "maxLength": 77} |  |
| /KeyStatistics | Sim |  | {"type": "object"} | Estatísticas associadas à chave. |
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
| /OwnerStatistics | Sim |  | {"type": "object"} | Estatísticas associadas a pessoa física ou pessoa jurídica |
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
    "Key": {
      "$ref": "#/components/schemas/Key"
    },
    "KeyStatistics": {
      "$ref": "#/components/schemas/KeyStatistics"
    },
    "OwnerStatistics": {
      "$ref": "#/components/schemas/PersonStatistics"
    }
  },
  "required": [
    "ResponseTime",
    "CorrelationId",
    "Key",
    "KeyStatistics",
    "OwnerStatistics"
  ]
}
```
