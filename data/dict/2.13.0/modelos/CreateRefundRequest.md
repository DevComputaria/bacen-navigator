# CreateRefundRequest



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /Participant | Sim |  | {} |  |
| /Refund | Sim |  | {"type": "object"} | Solicitação de devolução de uma transação. |
| /Refund/TransactionId | Sim |  | {"type": "string", "pattern": "\\w{32}"} | Transação sendo contestada. |
| /Refund/RefundReason | Sim |  | {"type": "string", "enum": ["FRAUD", "OPERATIONAL_FLAW", "REFUND_CANCELLED (DEPRECATED)", "PIX_AUTOMATICO"], "x-enumDescriptions": {"FRAUD": "Em caso de fraude (apenas para Notificações de Infração remanescentes do MED 1)", "OPERATIONAL_FLAW": "Por falha operacional", "REFUND_CANCELLED (DEPRECATED)": "Descontinuado", "PIX_AUTOMATICO": "Por falha operacional em Pix Automático"}} | Razão da solicitação de devolução. |
| /Refund/RefundAmount | Sim |  | {"type": "number", "format": "currency"} | Valor solicitado para devolução. |
| /Refund/RefundDetails | Não |  | {"maxLength": 2000} | Breve descrição do motivo da solicitação de devolução. Obrigatório se RefundReason for `OPERATIONAL_FLAW`. |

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
          "description": "Identificador SPB do participante que está solicitando a devolução."
        }
      ]
    },
    "Refund": {
      "$ref": "#/components/schemas/Refund"
    }
  },
  "required": [
    "Participant",
    "Refund"
  ]
}
```
