# CancelFundsRecoveryRequest



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /Participant | Sim |  | {} |  |
| /FundsRecoveryId | Sim |  | {"type": "string", "format": "uuid"} | Identificador da recuperação de valores. |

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
          "description": "Identificador SPB do participante que está solicitando cancelamento."
        }
      ]
    },
    "FundsRecoveryId": {
      "type": "string",
      "format": "uuid",
      "description": "Identificador da recuperação de valores."
    }
  },
  "required": [
    "Participant",
    "FundsRecoveryId"
  ]
}
```
