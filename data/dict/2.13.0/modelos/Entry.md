# Entry

Vínculo entre uma chave de endereçamento, conta transacional e seu dono.

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Key | Não |  | {"type": "string", "maxLength": 77} |  |
| /KeyType | Sim |  | {"type": "string", "enum": ["CPF", "CNPJ", "PHONE", "EMAIL", "EVP"]} | Tipo de chave. _Novos tipos podem surgir_. |
| /Account | Sim |  | {"type": "object"} | Dados de conta transacional no Brasil. |
| /Account/Participant | Sim |  | {} |  |
| /Account/Branch | Não |  | {"type": "string", "pattern": "^[0-9]{1,4}$"} | Agência, sem dígito verificador. |
| /Account/AccountNumber | Sim |  | {"type": "string", "pattern": "^[A-Z0-9]{1,20}$"} | Número de conta, incluindo verificador. Se verificador for letra, substituir por 0. |
| /Account/AccountType | Sim |  | {"enum": ["CACC", "TRAN", "SLRY", "SVGS", "OTHR"], "type": "string", "pattern": "^[A-Z]{4}$"} | Tipo de conta, conforme dicionário de domínio para a mensagem pacs.008 do SPI. |
| /Account/OpeningDate | Sim |  | {"type": "string", "format": "date-time"} | Data de abertura da conta. Para o horário, caso não seja conhecido, convenciona-se o início do dia em BRT |
| /Owner | Sim |  | {"type": "object"} | Dados de pessoa física ou jurídica |
| /Owner/Type | Sim | oneOf NATURAL_PERSON | {"type": "string"} | Tipo de pessoa |
| /Owner/TaxIdNumber | Sim | oneOf NATURAL_PERSON | {"type": "string", "pattern": "^[0-9]{11}$"} | CPF - Cadastro de Pessoa Física |
| /Owner/Name | Sim | oneOf NATURAL_PERSON | {"type": "string", "maxLength": 150, "pattern": "^([A-Za-zÀ-ÖØ-öø-ÿ' -]+)$"} | Nome completo |
| /Owner/Type | Sim | oneOf LEGAL_PERSON | {"type": "string"} | Tipo de pessoa |
| /Owner/TaxIdNumber | Sim | oneOf LEGAL_PERSON | {"type": "string", "pattern": "^[A-Z0-9]{12}[0-9]{2}$"} | CNPJ - Cadastro Nacional de Pessoa Jurídica |
| /Owner/Name | Sim | oneOf LEGAL_PERSON | {"type": "string", "maxLength": 150, "pattern": "^[\\u0020-\\u007E\\u00A1-\\u00FF]+$"} | Razão social. |
| /Owner/TradeName | Não | oneOf LEGAL_PERSON | {"type": "string", "maxLength": 100, "pattern": "^(?!\\*+$)[\\u0020-\\u007E\\u00A1-\\u00FF]+$"} | Nome fantasia. |

## Esquema original

```json
{
  "type": "object",
  "description": "Vínculo entre uma chave de endereçamento, conta transacional e seu dono.",
  "properties": {
    "Key": {
      "$ref": "#/components/schemas/Key"
    },
    "KeyType": {
      "$ref": "#/components/schemas/KeyType"
    },
    "Account": {
      "$ref": "#/components/schemas/BrazilianAccount"
    },
    "Owner": {
      "$ref": "#/components/schemas/Person"
    }
  },
  "required": [
    "KeyType",
    "Account",
    "Owner"
  ]
}
```
