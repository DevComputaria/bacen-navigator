# CreateInfractionReportRequest



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /Participant | Sim |  | {} |  |
| /InfractionReport | Sim |  | {"type": "object"} | Notificação de infração para uma transação liquidada no SPI. |
| /InfractionReport/TransactionId | Sim |  | {"type": "string", "pattern": "\\w{8,32}"} | Identificador da transação liquidada no SPI. |
| /InfractionReport/Reason | Sim |  | {"type": "string", "enum": ["REFUND_REQUEST", "REFUND_CANCELLED"]} | Motivo da notificação de infração |
| /InfractionReport/SituationType | Sim |  | {} |  |
| /InfractionReport/ReportDetails | Não |  | {"maxLength": 2000} | Detalhes que possam ajudar o PSP contraparte na análise. Obrigatório caso SituationType=OTHER |
| /InfractionReport/ContactInformation | Não |  | {"title": "ContactInformation"} | Vide contatos informados na Recuperação de Valores |
| /InfractionReport/ContactInformation/Email | Sim |  | {} |  |
| /InfractionReport/ContactInformation/Phone | Sim |  | {} |  |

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
    "Participant": {
      "allOf": [
        {
          "$ref": "#/components/schemas/ISPB"
        },
        {
          "description": "Identificador SPB do participante criador da notificação de infração"
        }
      ]
    },
    "InfractionReport": {
      "$ref": "#/components/schemas/InfractionReport"
    }
  },
  "required": [
    "Participant",
    "InfractionReport"
  ]
}
```
