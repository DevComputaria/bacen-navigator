# WindowedValue



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /d90 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 90 dias |
| /m12 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 12 meses |
| /m60 | Não |  | {"type": "integer", "xml": {"attribute": true}} | Valor para os últimos 60 meses |

## Esquema original

```json
{
  "type": "object",
  "properties": {
    "d90": {
      "description": "Valor para os últimos 90 dias",
      "type": "integer",
      "xml": {
        "attribute": true
      }
    },
    "m12": {
      "description": "Valor para os últimos 12 meses",
      "type": "integer",
      "xml": {
        "attribute": true
      }
    },
    "m60": {
      "description": "Valor para os últimos 60 meses",
      "type": "integer",
      "xml": {
        "attribute": true
      }
    }
  }
}
```
