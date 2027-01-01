# Problem



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /type | Sim |  | {"type": "string", "format": "uri"} |  |
| /title | Sim |  | {"type": "string"} |  |
| /status | Sim |  | {"type": "integer"} |  |
| /detail | Não |  | {"type": "string"} |  |
| /correlationId | Não |  | {"type": "string"} | Identificador de correlação do problema para fins de suporte |
| /violations | Não |  | {"type": "array"} |  |
| /violations[]/reason | Sim |  | {"type": "string"} |  |
| /violations[]/value | Não |  | {"type": "string"} |  |
| /violations[]/property | Não |  | {"type": "string"} |  |
| /violations[]/minParameterValue | Não |  | {"type": "string"} |  |
| /violations[]/maxParameterValue | Não |  | {"type": "string"} |  |

## Esquema original

```json
{
  "type": "object",
  "xml": {
    "name": "problem",
    "namespace": "urn:ietf:rfc:7807"
  },
  "properties": {
    "Signature": {
      "type": "object",
      "xml": {
        "prefix": "ds",
        "namespace": "http://www.w3.org/2000/09/xmldsig#"
      }
    },
    "type": {
      "type": "string",
      "format": "uri",
      "example": "https://dict.pi.rsfn.net.br/api/v2/error/NotFound"
    },
    "title": {
      "type": "string",
      "example": "Not found"
    },
    "status": {
      "type": "integer",
      "example": 404
    },
    "detail": {
      "type": "string"
    },
    "correlationId": {
      "type": "string",
      "description": "Identificador de correlação do problema para fins de suporte"
    },
    "violations": {
      "type": "array",
      "items": {
        "$ref": "#/components/schemas/Violation"
      }
    }
  },
  "required": [
    "type",
    "title",
    "status"
  ]
}
```
