# CreateFundsRecoveryRequest



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /Participant | Sim |  | {} |  |
| /FundsRecovery | Sim |  | {"type": "object"} | Recuperação de Valores |
| /FundsRecovery/FlowType | Não |  | {"type": "string", "enum": ["AUTOMATED"]} | &lt;span type="warning" class="sc-jtQUzJ jmDXKf"&gt; Deprecated &lt;/span&gt; |
| /FundsRecovery/RootTransactionId | Sim |  | {} |  |
| /FundsRecovery/SituationType | Sim |  | {} |  |
| /FundsRecovery/ReportDetails | Não |  | {"maxLength": 2000} | Detalhes que possam ajudar o PSP contraparte na análise. Obrigatório caso SituationType=OTHER |
| /FundsRecovery/ContactInformation | Sim |  | {"type": "object"} | Informações de contato do participante criador do registro. |
| /FundsRecovery/ContactInformation/Email | Sim |  | {} |  |
| /FundsRecovery/ContactInformation/Phone | Sim |  | {} |  |
| /TrackingGraphParameters | Não |  | {} |  |
| /TrackingGraphParameters/MinTransactionAmount | Não |  | {"type": "number", "format": "currency"} | Valor mínimo da transação para ser incluída no grafo. |
| /TrackingGraphParameters/MaxTransactions | Não |  | {"type": "integer"} | Número máximo de transações a serem incluídas no grafo. |
| /TrackingGraphParameters/HopWindow | Não |  | {"type": "string", "format": "duration"} | Janela de tempo entre transação que entra em uma conta e transação que sai. (Padrão ISO 8601) |
| /TrackingGraphParameters/MaxHops | Não |  | {"type": "integer"} | Profundidade máxima do grafo. |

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
          "description": "Identificador SPB do participante que está criando a Recuperação de Valores."
        }
      ]
    },
    "FundsRecovery": {
      "$ref": "#/components/schemas/FundsRecovery"
    },
    "TrackingGraphParameters": {
      "allOf": [
        {
          "$ref": "#/components/schemas/TrackingGraphParameters"
        },
        {
          "description": "Parâmetros de geração do Grafo de Rastreamento. Não deve ser preenchido caso FlowType=INTERACTIVE."
        }
      ]
    }
  },
  "required": [
    "Participant",
    "FundsRecovery"
  ]
}
```
