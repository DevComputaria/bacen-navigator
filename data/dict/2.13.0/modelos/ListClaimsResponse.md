# ListClaimsResponse



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ResponseTime | Sim |  | {"type": "string", "format": "date-time"} |  |
| /CorrelationId | Sim |  | {"type": "string", "pattern": "^[0-9a-fA-F]{32}$"} | Identificador de correlação para suporte operacional |
| /HasMoreElements | Sim |  | {"type": "boolean"} | Existem mais elementos para iterar |
| /Claims | Não |  | {"type": "array"} |  |
| /Claims[]/Type | Sim |  | {"type": "string", "enum": ["OWNERSHIP", "PORTABILITY"]} | Tipo de reivindicação |
| /Claims[]/Key | Sim |  | {"type": "string", "maxLength": 77} |  |
| /Claims[]/KeyType | Sim |  | {} |  |
| /Claims[]/ClaimerAccount | Sim |  | {"type": "object"} | Dados de conta transacional no Brasil. |
| /Claims[]/ClaimerAccount/Participant | Sim |  | {} |  |
| /Claims[]/ClaimerAccount/Branch | Não |  | {"type": "string", "pattern": "^[0-9]{1,4}$"} | Agência, sem dígito verificador. |
| /Claims[]/ClaimerAccount/AccountNumber | Sim |  | {"type": "string", "pattern": "^[A-Z0-9]{1,20}$"} | Número de conta, incluindo verificador. Se verificador for letra, substituir por 0. |
| /Claims[]/ClaimerAccount/AccountType | Sim |  | {"enum": ["CACC", "TRAN", "SLRY", "SVGS", "OTHR"], "type": "string", "pattern": "^[A-Z]{4}$"} | Tipo de conta, conforme dicionário de domínio para a mensagem pacs.008 do SPI. |
| /Claims[]/ClaimerAccount/OpeningDate | Sim |  | {"type": "string", "format": "date-time"} | Data de abertura da conta. Para o horário, caso não seja conhecido, convenciona-se o início do dia em BRT |
| /Claims[]/Claimer | Sim |  | {"type": "object"} | Dados de pessoa física ou jurídica |
| /Claims[]/Claimer/Type | Sim | oneOf NATURAL_PERSON | {"type": "string"} | Tipo de pessoa |
| /Claims[]/Claimer/TaxIdNumber | Sim | oneOf NATURAL_PERSON | {"type": "string", "pattern": "^[0-9]{11}$"} | CPF - Cadastro de Pessoa Física |
| /Claims[]/Claimer/Name | Sim | oneOf NATURAL_PERSON | {"type": "string", "maxLength": 150, "pattern": "^([A-Za-zÀ-ÖØ-öø-ÿ' -]+)$"} | Nome completo |
| /Claims[]/Claimer/Type | Sim | oneOf LEGAL_PERSON | {"type": "string"} | Tipo de pessoa |
| /Claims[]/Claimer/TaxIdNumber | Sim | oneOf LEGAL_PERSON | {"type": "string", "pattern": "^[A-Z0-9]{12}[0-9]{2}$"} | CNPJ - Cadastro Nacional de Pessoa Jurídica |
| /Claims[]/Claimer/Name | Sim | oneOf LEGAL_PERSON | {"type": "string", "maxLength": 150, "pattern": "^[\\u0020-\\u007E\\u00A1-\\u00FF]+$"} | Razão social. |
| /Claims[]/Claimer/TradeName | Não | oneOf LEGAL_PERSON | {"type": "string", "maxLength": 100, "pattern": "^(?!\\*+$)[\\u0020-\\u007E\\u00A1-\\u00FF]+$"} | Nome fantasia. |
| /Claims[]/DonorParticipant | Sim |  | {} |  |
| /Claims[]/Id | Sim |  | {"type": "string", "format": "uuid"} |  |
| /Claims[]/Status | Sim |  | {"type": "string", "enum": ["OPEN", "WAITING_RESOLUTION", "CONFIRMED", "CANCELLED", "COMPLETED"]} |  |
| /Claims[]/ResolutionPeriodEnd | Sim |  | {"type": "string", "format": "date-time"} | Data-hora quando termina o período de resolução. |
| /Claims[]/CompletionPeriodEnd | Não |  | {"type": "string", "format": "date-time"} | Data-hora quando termina o período de encerramento. Apenas para reivindicação de posse. |
| /Claims[]/LastModified | Sim |  | {"type": "string", "format": "date-time"} | Data-hora da última modificação do status da reivindicação |
| /Claims[]/ConfirmReason | Não |  | {} |  |
| /Claims[]/CancelReason | Não |  | {} |  |
| /Claims[]/CancelledBy | Não |  | {"type": "string", "enum": ["DONOR", "CLAIMER"]} | Participante que realizou o cancelamento (caso tenha sido cancelada) |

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
    "HasMoreElements": {
      "type": "boolean",
      "description": "Existem mais elementos para iterar"
    },
    "Claims": {
      "type": "array",
      "items": {
        "$ref": "#/components/schemas/ExtendedClaim"
      }
    }
  },
  "required": [
    "ResponseTime",
    "CorrelationId",
    "HasMoreElements"
  ]
}
```
