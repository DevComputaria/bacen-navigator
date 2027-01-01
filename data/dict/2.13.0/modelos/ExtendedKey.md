# ExtendedKey



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /hasEntry | Não |  | {"type": "boolean", "xml": {"attribute": true}} | Existe vínculo cadastrado para a chave de endereçamento. |

## Esquema original

```json
{
  "allOf": [
    {
      "$ref": "#/components/schemas/Key"
    },
    {
      "type": "string",
      "description": "Chave de endereçamento.",
      "xml": {
        "name": "Key"
      },
      "properties": {
        "hasEntry": {
          "type": "boolean",
          "description": "Existe vínculo cadastrado para a chave de endereçamento.",
          "xml": {
            "attribute": true
          }
        }
      }
    }
  ]
}
```
