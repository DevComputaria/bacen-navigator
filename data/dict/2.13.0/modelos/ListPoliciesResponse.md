# ListPoliciesResponse



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ResponseTime | Sim |  | {"type": "string", "format": "date-time"} |  |
| /CorrelationId | Sim |  | {"type": "string", "pattern": "^[0-9a-fA-F]{32}$"} | Identificador de correlação para suporte operacional |
| /Category | Sim |  | {"enum": ["A", "B", "C", "D", "E", "F"], "type": "string", "pattern": "^[A-F]{1}$"} | Categoria de política de limitação de acesso em que se encontra o participante. |
| /Policies | Não |  | {"type": "array"} |  |
| /Policies[]/AvailableTokens | Sim |  | {"type": "integer"} | Quantidade de fichas disponíveis no balde no momento da consulta. |
| /Policies[]/Capacity | Sim |  | {"type": "integer"} | Capacidade total de fichas do balde. |
| /Policies[]/RefillTokens | Sim |  | {"type": "integer"} | Quantidade de fichas de reposição periódica. |
| /Policies[]/RefillPeriodSec | Sim |  | {"type": "integer"} | Período de reposição de fichas no balde. |
| /Policies[]/Name | Sim |  | {"type": "string"} | Nome da política de limitação de acesso. |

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
    "Category": {
      "$ref": "#/components/schemas/PolicyCategory"
    },
    "Policies": {
      "type": "array",
      "items": {
        "$ref": "#/components/schemas/Policy"
      }
    }
  },
  "required": [
    "ResponseTime",
    "CorrelationId",
    "Category"
  ]
}
```
