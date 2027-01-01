# RefundReason

Razão da solicitação de devolução.

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |

## Esquema original

```json
{
  "type": "string",
  "enum": [
    "FRAUD",
    "OPERATIONAL_FLAW",
    "REFUND_CANCELLED (DEPRECATED)",
    "PIX_AUTOMATICO"
  ],
  "description": "Razão da solicitação de devolução.",
  "x-enumDescriptions": {
    "FRAUD": "Em caso de fraude (apenas para Notificações de Infração remanescentes do MED 1)",
    "OPERATIONAL_FLAW": "Por falha operacional",
    "REFUND_CANCELLED (DEPRECATED)": "Descontinuado",
    "PIX_AUTOMATICO": "Por falha operacional em Pix Automático"
  }
}
```
