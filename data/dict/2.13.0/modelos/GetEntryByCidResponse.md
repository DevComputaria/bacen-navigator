# GetEntryByCidResponse



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ResponseTime | Sim |  | {"type": "string", "format": "date-time"} |  |
| /CorrelationId | Sim |  | {"type": "string", "pattern": "^[0-9a-fA-F]{32}$"} | Identificador de correlação para suporte operacional |
| /Cid | Sim |  | {"type": "string", "pattern": "^[0-9a-fA-F]{64}$"} | Identificador de conteúdo |
| /Entry | Sim |  | {} |  |
| /Entry/Key | Não |  | {"type": "string", "maxLength": 77} |  |
| /Entry/KeyType | Sim |  | {"type": "string", "enum": ["CPF", "CNPJ", "PHONE", "EMAIL", "EVP"]} | Tipo de chave. _Novos tipos podem surgir_. |
| /Entry/Account | Sim |  | {"type": "object"} | Dados de conta transacional no Brasil. |
| /Entry/Account/Participant | Sim |  | {} |  |
| /Entry/Account/Branch | Não |  | {"type": "string", "pattern": "^[0-9]{1,4}$"} | Agência, sem dígito verificador. |
| /Entry/Account/AccountNumber | Sim |  | {"type": "string", "pattern": "^[A-Z0-9]{1,20}$"} | Número de conta, incluindo verificador. Se verificador for letra, substituir por 0. |
| /Entry/Account/AccountType | Sim |  | {"enum": ["CACC", "TRAN", "SLRY", "SVGS", "OTHR"], "type": "string", "pattern": "^[A-Z]{4}$"} | Tipo de conta, conforme dicionário de domínio para a mensagem pacs.008 do SPI. |
| /Entry/Account/OpeningDate | Sim |  | {"type": "string", "format": "date-time"} | Data de abertura da conta. Para o horário, caso não seja conhecido, convenciona-se o início do dia em BRT |
| /Entry/Owner | Sim |  | {"type": "object"} | Dados de pessoa física ou jurídica |
| /Entry/Owner/Type | Sim | oneOf NATURAL_PERSON | {"type": "string"} | Tipo de pessoa |
| /Entry/Owner/TaxIdNumber | Sim | oneOf NATURAL_PERSON | {"type": "string", "pattern": "^[0-9]{11}$"} | CPF - Cadastro de Pessoa Física |
| /Entry/Owner/Name | Sim | oneOf NATURAL_PERSON | {"type": "string", "maxLength": 150, "pattern": "^([A-Za-zÀ-ÖØ-öø-ÿ' -]+)$"} | Nome completo |
| /Entry/Owner/Type | Sim | oneOf LEGAL_PERSON | {"type": "string"} | Tipo de pessoa |
| /Entry/Owner/TaxIdNumber | Sim | oneOf LEGAL_PERSON | {"type": "string", "pattern": "^[A-Z0-9]{12}[0-9]{2}$"} | CNPJ - Cadastro Nacional de Pessoa Jurídica |
| /Entry/Owner/Name | Sim | oneOf LEGAL_PERSON | {"type": "string", "maxLength": 150, "pattern": "^[\\u0020-\\u007E\\u00A1-\\u00FF]+$"} | Razão social. |
| /Entry/Owner/TradeName | Não | oneOf LEGAL_PERSON | {"type": "string", "maxLength": 100, "pattern": "^(?!\\*+$)[\\u0020-\\u007E\\u00A1-\\u00FF]+$"} | Nome fantasia. |
| /Entry/CreationDate | Sim |  | {"type": "string", "format": "date-time"} | Data de criação do vínculo. |
| /Entry/KeyOwnershipDate | Sim |  | {"type": "string", "format": "date-time"} | Data a partir da qual o dono tem posse ininterrupta da chave de endereçamento.<br>Posse da chave aqui é definida pela existência de um vínculo associando a chave ao dono,<br>possivelmente com contas distintas. |
| /Entry/OpenClaimCreationDate | Não |  | {"type": "string", "format": "date-time"} | Caso a chave esteja, no momento, em processo de reivindicação de posse ou portabilidade,<br>este campo informa quando o processo começou. |
| /RequestId | Sim |  | {} |  |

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
    "ResponseTime": {
      "type": "string",
      "format": "date-time"
    },
    "CorrelationId": {
      "$ref": "#/components/schemas/CorrelationId"
    },
    "Cid": {
      "$ref": "#/components/schemas/Cid"
    },
    "Entry": {
      "$ref": "#/components/schemas/ExtendedEntry"
    },
    "RequestId": {
      "allOf": [
        {
          "$ref": "#/components/schemas/RequestId"
        },
        {
          "description": "RequestId utilizado na criação do vínculo"
        }
      ]
    }
  },
  "required": [
    "ResponseTime",
    "CorrelationId",
    "Cid",
    "Entry",
    "RequestId"
  ]
}
```
