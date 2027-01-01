# ListEventNotificationsResponse



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ResponseTime | Sim |  | {"type": "string", "format": "date-time"} |  |
| /CorrelationId | Sim |  | {"type": "string", "pattern": "^[0-9a-fA-F]{32}$"} | Identificador de correlação para suporte operacional |
| /HasMoreElements | Não |  | {"type": "boolean"} | Existem mais elementos para iterar |
| /NextCursor | Não |  | {"type": "string"} |  |
| /EventNotifications | Não |  | {"type": "array"} |  |
| /EventNotifications[]/Id | Sim |  | {"type": "integer"} |  |
| /EventNotifications[]/Event | Sim |  | {"type": "string", "enum": ["FUNDS_RECOVERY_ANALYSED", "FUNDS_RECOVERY_COMPLETED", "FUNDS_RECOVERY_INFORMATION_UPDATED", "FUNDS_RECOVERY_CANCELLED"]} |  |
| /EventNotifications[]/EntityType | Sim |  | {"type": "string", "enum": ["FUNDS_RECOVERY"]} |  |
| /EventNotifications[]/EntityId | Sim |  | {"type": "string"} |  |
| /EventNotifications[]/Timestamp | Sim |  | {"type": "string", "format": "date-time"} |  |
| /EventNotifications[]/Participant | Não |  | {"type": "string"} |  |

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
    "NextCursor": {
      "type": "string"
    },
    "EventNotifications": {
      "type": "array",
      "items": {
        "$ref": "#/components/schemas/EventNotification"
      }
    }
  },
  "required": [
    "ResponseTime",
    "CorrelationId"
  ]
}
```
