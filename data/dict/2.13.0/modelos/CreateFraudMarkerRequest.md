# CreateFraudMarkerRequest



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /Participant | Sim |  | {} |  |
| /FraudMarker | Sim |  | {"type": "object"} | Marcação de fraude transacional. |
| /FraudMarker/TaxIdNumber | Sim |  | {} |  |
| /FraudMarker/Key | Não |  | {} |  |
| /FraudMarker/FraudType | Sim |  | {} |  |
| /RequestId | Sim |  | {"type": "string", "format": "uuid"} | Chave de idempotência da requisição. UUID versão 4. |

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
    "Participant": {
      "allOf": [
        {
          "$ref": "#/components/schemas/ISPB"
        },
        {
          "description": "Identificador SPB do participante criador da marcação de fraude"
        }
      ]
    },
    "FraudMarker": {
      "$ref": "#/components/schemas/FraudMarker"
    },
    "RequestId": {
      "$ref": "#/components/schemas/RequestId"
    }
  },
  "required": [
    "Participant",
    "FraudMarker",
    "RequestId"
  ]
}
```
