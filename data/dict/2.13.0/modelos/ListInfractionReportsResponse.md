# ListInfractionReportsResponse



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ResponseTime | Sim |  | {"type": "string", "format": "date-time"} |  |
| /CorrelationId | Sim |  | {"type": "string", "pattern": "^[0-9a-fA-F]{32}$"} | Identificador de correlação para suporte operacional |
| /HasMoreElements | Sim |  | {"type": "boolean"} | Existem mais elementos para iterar |
| /InfractionReports | Não |  | {"type": "array"} |  |
| /InfractionReports[]/TransactionId | Sim |  | {"type": "string", "pattern": "\\w{8,32}"} | Identificador da transação liquidada no SPI. |
| /InfractionReports[]/Reason | Sim |  | {"type": "string", "enum": ["REFUND_REQUEST", "REFUND_CANCELLED"]} | Motivo da notificação de infração |
| /InfractionReports[]/SituationType | Sim |  | {} |  |
| /InfractionReports[]/ReportDetails | Não |  | {"maxLength": 2000} | Detalhes que possam ajudar o PSP contraparte na análise. Obrigatório caso SituationType=OTHER |
| /InfractionReports[]/ContactInformation | Não |  | {"title": "ContactInformation"} | Vide contatos informados na Recuperação de Valores |
| /InfractionReports[]/ContactInformation/Email | Sim |  | {} |  |
| /InfractionReports[]/ContactInformation/Phone | Sim |  | {} |  |
| /InfractionReports[]/Id | Sim |  | {"type": "string", "format": "uuid"} |  |
| /InfractionReports[]/FundsRecoveryId | Não |  | {"type": "string", "format": "uuid"} | Identificador da recuperação de valores. Presente caso a notificação de infração tenha sido gerada em uma recuperação de valores. |
| /InfractionReports[]/TransactionDepth | Não |  | {"type": "integer"} | Profundidade da transação no grafo de rastreamento. A transação raiz, por definição, tem profundidade 1. |
| /InfractionReports[]/Status | Sim |  | {"type": "string", "enum": ["OPEN", "ACKNOWLEDGED", "CLOSED", "CANCELLED"]} |  |
| /InfractionReports[]/ReporterParticipant | Sim |  | {} |  |
| /InfractionReports[]/CounterpartyParticipant | Sim |  | {} |  |
| /InfractionReports[]/FraudMarkerId | Não |  | {"type": "string", "format": "uuid"} | Id da marcação de fraude. Presente após fechamento com AnalysisResult=AGREED. |
| /InfractionReports[]/AnalysisResult | Não |  | {"type": "string", "enum": ["AGREED", "DISAGREED"]} | Resultado da análise da infração. |
| /InfractionReports[]/AnalysisDetails | Não |  | {"maxLength": 2000} | Detalhes da análise da notificação de infração. Obrigatório caso FraudType=OTHER |
| /InfractionReports[]/CreationTime | Sim |  | {"type": "string", "format": "date-time"} | Data-hora da criação da notificação de infração. |
| /InfractionReports[]/LastModified | Sim |  | {"type": "string", "format": "date-time"} | Data-hora da última atualização de status. |
| /InfractionReports[]/InfractionAmount | Não |  | {"type": "number", "format": "currency"} | Valor a ser bloqueado na conta, sempre menor ou igual à soma dos valores das transações de entrada no período. |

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
    "HasMoreElements": {
      "type": "boolean",
      "description": "Existem mais elementos para iterar"
    },
    "InfractionReports": {
      "type": "array",
      "items": {
        "$ref": "#/components/schemas/ExtendedInfractionReport"
      }
    }
  },
  "required": [
    "ResponseTime",
    "CorrelationId",
    "HasMoreElements"
  ]
}
```
