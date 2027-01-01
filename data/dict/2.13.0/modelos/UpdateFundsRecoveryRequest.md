# UpdateFundsRecoveryRequest



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /FundsRecoveryId | Sim |  | {"type": "string", "format": "uuid"} | ID da Recuperação de Valores |
| /Participant | Sim |  | {} |  |
| /SituationType | Não |  | {} |  |
| /ContactInformation | Não |  | {"type": "object"} | Informações de contato do participante criador do registro. |
| /ContactInformation/Email | Sim |  | {} |  |
| /ContactInformation/Phone | Sim |  | {} |  |
| /ReportDetails | Não |  | {"maxLength": 2000} | Detalhes que possam ajudar o PSP contraparte na análise. |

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
    "FundsRecoveryId": {
      "type": "string",
      "format": "uuid",
      "description": "ID da Recuperação de Valores"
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
          "description": "Tipo de situação que deu origem à Recuperação de Valores."
        }
      ]
    },
    "ContactInformation": {
      "$ref": "#/components/schemas/ContactInformation"
    },
    "ReportDetails": {
      "description": "Detalhes que possam ajudar o PSP contraparte na análise.",
      "maxLength": 2000
    }
  },
  "required": [
    "FundsRecoveryId",
    "Participant"
  ]
}
```
