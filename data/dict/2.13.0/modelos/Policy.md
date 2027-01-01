# Policy

Dados do estado de um balde de uma política de limitação de acesso

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /AvailableTokens | Sim |  | {"type": "integer"} | Quantidade de fichas disponíveis no balde no momento da consulta. |
| /Capacity | Sim |  | {"type": "integer"} | Capacidade total de fichas do balde. |
| /RefillTokens | Sim |  | {"type": "integer"} | Quantidade de fichas de reposição periódica. |
| /RefillPeriodSec | Sim |  | {"type": "integer"} | Período de reposição de fichas no balde. |
| /Name | Sim |  | {"type": "string"} | Nome da política de limitação de acesso. |

## Esquema original

```json
{
  "type": "object",
  "description": "Dados do estado de um balde de uma política de limitação de acesso",
  "properties": {
    "AvailableTokens": {
      "type": "integer",
      "description": "Quantidade de fichas disponíveis no balde no momento da consulta."
    },
    "Capacity": {
      "type": "integer",
      "description": "Capacidade total de fichas do balde."
    },
    "RefillTokens": {
      "type": "integer",
      "description": "Quantidade de fichas de reposição periódica."
    },
    "RefillPeriodSec": {
      "type": "integer",
      "description": "Período de reposição de fichas no balde."
    },
    "Name": {
      "type": "string",
      "example": "ENTRIES_READ_PARTICIPANT_INITIATOR",
      "description": "Nome da política de limitação de acesso."
    }
  },
  "required": [
    "AvailableTokens",
    "Capacity",
    "RefillTokens",
    "RefillPeriodSec",
    "Name"
  ]
}
```
