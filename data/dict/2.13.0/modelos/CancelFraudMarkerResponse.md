# CancelFraudMarkerResponse



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ResponseTime | Sim |  | {"type": "string", "format": "date-time"} |  |
| /CorrelationId | Sim |  | {"type": "string", "pattern": "^[0-9a-fA-F]{32}$"} | Identificador de correlação para suporte operacional |
| /FraudMarker | Sim |  | {} |  |
| /FraudMarker/TaxIdNumber | Sim |  | {} |  |
| /FraudMarker/Key | Não |  | {} |  |
| /FraudMarker/FraudType | Sim |  | {} |  |
| /FraudMarker/Id | Sim |  | {"type": "string", "format": "uuid"} |  |
| /FraudMarker/Status | Sim |  | {"type": "string", "enum": ["REGISTERED", "CANCELLED"]} |  |
| /FraudMarker/CreationTime | Sim |  | {"type": "string", "format": "date-time"} | Data-hora da criação do marcador de fraude |
| /FraudMarker/LastModified | Sim |  | {"type": "string", "format": "date-time"} | Data-hora da última atualização de status |
| /FraudMarker/InfractionReport | Não |  | {} |  |
| /FraudMarker/InfractionReport/Id | Sim |  | {"type": "string", "format": "uuid"} |  |
| /FraudMarker/InfractionReport/ReporterParticipant | Sim |  | {} |  |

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
    "FraudMarker": {
      "$ref": "#/components/schemas/ExtendedFraudMarker"
    }
  },
  "required": [
    "ResponseTime",
    "CorrelationId",
    "FraudMarker"
  ]
}
```
