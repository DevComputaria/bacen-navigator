# CreateTrackingGraphRequest



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /Participant | Sim |  | {} |  |
| /FundsRecoveryId | Sim |  | {"type": "string", "format": "uuid"} | Identificador da recuperação de valores. |
| /TrackingGraphParameters | Não |  | {"type": "object"} |  |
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
          "description": "Identificador SPB do participante que está solicitando a geração do Grafo de Rastreamento."
        }
      ]
    },
    "FundsRecoveryId": {
      "type": "string",
      "format": "uuid",
      "description": "Identificador da recuperação de valores."
    },
    "TrackingGraphParameters": {
      "$ref": "#/components/schemas/TrackingGraphParameters"
    }
  },
  "required": [
    "Participant",
    "FundsRecoveryId"
  ]
}
```
