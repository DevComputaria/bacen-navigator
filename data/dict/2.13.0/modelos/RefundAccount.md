# RefundAccount

Dados de conta para devolução. <br>
<span style="color:red">Obs.: Utilizado apenas no contexto de Recuperação de Valores.</span>

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /TaxIdNumber | Sim |  | {} |  |
| /Participant | Sim |  | {} |  |
| /Branch | Não |  | {"type": "string", "pattern": "^[0-9]{1,4}$"} | Agência, sem dígito verificador. |
| /AccountNumber | Sim |  | {"type": "string", "pattern": "^[A-Z0-9]{1,20}$"} | Número de conta, incluindo verificador. Se verificador for letra, substituir por 0. |
| /AccountType | Sim |  | {"enum": ["CACC", "TRAN", "SLRY", "SVGS", "OTHR"], "type": "string", "pattern": "^[A-Z]{4}$"} | Tipo de conta, conforme dicionário de domínio para a mensagem pacs.008 do SPI. |

## Esquema original

```json
{
  "type": "object",
  "description": "Dados de conta para devolução. <br>\n<span style=\"color:red\">Obs.: Utilizado apenas no contexto de Recuperação de Valores.</span>",
  "properties": {
    "TaxIdNumber": {
      "allOf": [
        {
          "$ref": "#/components/schemas/TaxIdNumber"
        },
        {
          "description": "CPF ou CNPJ do usuário titular da conta."
        }
      ]
    },
    "Participant": {
      "allOf": [
        {
          "$ref": "#/components/schemas/ISPB"
        },
        {
          "description": "Identificador SPB do provedor da conta."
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
    }
  },
  "required": [
    "TaxIdNumber",
    "Participant",
    "AccountNumber",
    "AccountType"
  ]
}
```
