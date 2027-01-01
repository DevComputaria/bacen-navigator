# CidSetEvent



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Type | Não |  | {"type": "string", "enum": ["ADDED", "REMOVED"]} |  |
| /Cid | Não |  | {"type": "string", "pattern": "^[0-9a-fA-F]{64}$"} | Identificador de conteúdo |
| /Timestamp | Não |  | {"type": "string", "format": "date-time"} | Data-hora do evento |

## Esquema original

```json
{
  "type": "object",
  "properties": {
    "Type": {
      "$ref": "#/components/schemas/CidSetEventType"
    },
    "Cid": {
      "$ref": "#/components/schemas/Cid"
    },
    "Timestamp": {
      "type": "string",
      "format": "date-time",
      "description": "Data-hora do evento"
    }
  }
}
```
