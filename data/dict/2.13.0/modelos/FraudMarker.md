# FraudMarker

Marcação de fraude transacional.

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /TaxIdNumber | Sim |  | {} |  |
| /Key | Não |  | {} |  |
| /FraudType | Sim |  | {} |  |

## Esquema original

```json
{
  "type": "object",
  "description": "Marcação de fraude transacional.",
  "properties": {
    "TaxIdNumber": {
      "allOf": [
        {
          "$ref": "#/components/schemas/TaxIdNumber"
        },
        {
          "description": "CPF ou CNPJ do usuário ao qual será associada a marcação de fraude."
        }
      ]
    },
    "Key": {
      "allOf": [
        {
          "$ref": "#/components/schemas/Key"
        },
        {
          "description": "Chave ao qual será associada a marcação de fraude. Deve ser informada, caso seja conhecida."
        }
      ]
    },
    "FraudType": {
      "allOf": [
        {
          "$ref": "#/components/schemas/FraudType"
        },
        {
          "description": "Tipo de fraude. Para marcações de fraude vindas de notificações de infração fechadas na api v1, constará o valor `UNKNOWN`."
        }
      ]
    }
  },
  "required": [
    "TaxIdNumber",
    "FraudType"
  ]
}
```
