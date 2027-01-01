# AcknowledgeInfractionReportResponse



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ResponseTime | Sim |  | {"type": "string", "format": "date-time"} |  |
| /CorrelationId | Sim |  | {"type": "string", "pattern": "^[0-9a-fA-F]{32}$"} | Identificador de correlação para suporte operacional |
| /InfractionReport | Sim |  | {} |  |
| /InfractionReport/TransactionId | Sim |  | {"type": "string", "pattern": "\\w{8,32}"} | Identificador da transação liquidada no SPI. |
| /InfractionReport/Reason | Sim |  | {"type": "string", "enum": ["REFUND_REQUEST", "REFUND_CANCELLED"]} | Motivo da notificação de infração |
| /InfractionReport/SituationType | Sim |  | {} |  |
| /InfractionReport/ReportDetails | Não |  | {"maxLength": 2000} | Detalhes que possam ajudar o PSP contraparte na análise. Obrigatório caso SituationType=OTHER |
| /InfractionReport/ContactInformation | Não |  | {"title": "ContactInformation"} | Vide contatos informados na Recuperação de Valores |
| /InfractionReport/ContactInformation/Email | Sim |  | {} |  |
| /InfractionReport/ContactInformation/Phone | Sim |  | {} |  |
| /InfractionReport/Id | Sim |  | {"type": "string", "format": "uuid"} |  |
| /InfractionReport/FundsRecoveryId | Não |  | {"type": "string", "format": "uuid"} | Identificador da recuperação de valores. Presente caso a notificação de infração tenha sido gerada em uma recuperação de valores. |
| /InfractionReport/TransactionDepth | Não |  | {"type": "integer"} | Profundidade da transação no grafo de rastreamento. A transação raiz, por definição, tem profundidade 1. |
| /InfractionReport/Status | Sim |  | {"type": "string", "enum": ["OPEN", "ACKNOWLEDGED", "CLOSED", "CANCELLED"]} |  |
| /InfractionReport/ReporterParticipant | Sim |  | {} |  |
| /InfractionReport/CounterpartyParticipant | Sim |  | {} |  |
| /InfractionReport/FraudMarkerId | Não |  | {"type": "string", "format": "uuid"} | Id da marcação de fraude. Presente após fechamento com AnalysisResult=AGREED. |
| /InfractionReport/AnalysisResult | Não |  | {"type": "string", "enum": ["AGREED", "DISAGREED"]} | Resultado da análise da infração. |
| /InfractionReport/AnalysisDetails | Não |  | {"maxLength": 2000} | Detalhes da análise da notificação de infração. Obrigatório caso FraudType=OTHER |
| /InfractionReport/CreationTime | Sim |  | {"type": "string", "format": "date-time"} | Data-hora da criação da notificação de infração. |
| /InfractionReport/LastModified | Sim |  | {"type": "string", "format": "date-time"} | Data-hora da última atualização de status. |
| /InfractionReport/InfractionAmount | Não |  | {"type": "number", "format": "currency"} | Valor a ser bloqueado na conta, sempre menor ou igual à soma dos valores das transações de entrada no período. |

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
    "InfractionReport": {
      "$ref": "#/components/schemas/ExtendedInfractionReport"
    }
  },
  "required": [
    "ResponseTime",
    "CorrelationId",
    "InfractionReport"
  ]
}
```
