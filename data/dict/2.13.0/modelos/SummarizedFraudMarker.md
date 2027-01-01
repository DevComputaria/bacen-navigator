# SummarizedFraudMarker



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Id | Sim |  | {"type": "string", "format": "uuid"} |  |
| /RegistrantParticipant | Sim |  | {} |  |

## Esquema original

```json
{
  "type": "object",
  "xml": {
    "name": "FraudMarker"
  },
  "properties": {
    "Id": {
      "type": "string",
      "format": "uuid"
    },
    "RegistrantParticipant": {
      "allOf": [
        {
          "$ref": "#/components/schemas/ISPB"
        },
        {
          "description": "Identificador SPB do participante que registrou a marcação de fraude."
        }
      ]
    }
  },
  "required": [
    "Id",
    "RegistrantParticipant"
  ]
}
```
