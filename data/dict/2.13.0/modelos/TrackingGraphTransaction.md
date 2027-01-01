# TrackingGraphTransaction

Transação no Grafo de Rastreamento

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Id | Sim |  | {} |  |
| /DebtorAccountId | Sim |  | {"type": "integer"} |  |
| /CreditorAccountId | Sim |  | {"type": "integer"} |  |
| /Amount | Sim |  | {"type": "number", "format": "currency"} | Valor da transação. |
| /RefundableAmount | Sim |  | {"type": "number", "format": "currency"} | Valor disponível para devolução da transação. |
| /SettlementTime | Sim |  | {"type": "string", "format": "date-time"} | Data-hora de liquidação da transação. |
| /TransactionDepth | Não |  | {"type": "integer"} | Profundidade da transação no grafo de rastreamento. A transação raiz, por definição, tem profundidade 1. |

## Esquema original

```json
{
  "type": "object",
  "xml": {
    "name": "Transaction"
  },
  "description": "Transação no Grafo de Rastreamento",
  "properties": {
    "Id": {
      "allOf": [
        {
          "$ref": "#/components/schemas/TransactionId"
        },
        {
          "description": "Identificador da transação"
        }
      ]
    },
    "DebtorAccountId": {
      "type": "integer"
    },
    "CreditorAccountId": {
      "type": "integer"
    },
    "Amount": {
      "type": "number",
      "format": "currency",
      "description": "Valor da transação.",
      "example": 1000
    },
    "RefundableAmount": {
      "type": "number",
      "format": "currency",
      "description": "Valor disponível para devolução da transação.",
      "example": 100
    },
    "SettlementTime": {
      "type": "string",
      "description": "Data-hora de liquidação da transação.",
      "format": "date-time"
    },
    "TransactionDepth": {
      "type": "integer",
      "description": "Profundidade da transação no grafo de rastreamento. A transação raiz, por definição, tem profundidade 1."
    }
  },
  "required": [
    "Id",
    "DebtorAccountId",
    "CreditorAccountId",
    "Amount",
    "RefundableAmount",
    "SettlementTime"
  ]
}
```
