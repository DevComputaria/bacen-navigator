# EventNotification

Notificação de evento

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Id | Sim |  | {"type": "integer"} |  |
| /Event | Sim |  | {"type": "string", "enum": ["FUNDS_RECOVERY_ANALYSED", "FUNDS_RECOVERY_COMPLETED", "FUNDS_RECOVERY_INFORMATION_UPDATED", "FUNDS_RECOVERY_CANCELLED"]} |  |
| /EntityType | Sim |  | {"type": "string", "enum": ["FUNDS_RECOVERY"]} |  |
| /EntityId | Sim |  | {"type": "string"} |  |
| /Timestamp | Sim |  | {"type": "string", "format": "date-time"} |  |
| /Participant | Não |  | {"type": "string"} |  |

## Esquema original

```json
{
  "type": "object",
  "description": "Notificação de evento",
  "properties": {
    "Id": {
      "type": "integer"
    },
    "Event": {
      "$ref": "#/components/schemas/EventType"
    },
    "EntityType": {
      "$ref": "#/components/schemas/EntityType"
    },
    "EntityId": {
      "type": "string"
    },
    "Timestamp": {
      "type": "string",
      "format": "date-time"
    },
    "Participant": {
      "type": "string"
    }
  },
  "required": [
    "Id",
    "Event",
    "EntityType",
    "EntityId",
    "Timestamp"
  ]
}
```
