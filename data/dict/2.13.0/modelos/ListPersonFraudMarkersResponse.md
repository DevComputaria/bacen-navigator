# ListPersonFraudMarkersResponse



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ResponseTime | Sim |  | {"type": "string", "format": "date-time"} |  |
| /CorrelationId | Sim |  | {"type": "string", "pattern": "^[0-9a-fA-F]{32}$"} | Identificador de correlação para suporte operacional |
| /TaxIdNumber | Sim |  | {} |  |
| /PersonFraudMarkers | Não |  | {"type": "array"} |  |
| /PersonFraudMarkers[]/Id | Sim |  | {"type": "string", "format": "uuid"} |  |
| /PersonFraudMarkers[]/RegistrantParticipant | Sim |  | {} |  |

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
    "TaxIdNumber": {
      "allOf": [
        {
          "$ref": "#/components/schemas/TaxIdNumber"
        },
        {
          "description": "CPF ou CNPJ do usuário final"
        }
      ]
    },
    "PersonFraudMarkers": {
      "type": "array",
      "items": {
        "$ref": "#/components/schemas/SummarizedFraudMarker"
      }
    }
  },
  "required": [
    "ResponseTime",
    "CorrelationId",
    "TaxIdNumber"
  ]
}
```
