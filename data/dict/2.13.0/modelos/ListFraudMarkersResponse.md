# ListFraudMarkersResponse



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ResponseTime | Sim |  | {"type": "string", "format": "date-time"} |  |
| /CorrelationId | Sim |  | {"type": "string", "pattern": "^[0-9a-fA-F]{32}$"} | Identificador de correlação para suporte operacional |
| /HasMoreElements | Sim |  | {"type": "boolean"} | Existem mais elementos para iterar |
| /FraudMarkers | Não |  | {"type": "array"} |  |
| /FraudMarkers[]/TaxIdNumber | Sim |  | {} |  |
| /FraudMarkers[]/Key | Não |  | {} |  |
| /FraudMarkers[]/FraudType | Sim |  | {} |  |
| /FraudMarkers[]/Id | Sim |  | {"type": "string", "format": "uuid"} |  |
| /FraudMarkers[]/Status | Sim |  | {"type": "string", "enum": ["REGISTERED", "CANCELLED"]} |  |
| /FraudMarkers[]/CreationTime | Sim |  | {"type": "string", "format": "date-time"} | Data-hora da criação do marcador de fraude |
| /FraudMarkers[]/LastModified | Sim |  | {"type": "string", "format": "date-time"} | Data-hora da última atualização de status |
| /FraudMarkers[]/InfractionReport | Não |  | {"type": "object"} | Informações da notificação de infração. |
| /FraudMarkers[]/InfractionReport/Id | Não |  | {"type": "string", "format": "uuid"} | ID da notificação de infração associada ao marcador de fraude. |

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
    "FraudMarkers": {
      "type": "array",
      "items": {
        "$ref": "#/components/schemas/ExtendedItemFraudMarker"
      }
    }
  },
  "required": [
    "ResponseTime",
    "CorrelationId",
    "HasMoreElements",
    "Total"
  ]
}
```
