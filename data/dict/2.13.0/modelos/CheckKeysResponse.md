# CheckKeysResponse



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ResponseTime | Não |  | {"type": "string", "format": "date-time"} |  |
| /CorrelationId | Não |  | {"type": "string", "pattern": "^[0-9a-fA-F]{32}$"} | Identificador de correlação para suporte operacional |
| /Keys | Sim |  | {"type": "array"} | Chaves de endereçamento |
| /Keys[]/hasEntry | Não |  | {"type": "boolean", "xml": {"attribute": true}} | Existe vínculo cadastrado para a chave de endereçamento. |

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
    "ResponseTime": {
      "type": "string",
      "format": "date-time"
    },
    "CorrelationId": {
      "$ref": "#/components/schemas/CorrelationId"
    },
    "Keys": {
      "type": "array",
      "description": "Chaves de endereçamento",
      "items": {
        "$ref": "#/components/schemas/ExtendedKey"
      }
    }
  },
  "required": [
    "Keys"
  ]
}
```
