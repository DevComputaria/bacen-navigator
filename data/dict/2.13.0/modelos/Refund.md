# Refund

Solicitação de devolução de uma transação.

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /TransactionId | Sim |  | {"type": "string", "pattern": "\\w{32}"} | Transação sendo contestada. |
| /RefundReason | Sim |  | {"type": "string", "enum": ["FRAUD", "OPERATIONAL_FLAW", "REFUND_CANCELLED (DEPRECATED)", "PIX_AUTOMATICO"], "x-enumDescriptions": {"FRAUD": "Em caso de fraude (apenas para Notificações de Infração remanescentes do MED 1)", "OPERATIONAL_FLAW": "Por falha operacional", "REFUND_CANCELLED (DEPRECATED)": "Descontinuado", "PIX_AUTOMATICO": "Por falha operacional em Pix Automático"}} | Razão da solicitação de devolução. |
| /RefundAmount | Sim |  | {"type": "number", "format": "currency"} | Valor solicitado para devolução. |
| /RefundDetails | Não |  | {"maxLength": 2000} | Breve descrição do motivo da solicitação de devolução. Obrigatório se RefundReason for `OPERATIONAL_FLAW`. |

## Esquema original

```json
{
  "type": "object",
  "description": "Solicitação de devolução de uma transação.",
  "properties": {
    "TransactionId": {
      "type": "string",
      "description": "Transação sendo contestada.",
      "example": "E9999901012341234123412345678900",
      "pattern": "\\w{32}"
    },
    "RefundReason": {
      "$ref": "#/components/schemas/RefundReason"
    },
    "RefundAmount": {
      "type": "number",
      "format": "currency",
      "description": "Valor solicitado para devolução.",
      "example": 100
    },
    "RefundDetails": {
      "description": "Breve descrição do motivo da solicitação de devolução. Obrigatório se RefundReason for `OPERATIONAL_FLAW`.",
      "maxLength": 2000
    }
  },
  "required": [
    "TransactionId",
    "RefundReason",
    "RefundAmount"
  ]
}
```
