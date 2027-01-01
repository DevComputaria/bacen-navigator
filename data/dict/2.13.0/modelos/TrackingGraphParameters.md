# TrackingGraphParameters



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /MinTransactionAmount | Não |  | {"type": "number", "format": "currency"} | Valor mínimo da transação para ser incluída no grafo. |
| /MaxTransactions | Não |  | {"type": "integer"} | Número máximo de transações a serem incluídas no grafo. |
| /HopWindow | Não |  | {"type": "string", "format": "duration"} | Janela de tempo entre transação que entra em uma conta e transação que sai. (Padrão ISO 8601) |
| /MaxHops | Não |  | {"type": "integer"} | Profundidade máxima do grafo. |

## Esquema original

```json
{
  "type": "object",
  "properties": {
    "MinTransactionAmount": {
      "type": "number",
      "format": "currency",
      "description": "Valor mínimo da transação para ser incluída no grafo."
    },
    "MaxTransactions": {
      "type": "integer",
      "description": "Número máximo de transações a serem incluídas no grafo."
    },
    "HopWindow": {
      "type": "string",
      "description": "Janela de tempo entre transação que entra em uma conta e transação que sai. (Padrão ISO 8601)",
      "format": "duration"
    },
    "MaxHops": {
      "type": "integer",
      "description": "Profundidade máxima do grafo."
    }
  }
}
```
