# UpdateFundsRecoveryResponse



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ResponseTime | Sim |  | {"type": "string", "format": "date-time"} |  |
| /CorrelationId | Sim |  | {"type": "string", "pattern": "^[0-9a-fA-F]{32}$"} | Identificador de correlação para suporte operacional |
| /FundsRecovery | Sim |  | {} |  |
| /FundsRecovery/FlowType | Não |  | {"type": "string", "enum": ["AUTOMATED"]} | &lt;span type="warning" class="sc-jtQUzJ jmDXKf"&gt; Deprecated &lt;/span&gt; |
| /FundsRecovery/RootTransactionId | Sim |  | {} |  |
| /FundsRecovery/SituationType | Sim |  | {} |  |
| /FundsRecovery/ReportDetails | Não |  | {"maxLength": 2000} | Detalhes que possam ajudar o PSP contraparte na análise. Obrigatório caso SituationType=OTHER |
| /FundsRecovery/ContactInformation | Sim |  | {"type": "object"} | Informações de contato do participante criador do registro. |
| /FundsRecovery/ContactInformation/Email | Sim |  | {} |  |
| /FundsRecovery/ContactInformation/Phone | Sim |  | {} |  |
| /FundsRecovery/Id | Não |  | {"type": "string", "format": "uuid"} |  |
| /FundsRecovery/Status | Não |  | {"type": "string", "enum": ["CREATED", "TRACKED", "AWAITING_ANALYSIS", "ANALYSED", "REFUNDING", "COMPLETED", "CANCELLED"]} |  |
| /FundsRecovery/ReporterParticipant | Não |  | {} |  |
| /FundsRecovery/CreationTime | Não |  | {"type": "string", "format": "date-time"} | Data-hora da criação da Recuperação de Valores. |
| /FundsRecovery/LastModified | Não |  | {"type": "string", "format": "date-time"} | Data-hora da última atualização de status. |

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
    "ResponseTime": {
      "type": "string",
      "format": "date-time"
    },
    "CorrelationId": {
      "$ref": "#/components/schemas/CorrelationId"
    },
    "FundsRecovery": {
      "$ref": "#/components/schemas/ExtendedFundsRecovery"
    }
  },
  "required": [
    "ResponseTime",
    "CorrelationId",
    "FundsRecovery"
  ]
}
```
