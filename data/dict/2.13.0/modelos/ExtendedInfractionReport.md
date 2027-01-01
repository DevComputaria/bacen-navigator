# ExtendedInfractionReport



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /TransactionId | Sim |  | {"type": "string", "pattern": "\\w{8,32}"} | Identificador da transação liquidada no SPI. |
| /Reason | Sim |  | {"type": "string", "enum": ["REFUND_REQUEST", "REFUND_CANCELLED"]} | Motivo da notificação de infração |
| /SituationType | Sim |  | {} |  |
| /ReportDetails | Não |  | {"maxLength": 2000} | Detalhes que possam ajudar o PSP contraparte na análise. Obrigatório caso SituationType=OTHER |
| /ContactInformation | Não |  | {"title": "ContactInformation"} | Vide contatos informados na Recuperação de Valores |
| /ContactInformation/Email | Sim |  | {} |  |
| /ContactInformation/Phone | Sim |  | {} |  |
| /Id | Sim |  | {"type": "string", "format": "uuid"} |  |
| /FundsRecoveryId | Não |  | {"type": "string", "format": "uuid"} | Identificador da recuperação de valores. Presente caso a notificação de infração tenha sido gerada em uma recuperação de valores. |
| /TransactionDepth | Não |  | {"type": "integer"} | Profundidade da transação no grafo de rastreamento. A transação raiz, por definição, tem profundidade 1. |
| /Status | Sim |  | {"type": "string", "enum": ["OPEN", "ACKNOWLEDGED", "CLOSED", "CANCELLED"]} |  |
| /ReporterParticipant | Sim |  | {} |  |
| /CounterpartyParticipant | Sim |  | {} |  |
| /FraudMarkerId | Não |  | {"type": "string", "format": "uuid"} | Id da marcação de fraude. Presente após fechamento com AnalysisResult=AGREED. |
| /AnalysisResult | Não |  | {"type": "string", "enum": ["AGREED", "DISAGREED"]} | Resultado da análise da infração. |
| /AnalysisDetails | Não |  | {"maxLength": 2000} | Detalhes da análise da notificação de infração. Obrigatório caso FraudType=OTHER |
| /CreationTime | Sim |  | {"type": "string", "format": "date-time"} | Data-hora da criação da notificação de infração. |
| /LastModified | Sim |  | {"type": "string", "format": "date-time"} | Data-hora da última atualização de status. |
| /InfractionAmount | Não |  | {"type": "number", "format": "currency"} | Valor a ser bloqueado na conta, sempre menor ou igual à soma dos valores das transações de entrada no período. |

## Esquema original

```json
{
  "allOf": [
    {
      "$ref": "#/components/schemas/InfractionReport"
    },
    {
      "type": "object",
      "xml": {
        "name": "InfractionReport"
      },
      "properties": {
        "Id": {
          "type": "string",
          "format": "uuid"
        },
        "FundsRecoveryId": {
          "type": "string",
          "format": "uuid",
          "description": "Identificador da recuperação de valores. Presente caso a notificação de infração tenha sido gerada em uma recuperação de valores."
        },
        "TransactionDepth": {
          "type": "integer",
          "description": "Profundidade da transação no grafo de rastreamento. A transação raiz, por definição, tem profundidade 1."
        },
        "Status": {
          "$ref": "#/components/schemas/InfractionReportStatus"
        },
        "ReporterParticipant": {
          "allOf": [
            {
              "$ref": "#/components/schemas/ISPB"
            },
            {
              "description": "Identificador SPB do participante pagador da transação vinculada à notificação de infração."
            }
          ]
        },
        "CounterpartyParticipant": {
          "allOf": [
            {
              "$ref": "#/components/schemas/ISPB"
            },
            {
              "description": "Identificador SPB do participante recebedor da transação vinculada à notificação de infração."
            }
          ]
        },
        "FraudMarkerId": {
          "type": "string",
          "format": "uuid",
          "description": "Id da marcação de fraude. Presente após fechamento com AnalysisResult=AGREED."
        },
        "AnalysisResult": {
          "$ref": "#/components/schemas/AnalysisResult"
        },
        "AnalysisDetails": {
          "$ref": "#/components/schemas/AnalysisDetails"
        },
        "CreationTime": {
          "type": "string",
          "format": "date-time",
          "description": "Data-hora da criação da notificação de infração."
        },
        "LastModified": {
          "type": "string",
          "format": "date-time",
          "description": "Data-hora da última atualização de status."
        },
        "InfractionAmount": {
          "type": "number",
          "format": "currency",
          "description": "Valor a ser bloqueado na conta, sempre menor ou igual à soma dos valores das transações de entrada no período.",
          "example": 100
        }
      },
      "required": [
        "Id",
        "Status",
        "SituationType",
        "ReporterParticipant",
        "CounterpartyParticipant",
        "CreationTime",
        "LastModified"
      ]
    }
  ]
}
```
