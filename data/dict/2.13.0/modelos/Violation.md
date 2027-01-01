# Violation



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /reason | Sim |  | {"type": "string"} |  |
| /value | Não |  | {"type": "string"} |  |
| /property | Não |  | {"type": "string"} |  |
| /minParameterValue | Não |  | {"type": "string"} |  |
| /maxParameterValue | Não |  | {"type": "string"} |  |

## Esquema original

```json
{
  "type": "object",
  "xml": {
    "name": "violation"
  },
  "properties": {
    "reason": {
      "type": "string"
    },
    "value": {
      "type": "string"
    },
    "property": {
      "type": "string"
    },
    "minParameterValue": {
      "type": "string"
    },
    "maxParameterValue": {
      "type": "string"
    }
  },
  "required": [
    "reason"
  ]
}
```
