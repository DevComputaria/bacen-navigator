# TrackingGraphPerson

Pessoa titular de conta no Grafo de Rastreamento.

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Id | Sim | oneOf NATURAL_PERSON | {"type": "integer"} | Pseudo identificador. |
| /Type | Sim | oneOf NATURAL_PERSON | {"type": "string", "default": "NATURAL_PERSON"} |  |
| /Id | Sim | oneOf LEGAL_PERSON | {"type": "integer"} | Pseudo identificador. |
| /Type | Sim | oneOf LEGAL_PERSON | {"type": "string", "default": "LEGAL_PERSON"} |  |
| /EntityCreationDate | Não | oneOf LEGAL_PERSON | {"type": "string", "format": "date-time"} | Data de criação da entidade jurídica. |

## Esquema original

```json
{
  "type": "object",
  "xml": {
    "name": "Person"
  },
  "description": "Pessoa titular de conta no Grafo de Rastreamento.",
  "oneOf": [
    {
      "type": "object",
      "title": "NATURAL_PERSON",
      "description": "Pessoa Física no Grafo de Rastreamento",
      "properties": {
        "Id": {
          "type": "integer",
          "description": "Pseudo identificador."
        },
        "Type": {
          "type": "string",
          "default": "NATURAL_PERSON"
        }
      },
      "required": [
        "Id",
        "Type"
      ]
    },
    {
      "type": "object",
      "title": "LEGAL_PERSON",
      "description": "Pessoa Jurídica no Grafo de Rastreamento",
      "properties": {
        "Id": {
          "type": "integer",
          "description": "Pseudo identificador."
        },
        "Type": {
          "type": "string",
          "default": "LEGAL_PERSON"
        },
        "EntityCreationDate": {
          "type": "string",
          "format": "date-time",
          "description": "Data de criação da entidade jurídica."
        }
      },
      "required": [
        "Id",
        "Type"
      ]
    }
  ]
}
```
