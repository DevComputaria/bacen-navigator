# BrazilianAccount

Dados de conta transacional no Brasil.

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Participant | Sim |  | {} |  |
| /Branch | Não |  | {"type": "string", "pattern": "^[0-9]{1,4}$"} | Agência, sem dígito verificador. |
| /AccountNumber | Sim |  | {"type": "string", "pattern": "^[A-Z0-9]{1,20}$"} | Número de conta, incluindo verificador. Se verificador for letra, substituir por 0. |
| /AccountType | Sim |  | {"enum": ["CACC", "TRAN", "SLRY", "SVGS", "OTHR"], "type": "string", "pattern": "^[A-Z]{4}$"} | Tipo de conta, conforme dicionário de domínio para a mensagem pacs.008 do SPI. |
| /OpeningDate | Sim |  | {"type": "string", "format": "date-time"} | Data de abertura da conta. Para o horário, caso não seja conhecido, convenciona-se o início do dia em BRT |

## Esquema original

```json
{
  "type": "object",
  "description": "Dados de conta transacional no Brasil.",
  "properties": {
    "Participant": {
      "allOf": [
        {
          "$ref": "#/components/schemas/ISPB"
        },
        {
          "description": "Identificador SPB do provedor da conta"
        }
      ]
    },
    "Branch": {
      "type": "string",
      "description": "Agência, sem dígito verificador.",
      "pattern": "^[0-9]{1,4}$",
      "example": "0001"
    },
    "AccountNumber": {
      "type": "string",
      "description": "Número de conta, incluindo verificador. Se verificador for letra, substituir por 0.",
      "pattern": "^[A-Z0-9]{1,20}$",
      "example": "0007654321"
    },
    "AccountType": {
      "$ref": "#/components/schemas/AccountType"
    },
    "OpeningDate": {
      "type": "string",
      "description": "Data de abertura da conta. Para o horário, caso não seja conhecido, convenciona-se o início do dia em BRT",
      "format": "date-time"
    }
  },
  "required": [
    "Participant",
    "AccountNumber",
    "AccountType",
    "OpeningDate"
  ]
}
```
