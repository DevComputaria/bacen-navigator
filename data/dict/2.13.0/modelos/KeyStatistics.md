# KeyStatistics

Estatísticas associadas à chave.

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Spi | Não |  | {"type": "object"} |  |
| /Spi/Watermark | Não |  | {"type": "string", "format": "date-time"} | data-hora do último evento considerado |
| /Spi/Settlements | Não |  | {} |  |
| /Spi/Settlements/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /Spi/Settlements/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /Spi/Settlements/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /FraudMarkers | Não |  | {"type": "object"} |  |
| /FraudMarkers/Watermark | Não |  | {"type": "string", "format": "date-time"} | data-hora do último evento considerado |
| /FraudMarkers/ApplicationFrauds | Não |  | {} |  |
| /FraudMarkers/ApplicationFrauds/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /FraudMarkers/ApplicationFrauds/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /FraudMarkers/ApplicationFrauds/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /FraudMarkers/MuleAccounts | Não |  | {} |  |
| /FraudMarkers/MuleAccounts/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /FraudMarkers/MuleAccounts/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /FraudMarkers/MuleAccounts/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /FraudMarkers/ScammerAccounts | Não |  | {} |  |
| /FraudMarkers/ScammerAccounts/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /FraudMarkers/ScammerAccounts/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /FraudMarkers/ScammerAccounts/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /FraudMarkers/OtherFrauds | Não |  | {} |  |
| /FraudMarkers/OtherFrauds/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /FraudMarkers/OtherFrauds/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /FraudMarkers/OtherFrauds/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /FraudMarkers/UnknownFrauds | Não |  | {} |  |
| /FraudMarkers/UnknownFrauds/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /FraudMarkers/UnknownFrauds/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /FraudMarkers/UnknownFrauds/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /FraudMarkers/TotalFraudTransactionAmount | Não |  | {} |  |
| /FraudMarkers/TotalFraudTransactionAmount/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /FraudMarkers/TotalFraudTransactionAmount/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /FraudMarkers/TotalFraudTransactionAmount/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /FraudMarkers/DistinctFraudReporters | Não |  | {} |  |
| /FraudMarkers/DistinctFraudReporters/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /FraudMarkers/DistinctFraudReporters/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /FraudMarkers/DistinctFraudReporters/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /InfractionReports | Sim |  | {"type": "object"} |  |
| /InfractionReports/Watermark | Não |  | {"type": "string", "format": "date-time"} | data-hora do último evento considerado |
| /InfractionReports/OpenReports | Não |  | {"type": "integer"} | Número de notificações de infração ainda não concluídas nem canceladas |
| /InfractionReports/OpenReportsDistinctReporters | Não |  | {"type": "integer"} | Número de participantes distintos criadores de notificações de infração ainda não concluídas nem canceladas |
| /InfractionReports/RejectedReports | Não |  | {} |  |
| /InfractionReports/RejectedReports/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /InfractionReports/RejectedReports/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /InfractionReports/RejectedReports/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |
| /Entries | Sim |  | {"type": "object"} |  |
| /Entries/Watermark | Não |  | {"type": "string", "format": "date-time"} | data-hora do último evento considerado |
| /Entries/DistinctAccounts | Não |  | {} |  |
| /Entries/DistinctAccounts/d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /Entries/DistinctAccounts/m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /Entries/DistinctAccounts/m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |

## Esquema original

```json
{
  "type": "object",
  "description": "Estatísticas associadas à chave.",
  "properties": {
    "Spi": {
      "type": "object",
      "properties": {
        "Watermark": {
          "type": "string",
          "format": "date-time",
          "description": "data-hora do último evento considerado"
        },
        "Settlements": {
          "allOf": [
            {
              "$ref": "#/components/schemas/WindowedValue"
            },
            {
              "description": "Número de liquidações em que a chave foi usada no SPI"
            }
          ]
        }
      }
    },
    "FraudMarkers": {
      "type": "object",
      "properties": {
        "Watermark": {
          "type": "string",
          "format": "date-time",
          "description": "data-hora do último evento considerado"
        },
        "ApplicationFrauds": {
          "allOf": [
            {
              "$ref": "#/components/schemas/WindowedValue"
            },
            {
              "description": "Número de marcações de fraude com tipo APPLICATION_FRAUD"
            }
          ]
        },
        "MuleAccounts": {
          "allOf": [
            {
              "$ref": "#/components/schemas/WindowedValue"
            },
            {
              "description": "Número de marcações de fraude com tipo MULE_ACCOUNT"
            }
          ]
        },
        "ScammerAccounts": {
          "allOf": [
            {
              "$ref": "#/components/schemas/WindowedValue"
            },
            {
              "description": "Número de marcações de fraude com tipo SCAMMER_ACCOUNT"
            }
          ]
        },
        "OtherFrauds": {
          "allOf": [
            {
              "$ref": "#/components/schemas/WindowedValue"
            },
            {
              "description": "Número de marcações de fraude com tipo OTHER"
            }
          ]
        },
        "UnknownFrauds": {
          "allOf": [
            {
              "$ref": "#/components/schemas/WindowedValue"
            },
            {
              "description": "Número de marcações de fraude sem classificação de tipo, criadas na api v1"
            }
          ]
        },
        "TotalFraudTransactionAmount": {
          "allOf": [
            {
              "$ref": "#/components/schemas/WindowedValue"
            },
            {
              "description": "Valor total das transações liquidadas no SPI associadas a marcações de fraude, excluindo as de tipo UNKNOWN.\nValor é truncado na parte inteira."
            }
          ]
        },
        "DistinctFraudReporters": {
          "allOf": [
            {
              "$ref": "#/components/schemas/WindowedValue"
            },
            {
              "description": "Número de participantes distintos que geraram marcações de fraude, excluindo as de tipo UNKNOWN"
            }
          ]
        }
      }
    },
    "InfractionReports": {
      "type": "object",
      "properties": {
        "Watermark": {
          "type": "string",
          "format": "date-time",
          "description": "data-hora do último evento considerado"
        },
        "OpenReports": {
          "type": "integer",
          "description": "Número de notificações de infração ainda não concluídas nem canceladas"
        },
        "OpenReportsDistinctReporters": {
          "type": "integer",
          "description": "Número de participantes distintos criadores de notificações de infração ainda não concluídas nem canceladas"
        },
        "RejectedReports": {
          "allOf": [
            {
              "$ref": "#/components/schemas/WindowedValue"
            },
            {
              "description": "Número de notificações de infração concluídas com rejeição"
            }
          ]
        }
      }
    },
    "Entries": {
      "type": "object",
      "properties": {
        "Watermark": {
          "type": "string",
          "format": "date-time",
          "description": "data-hora do último evento considerado"
        },
        "DistinctAccounts": {
          "allOf": [
            {
              "$ref": "#/components/schemas/WindowedValue"
            },
            {
              "description": "Quantidade de contas distintas em que houve registro da chave"
            }
          ]
        }
      }
    }
  },
  "required": [
    "SPI",
    "InfractionReports",
    "Entries"
  ]
}
```
