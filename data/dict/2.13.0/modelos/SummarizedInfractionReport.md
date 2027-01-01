# SummarizedInfractionReport



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Id | Sim |  | {"type": "string", "format": "uuid"} |  |
| /ReporterParticipant | Sim |  | {} |  |

## Esquema original

```json
{
  "type": "object",
  "xml": {
    "name": "InfractionReport"
  },
  "properties": {
    "Id": {
      "type": "string",
      "format": "uuid"
    },
    "ReporterParticipant": {
      "allOf": [
        {
          "$ref": "#/components/schemas/ISPB"
        },
        {
          "description": "Identificador SPB do participante que criou a notificação de infração."
        }
      ]
    }
  },
  "required": [
    "Id",
    "ReporterParticipant"
  ]
}
```
