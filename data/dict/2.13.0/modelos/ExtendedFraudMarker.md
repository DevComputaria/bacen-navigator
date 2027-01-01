# ExtendedFraudMarker



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /TaxIdNumber | Sim |  | {} |  |
| /Key | Não |  | {} |  |
| /FraudType | Sim |  | {} |  |
| /Id | Sim |  | {"type": "string", "format": "uuid"} |  |
| /Status | Sim |  | {"type": "string", "enum": ["REGISTERED", "CANCELLED"]} |  |
| /CreationTime | Sim |  | {"type": "string", "format": "date-time"} | Data-hora da criação do marcador de fraude |
| /LastModified | Sim |  | {"type": "string", "format": "date-time"} | Data-hora da última atualização de status |
| /InfractionReport | Não |  | {} |  |
| /InfractionReport/Id | Sim |  | {"type": "string", "format": "uuid"} |  |
| /InfractionReport/ReporterParticipant | Sim |  | {} |  |

## Esquema original

```json
{
  "allOf": [
    {
      "$ref": "#/components/schemas/FraudMarker"
    },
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
        "Status": {
          "$ref": "#/components/schemas/FraudMarkerStatus"
        },
        "CreationTime": {
          "type": "string",
          "format": "date-time",
          "description": "Data-hora da criação do marcador de fraude"
        },
        "LastModified": {
          "type": "string",
          "format": "date-time",
          "description": "Data-hora da última atualização de status"
        },
        "InfractionReport": {
          "allOf": [
            {
              "$ref": "#/components/schemas/SummarizedInfractionReport"
            },
            {
              "description": "Notificação de infração que gerou a marcação de fraude."
            }
          ]
        }
      },
      "required": [
        "Id",
        "Status",
        "CreationTime",
        "LastModified"
      ]
    }
  ]
}
```
