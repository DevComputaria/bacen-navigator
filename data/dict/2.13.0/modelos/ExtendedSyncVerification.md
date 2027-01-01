# ExtendedSyncVerification



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Participant | Sim |  | {} |  |
| /KeyType | Sim |  | {"type": "string", "enum": ["CPF", "CNPJ", "PHONE", "EMAIL", "EVP"]} | Tipo de chave. _Novos tipos podem surgir_. |
| /ParticipantSyncVerifier | Sim |  | {} |  |
| /Id | Sim |  | {"type": "integer"} |  |
| /Result | Sim |  | {"type": "string", "enum": ["OK", "NOK"]} |  |

## Esquema original

```json
{
  "allOf": [
    {
      "$ref": "#/components/schemas/SyncVerification"
    },
    {
      "type": "object",
      "xml": {
        "name": "SyncVerification"
      },
      "properties": {
        "Id": {
          "type": "integer"
        },
        "Result": {
          "$ref": "#/components/schemas/SyncVerificationResult"
        }
      },
      "required": [
        "Id",
        "Result"
      ]
    }
  ]
}
```
