# ListEntryFraudMarkersResponse



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ResponseTime | Sim |  | {"type": "string", "format": "date-time"} |  |
| /CorrelationId | Sim |  | {"type": "string", "pattern": "^[0-9a-fA-F]{32}$"} | Identificador de correlação para suporte operacional |
| /Key | Sim |  | {"type": "string", "maxLength": 77} |  |
| /OwnerFraudMarkers | Não |  | {"type": "array"} |  |
| /OwnerFraudMarkers[]/Id | Sim |  | {"type": "string", "format": "uuid"} |  |
| /OwnerFraudMarkers[]/RegistrantParticipant | Sim |  | {} |  |
| /KeyFraudMarkers | Não |  | {"type": "array"} |  |
| /KeyFraudMarkers[]/Id | Sim |  | {"type": "string", "format": "uuid"} |  |
| /KeyFraudMarkers[]/RegistrantParticipant | Sim |  | {} |  |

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
    "OwnerFraudMarkers": {
      "type": "array",
      "items": {
        "$ref": "#/components/schemas/SummarizedFraudMarker"
      }
    },
    "KeyFraudMarkers": {
      "type": "array",
      "items": {
        "$ref": "#/components/schemas/SummarizedFraudMarker"
      }
    }
  },
  "required": [
    "ResponseTime",
    "CorrelationId",
    "Key"
  ]
}
```
