# DeleteEntryRequest



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /Key | Sim |  | {"type": "string", "maxLength": 77} |  |
| /Participant | Sim |  | {} |  |
| /Reason | Sim |  | {} |  |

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
    "Key": {
      "$ref": "#/components/schemas/Key"
    },
    "Participant": {
      "allOf": [
        {
          "$ref": "#/components/schemas/ISPB"
        },
        {
          "description": "Identificador SPB do provedor da conta ao qual a chave está vinculada"
        }
      ]
    },
    "Reason": {
      "allOf": [
        {
          "$ref": "#/components/schemas/EntryOperationReason"
        },
        {
          "description": "Valores válidos: `USER_REQUESTED`, `ACCOUNT_CLOSURE`, `RECONCILIATION`, `FRAUD` e `RFB_VALIDATION`"
        }
      ]
    }
  },
  "required": [
    "Key",
    "Participant",
    "Reason"
  ]
}
```
