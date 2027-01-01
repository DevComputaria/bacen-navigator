# CloseInfractionReportRequest



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /InfractionReportId | Sim |  | {"type": "string", "format": "uuid"} | ID da notificação de infração |
| /Participant | Sim |  | {} |  |
| /FraudType | Não |  | {} |  |
| /AnalysisResult | Sim |  | {"type": "string", "enum": ["AGREED", "DISAGREED"]} | Resultado da análise da infração. |
| /AnalysisDetails | Não |  | {"maxLength": 2000} | Detalhes da análise da notificação de infração. Obrigatório caso FraudType=OTHER |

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
    "InfractionReportId": {
      "type": "string",
      "format": "uuid",
      "description": "ID da notificação de infração"
    },
    "Participant": {
      "allOf": [
        {
          "$ref": "#/components/schemas/ISPB"
        },
        {
          "description": "Identificador SPB do participante."
        }
      ]
    },
    "FraudType": {
      "allOf": [
        {
          "$ref": "#/components/schemas/FraudType"
        },
        {
          "description": "Tipo de fraude verificada. Obrigatório caso AnalysisResult = AGREED"
        }
      ]
    },
    "AnalysisResult": {
      "$ref": "#/components/schemas/AnalysisResult"
    },
    "AnalysisDetails": {
      "$ref": "#/components/schemas/AnalysisDetails"
    }
  },
  "required": [
    "InfractionReportId",
    "Participant",
    "AnalysisResult"
  ]
}
```
