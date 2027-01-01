# CheckKeysRequest



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Keys | Sim |  | {"type": "array", "minItems": 1, "maxItems": 200} | Chaves de endereçamento |

## Esquema original

```json
{
  "type": "object",
  "properties": {
    "Keys": {
      "type": "array",
      "minItems": 1,
      "maxItems": 200,
      "description": "Chaves de endereçamento",
      "items": {
        "$ref": "#/components/schemas/Key"
      }
    }
  },
  "required": [
    "Keys"
  ]
}
```
