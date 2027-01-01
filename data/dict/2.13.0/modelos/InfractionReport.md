# InfractionReport

Notificação de infração para uma transação liquidada no SPI.

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /TransactionId | Sim |  | {"type": "string", "pattern": "\\w{8,32}"} | Identificador da transação liquidada no SPI. |
| /Reason | Sim |  | {"type": "string", "enum": ["REFUND_REQUEST", "REFUND_CANCELLED"]} | Motivo da notificação de infração |
| /SituationType | Sim |  | {} |  |
| /ReportDetails | Não |  | {"maxLength": 2000} | Detalhes que possam ajudar o PSP contraparte na análise. Obrigatório caso SituationType=OTHER |
| /ContactInformation | Não |  | {"title": "ContactInformation"} | Vide contatos informados na Recuperação de Valores |
| /ContactInformation/Email | Sim |  | {} |  |
| /ContactInformation/Phone | Sim |  | {} |  |

## Esquema original

```json
{
  "type": "object",
  "description": "Notificação de infração para uma transação liquidada no SPI.",
  "properties": {
    "TransactionId": {
      "type": "string",
      "description": "Identificador da transação liquidada no SPI.",
      "example": "E9999901012341234123412345678900",
      "pattern": "\\w{8,32}"
    },
    "Reason": {
      "$ref": "#/components/schemas/InfractionNotificationReason"
    },
    "SituationType": {
      "allOf": [
        {
          "$ref": "#/components/schemas/SituationType"
        },
        {
          "description": "Tipo de situação que deu origem à notificação de infração. Caso Reason=REFUND_CANCELLED, deve ser preenchido com OTHER. Caso criado na v1, será retornado com UNKNOWN."
        }
      ]
    },
    "ReportDetails": {
      "description": "Detalhes que possam ajudar o PSP contraparte na análise. Obrigatório caso SituationType=OTHER",
      "maxLength": 2000
    },
    "ContactInformation": {
      "title": "ContactInformation",
      "allOf": [
        {
          "$ref": "#/components/schemas/ContactInformation"
        }
      ],
      "description": "Vide contatos informados na Recuperação de Valores"
    }
  },
  "required": [
    "TransactionId",
    "SituationType",
    "Reason"
  ]
}
```
