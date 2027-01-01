# ExtendedFundsRecovery



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /FlowType | Não |  | {"type": "string", "enum": ["AUTOMATED"]} | &lt;span type="warning" class="sc-jtQUzJ jmDXKf"&gt; Deprecated &lt;/span&gt; |
| /RootTransactionId | Sim |  | {} |  |
| /SituationType | Sim |  | {} |  |
| /ReportDetails | Não |  | {"maxLength": 2000} | Detalhes que possam ajudar o PSP contraparte na análise. Obrigatório caso SituationType=OTHER |
| /ContactInformation | Sim |  | {"type": "object"} | Informações de contato do participante criador do registro. |
| /ContactInformation/Email | Sim |  | {} |  |
| /ContactInformation/Phone | Sim |  | {} |  |
| /Id | Não |  | {"type": "string", "format": "uuid"} |  |
| /Status | Não |  | {"type": "string", "enum": ["CREATED", "TRACKED", "AWAITING_ANALYSIS", "ANALYSED", "REFUNDING", "COMPLETED", "CANCELLED"]} |  |
| /ReporterParticipant | Não |  | {} |  |
| /CreationTime | Não |  | {"type": "string", "format": "date-time"} | Data-hora da criação da Recuperação de Valores. |
| /LastModified | Não |  | {"type": "string", "format": "date-time"} | Data-hora da última atualização de status. |

## Esquema original

```json
{
  "allOf": [
    {
      "$ref": "#/components/schemas/FundsRecovery"
    },
    {
      "type": "object",
      "xml": {
        "name": "FundsRecovery"
      },
      "properties": {
        "Id": {
          "type": "string",
          "format": "uuid"
        },
        "Status": {
          "$ref": "#/components/schemas/FundsRecoveryStatus"
        },
        "ReporterParticipant": {
          "allOf": [
            {
              "$ref": "#/components/schemas/ISPB"
            },
            {
              "description": "Identificador SPB do participante que criou a Recuperação de Valores."
            }
          ]
        },
        "CreationTime": {
          "type": "string",
          "format": "date-time",
          "description": "Data-hora da criação da Recuperação de Valores."
        },
        "LastModified": {
          "type": "string",
          "format": "date-time",
          "description": "Data-hora da última atualização de status."
        }
      }
    }
  ],
  "required": [
    "Id",
    "Status",
    "ReporterParticipant",
    "CreationTime",
    "LastModified"
  ]
}
```
