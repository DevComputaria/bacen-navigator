# GetPolicyResponse



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ResponseTime | Sim |  | {"type": "string", "format": "date-time"} |  |
| /CorrelationId | Sim |  | {"type": "string", "pattern": "^[0-9a-fA-F]{32}$"} | Identificador de correlação para suporte operacional |
| /Category | Sim |  | {"enum": ["A", "B", "C", "D", "E", "F"], "type": "string", "pattern": "^[A-F]{1}$"} | Categoria de política de limitação de acesso em que se encontra o participante. |
| /Policy | Sim |  | {"type": "object"} | Dados do estado de um balde de uma política de limitação de acesso |
| /Policy/AvailableTokens | Sim |  | {"type": "integer"} | Quantidade de fichas disponíveis no balde no momento da consulta. |
| /Policy/Capacity | Sim |  | {"type": "integer"} | Capacidade total de fichas do balde. |
| /Policy/RefillTokens | Sim |  | {"type": "integer"} | Quantidade de fichas de reposição periódica. |
| /Policy/RefillPeriodSec | Sim |  | {"type": "integer"} | Período de reposição de fichas no balde. |
| /Policy/Name | Sim |  | {"type": "string"} | Nome da política de limitação de acesso. |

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
    "Policy": {
      "$ref": "#/components/schemas/Policy"
    }
  },
  "required": [
    "ResponseTime",
    "CorrelationId",
    "Category",
    "Policy"
  ]
}
```
