# UpdateInfractionReportRequest



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /InfractionReportId | Sim |  | {"type": "string", "format": "uuid"} | ID da notificação de infração |
| /Participant | Sim |  | {} |  |
| /SituationType | Não |  | {} |  |
| /ContactInformation | Não |  | {"type": "object"} | Informações de contato do participante criador do registro. |
| /ContactInformation/Email | Sim |  | {} |  |
| /ContactInformation/Phone | Sim |  | {} |  |
| /ReportDetails | Não |  | {"maxLength": 2000} | Detalhes que possam ajudar o PSP contraparte na análise. Obrigatório caso SituationType=OTHER |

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
          "description": "Identificador SPB do participante."
        }
      ]
    },
    "SituationType": {
      "allOf": [
        {
          "$ref": "#/components/schemas/SituationType"
        },
        {
          "description": "Tipo de situação que deu origem à notificação de infração."
        }
      ]
    },
    "ContactInformation": {
      "$ref": "#/components/schemas/ContactInformation"
    },
    "ReportDetails": {
      "description": "Detalhes que possam ajudar o PSP contraparte na análise. Obrigatório caso SituationType=OTHER",
      "maxLength": 2000
    }
  },
  "required": [
    "InfractionReportId",
    "Participant"
  ]
}
```
