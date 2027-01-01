# TrackingGraph

Grafo de Rastreamento

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /FundsRecoveryId | Sim |  | {"type": "string", "format": "uuid"} |  |
| /RootTransactionId | Sim |  | {} |  |
| /CreationTime | Sim |  | {"type": "string", "format": "date-time"} | Data-hora da criação do Grafo de Rastreamento. |
| /Parameters | Sim |  | {"type": "object"} |  |
| /Parameters/MinTransactionAmount | Não |  | {"type": "number", "format": "currency"} | Valor mínimo da transação para ser incluída no grafo. |
| /Parameters/MaxTransactions | Não |  | {"type": "integer"} | Número máximo de transações a serem incluídas no grafo. |
| /Parameters/HopWindow | Não |  | {"type": "string", "format": "duration"} | Janela de tempo entre transação que entra em uma conta e transação que sai. (Padrão ISO 8601) |
| /Parameters/MaxHops | Não |  | {"type": "integer"} | Profundidade máxima do grafo. |
| /Persons | Não |  | {"type": "array"} |  |
| /Persons[]/Id | Sim | oneOf NATURAL_PERSON | {"type": "integer"} | Pseudo identificador. |
| /Persons[]/Type | Sim | oneOf NATURAL_PERSON | {"type": "string", "default": "NATURAL_PERSON"} |  |
| /Persons[]/Id | Sim | oneOf LEGAL_PERSON | {"type": "integer"} | Pseudo identificador. |
| /Persons[]/Type | Sim | oneOf LEGAL_PERSON | {"type": "string", "default": "LEGAL_PERSON"} |  |
| /Persons[]/EntityCreationDate | Não | oneOf LEGAL_PERSON | {"type": "string", "format": "date-time"} | Data de criação da entidade jurídica. |
| /Accounts | Não |  | {"type": "array"} |  |
| /Accounts[]/Id | Sim |  | {"type": "integer"} |  |
| /Accounts[]/OwnerId | Sim |  | {"type": "integer"} |  |
| /Accounts[]/Participant | Sim |  | {} |  |
| /Accounts[]/OpeningDate | Não |  | {"type": "string", "format": "date-time"} | Data de abertura da conta. Para o horário, caso não seja conhecido, convenciona-se o início do dia em BRT |
| /Transactions | Não |  | {"type": "array"} |  |
| /Transactions[]/Id | Sim |  | {} |  |
| /Transactions[]/DebtorAccountId | Sim |  | {"type": "integer"} |  |
| /Transactions[]/CreditorAccountId | Sim |  | {"type": "integer"} |  |
| /Transactions[]/Amount | Sim |  | {"type": "number", "format": "currency"} | Valor da transação. |
| /Transactions[]/RefundableAmount | Sim |  | {"type": "number", "format": "currency"} | Valor disponível para devolução da transação. |
| /Transactions[]/SettlementTime | Sim |  | {"type": "string", "format": "date-time"} | Data-hora de liquidação da transação. |
| /Transactions[]/TransactionDepth | Não |  | {"type": "integer"} | Profundidade da transação no grafo de rastreamento. A transação raiz, por definição, tem profundidade 1. |

## Esquema original

```json
{
  "type": "object",
  "description": "Grafo de Rastreamento",
  "properties": {
    "FundsRecoveryId": {
      "type": "string",
      "format": "uuid"
    },
    "RootTransactionId": {
      "allOf": [
        {
          "$ref": "#/components/schemas/TransactionId"
        },
        {
          "description": "Transação raiz reportada"
        }
      ]
    },
    "CreationTime": {
      "type": "string",
      "format": "date-time",
      "description": "Data-hora da criação do Grafo de Rastreamento."
    },
    "Parameters": {
      "$ref": "#/components/schemas/TrackingGraphParameters"
    },
    "Persons": {
      "type": "array",
      "items": {
        "$ref": "#/components/schemas/TrackingGraphPerson"
      }
    },
    "Accounts": {
      "type": "array",
      "items": {
        "$ref": "#/components/schemas/TrackingGraphAccount"
      }
    },
    "Transactions": {
      "type": "array",
      "items": {
        "$ref": "#/components/schemas/TrackingGraphTransaction"
      }
    }
  },
  "required": [
    "FundsRecoveryId",
    "RootTransactionId",
    "CreationTime",
    "Parameters"
  ]
}
```
