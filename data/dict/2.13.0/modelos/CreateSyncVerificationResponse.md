# CreateSyncVerificationResponse



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /SyncVerification | Sim |  | {} |  |
| /SyncVerification/Participant | Sim |  | {} |  |
| /SyncVerification/KeyType | Sim |  | {"type": "string", "enum": ["CPF", "CNPJ", "PHONE", "EMAIL", "EVP"]} | Tipo de chave. _Novos tipos podem surgir_. |
| /SyncVerification/ParticipantSyncVerifier | Sim |  | {} |  |
| /SyncVerification/Id | Sim |  | {"type": "integer"} |  |
| /SyncVerification/Result | Sim |  | {"type": "string", "enum": ["OK", "NOK"]} |  |
| /ResponseTime | Não |  | {"type": "string", "format": "date-time"} |  |
| /CorrelationId | Não |  | {"type": "string", "pattern": "^[0-9a-fA-F]{32}$"} | Identificador de correlação para suporte operacional |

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
    "SyncVerification": {
      "$ref": "#/components/schemas/ExtendedSyncVerification"
    },
    "ResponseTime": {
      "type": "string",
      "format": "date-time"
    },
    "CorrelationId": {
      "$ref": "#/components/schemas/CorrelationId"
    }
  },
  "required": [
    "SyncVerification"
  ]
}
```
