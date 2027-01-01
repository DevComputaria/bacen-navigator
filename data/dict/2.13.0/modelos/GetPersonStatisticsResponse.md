# GetPersonStatisticsResponse



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ResponseTime | Sim |  | {"type": "string", "format": "date-time"} |  |
| /CorrelationId | Sim |  | {"type": "string", "pattern": "^[0-9a-fA-F]{32}$"} | Identificador de correlação para suporte operacional |
| /TaxIdNumber | Não |  | {} |  |
| /PersonStatistics | Sim |  | {"type": "object"} | Estatísticas associadas a pessoa física ou pessoa jurídica |
| /PersonStatistics/Spi | Não |  | {"type": "object"} |  |
| /PersonStatistics/Spi/Watermark | Não |  | {"type": "string", "format": "date-time"} | data-hora do último evento considerado |
| /PersonStatistics/Spi/Settlements | Não |  | {} |  |
| /PersonStatistics/Spi/Settlements/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /PersonStatistics/Spi/Settlements/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /PersonStatistics/Spi/Settlements/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /PersonStatistics/FraudMarkers | Sim |  | {"type": "object"} |  |
| /PersonStatistics/FraudMarkers/Watermark | Não |  | {"type": "string", "format": "date-time"} | data-hora do último evento considerado |
| /PersonStatistics/FraudMarkers/ApplicationFrauds | Não |  | {} |  |
| /PersonStatistics/FraudMarkers/ApplicationFrauds/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /PersonStatistics/FraudMarkers/ApplicationFrauds/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /PersonStatistics/FraudMarkers/ApplicationFrauds/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /PersonStatistics/FraudMarkers/MuleAccounts | Não |  | {} |  |
| /PersonStatistics/FraudMarkers/MuleAccounts/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /PersonStatistics/FraudMarkers/MuleAccounts/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /PersonStatistics/FraudMarkers/MuleAccounts/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /PersonStatistics/FraudMarkers/ScammerAccounts | Não |  | {} |  |
| /PersonStatistics/FraudMarkers/ScammerAccounts/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /PersonStatistics/FraudMarkers/ScammerAccounts/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /PersonStatistics/FraudMarkers/ScammerAccounts/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /PersonStatistics/FraudMarkers/OtherFrauds | Não |  | {} |  |
| /PersonStatistics/FraudMarkers/OtherFrauds/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /PersonStatistics/FraudMarkers/OtherFrauds/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /PersonStatistics/FraudMarkers/OtherFrauds/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /PersonStatistics/FraudMarkers/UnknownFrauds | Não |  | {} |  |
| /PersonStatistics/FraudMarkers/UnknownFrauds/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /PersonStatistics/FraudMarkers/UnknownFrauds/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /PersonStatistics/FraudMarkers/UnknownFrauds/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /PersonStatistics/FraudMarkers/TotalFraudTransactionAmount | Não |  | {} |  |
| /PersonStatistics/FraudMarkers/TotalFraudTransactionAmount/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /PersonStatistics/FraudMarkers/TotalFraudTransactionAmount/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /PersonStatistics/FraudMarkers/TotalFraudTransactionAmount/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /PersonStatistics/FraudMarkers/DistinctFraudReporters | Não |  | {} |  |
| /PersonStatistics/FraudMarkers/DistinctFraudReporters/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /PersonStatistics/FraudMarkers/DistinctFraudReporters/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /PersonStatistics/FraudMarkers/DistinctFraudReporters/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /PersonStatistics/InfractionReports | Sim |  | {"type": "object"} |  |
| /PersonStatistics/InfractionReports/Watermark | Não |  | {"type": "string", "format": "date-time"} | data-hora do último evento considerado |
| /PersonStatistics/InfractionReports/OpenReports | Não |  | {"type": "integer"} | Número de notificações de infração ainda não concluídas nem canceladas |
| /PersonStatistics/InfractionReports/OpenReportsDistinctReporters | Não |  | {"type": "integer"} | Número de participantes distintos criadores de notificações de infração ainda não concluídas nem canceladas |
| /PersonStatistics/InfractionReports/RejectedReports | Não |  | {} |  |
| /PersonStatistics/InfractionReports/RejectedReports/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /PersonStatistics/InfractionReports/RejectedReports/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /PersonStatistics/InfractionReports/RejectedReports/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /PersonStatistics/Entries | Sim |  | {"type": "object"} |  |
| /PersonStatistics/Entries/Watermark | Não |  | {"type": "string", "format": "date-time"} | data-hora do último evento considerado |
| /PersonStatistics/Entries/RegisteredAccounts | Não |  | {"type": "integer"} | Número de contas da pessoa associadas a chaves atualmente registradas |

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
    "TaxIdNumber": {
      "allOf": [
        {
          "$ref": "#/components/schemas/TaxIdNumber"
        },
        {
          "description": "CPF ou CNPJ do usuário final"
        }
      ]
    },
    "PersonStatistics": {
      "$ref": "#/components/schemas/PersonStatistics"
    }
  },
  "required": [
    "ResponseTime",
    "CorrelationId",
    "PersonStatistics"
  ]
}
```
