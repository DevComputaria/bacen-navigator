# CancelInfractionReportRequest



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /InfractionReportId | Sim |  | {"type": "string", "format": "uuid"} | ID da notificação de infração |
| /Participant | Sim |  | {} |  |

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
    "InfractionReportId": {
      "type": "string",
      "format": "uuid",
      "description": "ID da notificação de infração"
    },
    "Participant": {
      "allOf": [
        {
          "$ref": "#/components/schemas/ISPB"
        },
        {
          "description": "Identificador SPB do participante que criou a notificação de infração"
        }
      ]
    }
  },
  "required": [
    "InfractionReportId",
    "Participant"
  ]
}
```
