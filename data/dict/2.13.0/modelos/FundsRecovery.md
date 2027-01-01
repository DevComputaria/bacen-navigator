# FundsRecovery

Recuperação de Valores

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

## Esquema original

```json
{
  "type": "object",
  "description": "Recuperação de Valores",
  "properties": {
    "FlowType": {
      "$ref": "#/components/schemas/FundsRecoveryFlowType"
    },
    "RootTransactionId": {
      "allOf": [
        {
          "$ref": "#/components/schemas/TransactionId"
        },
        {
          "description": "Transação Raiz, reportada como fraudulenta."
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
    "ReportDetails": {
      "description": "Detalhes que possam ajudar o PSP contraparte na análise. Obrigatório caso SituationType=OTHER",
      "maxLength": 2000
    },
    "ContactInformation": {
      "$ref": "#/components/schemas/ContactInformation"
    }
  },
  "required": [
    "RootTransactionId",
    "SituationType",
    "ContactInformation"
  ]
}
```
