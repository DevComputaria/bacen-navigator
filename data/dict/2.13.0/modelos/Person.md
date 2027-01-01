# Person

Dados de pessoa física ou jurídica

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Type | Sim | oneOf NATURAL_PERSON | {"type": "string"} | Tipo de pessoa |
| /TaxIdNumber | Sim | oneOf NATURAL_PERSON | {"type": "string", "pattern": "^[0-9]{11}$"} | CPF - Cadastro de Pessoa Física |
| /Name | Sim | oneOf NATURAL_PERSON | {"type": "string", "maxLength": 150, "pattern": "^([A-Za-zÀ-ÖØ-öø-ÿ' -]+)$"} | Nome completo |
| /Type | Sim | oneOf LEGAL_PERSON | {"type": "string"} | Tipo de pessoa |
| /TaxIdNumber | Sim | oneOf LEGAL_PERSON | {"type": "string", "pattern": "^[A-Z0-9]{12}[0-9]{2}$"} | CNPJ - Cadastro Nacional de Pessoa Jurídica |
| /Name | Sim | oneOf LEGAL_PERSON | {"type": "string", "maxLength": 150, "pattern": "^[\\u0020-\\u007E\\u00A1-\\u00FF]+$"} | Razão social. |
| /TradeName | Não | oneOf LEGAL_PERSON | {"type": "string", "maxLength": 100, "pattern": "^(?!\\*+$)[\\u0020-\\u007E\\u00A1-\\u00FF]+$"} | Nome fantasia. |

## Esquema original

```json
{
  "type": "object",
  "description": "Dados de pessoa física ou jurídica",
  "oneOf": [
    {
      "type": "object",
      "title": "NATURAL_PERSON",
      "properties": {
        "Type": {
          "description": "Tipo de pessoa",
          "type": "string",
          "example": "NATURAL_PERSON"
        },
        "TaxIdNumber": {
          "type": "string",
          "description": "CPF - Cadastro de Pessoa Física",
          "pattern": "^[0-9]{11}$",
          "example": "11122233300"
        },
        "Name": {
          "type": "string",
          "description": "Nome completo",
          "example": "João Silva",
          "maxLength": 150,
          "pattern": "^([A-Za-zÀ-ÖØ-öø-ÿ' -]+)$"
        }
      },
      "required": [
        "Type",
        "TaxIdNumber",
        "Name"
      ]
    },
    {
      "type": "object",
      "title": "LEGAL_PERSON",
      "properties": {
        "Type": {
          "description": "Tipo de pessoa",
          "type": "string",
          "example": "LEGAL_PERSON"
        },
        "TaxIdNumber": {
          "type": "string",
          "description": "CNPJ - Cadastro Nacional de Pessoa Jurídica",
          "example": "11222333000150",
          "pattern": "^[A-Z0-9]{12}[0-9]{2}$"
        },
        "Name": {
          "type": "string",
          "description": "Razão social.",
          "maxLength": 150,
          "example": "Padaria Tres Irmãos Ltda",
          "pattern": "^[\\u0020-\\u007E\\u00A1-\\u00FF]+$"
        },
        "TradeName": {
          "type": "string",
          "description": "Nome fantasia.",
          "maxLength": 100,
          "example": "Padaria 3 Irmãos",
          "pattern": "^(?!\\*+$)[\\u0020-\\u007E\\u00A1-\\u00FF]+$"
        }
      },
      "required": [
        "Type",
        "TaxIdNumber",
        "Name"
      ]
    }
  ]
}
```
