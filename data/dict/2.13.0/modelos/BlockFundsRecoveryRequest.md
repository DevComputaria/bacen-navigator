# BlockFundsRecoveryRequest



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /Participant | Sim |  | {} |  |
| /FundsRecoveryId | Sim |  | {"type": "string", "format": "uuid"} | Identificador da recuperação de valores. |
| /PrioritizationStrategy | Sim |  | {"type": "string", "enum": ["STANDARD_ALGORITHM", "TRANSACTION_LIST"]} |  |
| /Transactions | Não |  | {"type": "array"} |  |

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
          "description": "Identificador SPB do participante que está solicitando bloqueio."
        }
      ]
    },
    "FundsRecoveryId": {
      "type": "string",
      "format": "uuid",
      "description": "Identificador da recuperação de valores."
    },
    "PrioritizationStrategy": {
      "$ref": "#/components/schemas/PrioritizationStrategy"
    },
    "Transactions": {
      "type": "array",
      "items": {
        "$ref": "#/components/schemas/TransactionId"
      }
    }
  },
  "required": [
    "Participant",
    "FundsRecoveryId",
    "PrioritizationStrategy"
  ]
}
```
