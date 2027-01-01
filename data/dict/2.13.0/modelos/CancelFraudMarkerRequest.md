# CancelFraudMarkerRequest



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /FraudMarkerId | Sim |  | {"type": "string", "format": "uuid"} | ID da marcação de fraude |
| /Participant | Sim |  | {} |  |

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
    "FraudMarkerId": {
      "type": "string",
      "format": "uuid",
      "description": "ID da marcação de fraude"
    },
    "Participant": {
      "allOf": [
        {
          "$ref": "#/components/schemas/ISPB"
        },
        {
          "description": "Identificador SPB do participante que solicita cancelamento"
        }
      ]
    }
  },
  "required": [
    "FraudMarkerId",
    "Participant"
  ]
}
```
