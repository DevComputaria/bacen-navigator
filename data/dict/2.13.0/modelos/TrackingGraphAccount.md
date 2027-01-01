# TrackingGraphAccount

Conta no Grafo de Rastreamento

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Id | Sim |  | {"type": "integer"} |  |
| /OwnerId | Sim |  | {"type": "integer"} |  |
| /Participant | Sim |  | {} |  |
| /OpeningDate | Não |  | {"type": "string", "format": "date-time"} | Data de abertura da conta. Para o horário, caso não seja conhecido, convenciona-se o início do dia em BRT |

## Esquema original

```json
{
  "type": "object",
  "xml": {
    "name": "Account"
  },
  "description": "Conta no Grafo de Rastreamento",
  "properties": {
    "Id": {
      "type": "integer"
    },
    "OwnerId": {
      "type": "integer"
    },
    "Participant": {
      "allOf": [
        {
          "$ref": "#/components/schemas/ISPB"
        },
        {
          "description": "Identificador SPB do participante domicílio da conta."
        }
      ]
    },
    "OpeningDate": {
      "type": "string",
      "description": "Data de abertura da conta. Para o horário, caso não seja conhecido, convenciona-se o início do dia em BRT",
      "format": "date-time"
    }
  },
  "required": [
    "Id",
    "Participant",
    "OwnerId"
  ]
}
```
