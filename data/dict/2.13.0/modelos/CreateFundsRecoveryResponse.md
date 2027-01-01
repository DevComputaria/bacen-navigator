# CreateFundsRecoveryResponse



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
| /TrackingGraph | Não |  | {"type": "object"} | Grafo de Rastreamento |
| /TrackingGraph/FundsRecoveryId | Sim |  | {"type": "string", "format": "uuid"} |  |
| /TrackingGraph/RootTransactionId | Sim |  | {} |  |
| /TrackingGraph/CreationTime | Sim |  | {"type": "string", "format": "date-time"} | Data-hora da criação do Grafo de Rastreamento. |
| /TrackingGraph/Parameters | Sim |  | {"type": "object"} |  |
| /TrackingGraph/Parameters/MinTransactionAmount | Não |  | {"type": "number", "format": "currency"} | Valor mínimo da transação para ser incluída no grafo. |
| /TrackingGraph/Parameters/MaxTransactions | Não |  | {"type": "integer"} | Número máximo de transações a serem incluídas no grafo. |
| /TrackingGraph/Parameters/HopWindow | Não |  | {"type": "string", "format": "duration"} | Janela de tempo entre transação que entra em uma conta e transação que sai. (Padrão ISO 8601) |
| /TrackingGraph/Parameters/MaxHops | Não |  | {"type": "integer"} | Profundidade máxima do grafo. |
| /TrackingGraph/Persons | Não |  | {"type": "array"} |  |
| /TrackingGraph/Persons[]/Id | Sim | oneOf NATURAL_PERSON | {"type": "integer"} | Pseudo identificador. |
| /TrackingGraph/Persons[]/Type | Sim | oneOf NATURAL_PERSON | {"type": "string", "default": "NATURAL_PERSON"} |  |
| /TrackingGraph/Persons[]/Id | Sim | oneOf LEGAL_PERSON | {"type": "integer"} | Pseudo identificador. |
| /TrackingGraph/Persons[]/Type | Sim | oneOf LEGAL_PERSON | {"type": "string", "default": "LEGAL_PERSON"} |  |
| /TrackingGraph/Persons[]/EntityCreationDate | Não | oneOf LEGAL_PERSON | {"type": "string", "format": "date-time"} | Data de criação da entidade jurídica. |
| /TrackingGraph/Accounts | Não |  | {"type": "array"} |  |
| /TrackingGraph/Accounts[]/Id | Sim |  | {"type": "integer"} |  |
| /TrackingGraph/Accounts[]/OwnerId | Sim |  | {"type": "integer"} |  |
| /TrackingGraph/Accounts[]/Participant | Sim |  | {} |  |
| /TrackingGraph/Accounts[]/OpeningDate | Não |  | {"type": "string", "format": "date-time"} | Data de abertura da conta. Para o horário, caso não seja conhecido, convenciona-se o início do dia em BRT |
| /TrackingGraph/Transactions | Não |  | {"type": "array"} |  |
| /TrackingGraph/Transactions[]/Id | Sim |  | {} |  |
| /TrackingGraph/Transactions[]/DebtorAccountId | Sim |  | {"type": "integer"} |  |
| /TrackingGraph/Transactions[]/CreditorAccountId | Sim |  | {"type": "integer"} |  |
| /TrackingGraph/Transactions[]/Amount | Sim |  | {"type": "number", "format": "currency"} | Valor da transação. |
| /TrackingGraph/Transactions[]/RefundableAmount | Sim |  | {"type": "number", "format": "currency"} | Valor disponível para devolução da transação. |
| /TrackingGraph/Transactions[]/SettlementTime | Sim |  | {"type": "string", "format": "date-time"} | Data-hora de liquidação da transação. |
| /TrackingGraph/Transactions[]/TransactionDepth | Não |  | {"type": "integer"} | Profundidade da transação no grafo de rastreamento. A transação raiz, por definição, tem profundidade 1. |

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
    },
    "TrackingGraph": {
      "$ref": "#/components/schemas/TrackingGraph"
    }
  },
  "required": [
    "ResponseTime",
    "CorrelationId",
    "FundsRecovery"
  ]
}
```
