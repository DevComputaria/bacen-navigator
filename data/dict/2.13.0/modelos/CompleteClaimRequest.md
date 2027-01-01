# CompleteClaimRequest



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ClaimId | Sim |  | {"type": "string", "format": "uuid"} |  |
| /Participant | Sim |  | {} |  |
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
    "ClaimId": {
      "type": "string",
      "format": "uuid"
    },
    "Participant": {
      "allOf": [
        {
          "$ref": "#/components/schemas/ISPB"
        },
        {
          "description": "Identificador SPB do reivindicador"
        }
      ]
    },
    "RequestId": {
      "$ref": "#/components/schemas/RequestId"
    }
  },
  "required": [
    "ClaimId",
    "Participant",
    "RequestId"
  ]
}
```
