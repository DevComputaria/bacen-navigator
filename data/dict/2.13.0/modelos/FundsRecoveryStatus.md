# FundsRecoveryStatus



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |

## Esquema original

```json
{
  "type": "string",
  "enum": [
    "CREATED",
    "TRACKED",
    "AWAITING_ANALYSIS",
    "ANALYSED",
    "REFUNDING",
    "COMPLETED",
    "CANCELLED"
  ]
}
```
