# CancelRefundRequest



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /RefundId | Sim |  | {"type": "string", "format": "uuid"} | ID da solicitação de devolução |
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
    "RefundId": {
      "type": "string",
      "format": "uuid",
      "description": "ID da solicitação de devolução"
    },
    "Participant": {
      "allOf": [
        {
          "$ref": "#/components/schemas/ISPB"
        },
        {
          "description": "Identificador SPB do participante que abriu a solicitação"
        }
      ]
    }
  },
  "required": [
    "RefundId",
    "Participant"
  ]
}
```
