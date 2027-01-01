# SyncVerification



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Participant | Sim |  | {} |  |
| /KeyType | Sim |  | {"type": "string", "enum": ["CPF", "CNPJ", "PHONE", "EMAIL", "EVP"]} | Tipo de chave. _Novos tipos podem surgir_. |
| /ParticipantSyncVerifier | Sim |  | {} |  |

## Esquema original

```json
{
  "type": "object",
  "properties": {
    "Participant": {
      "allOf": [
        {
          "$ref": "#/components/schemas/ISPB"
        },
        {
          "description": "Identificador SPB do participante custodiante das chaves"
        }
      ]
    },
    "KeyType": {
      "$ref": "#/components/schemas/KeyType"
    },
    "ParticipantSyncVerifier": {
      "allOf": [
        {
          "$ref": "#/components/schemas/SyncVerifier"
        },
        {
          "description": "Verificador de sincronismo calculado pelo participante"
        }
      ]
    }
  },
  "required": [
    "Participant",
    "KeyType",
    "ParticipantSyncVerifier"
  ]
}
```
