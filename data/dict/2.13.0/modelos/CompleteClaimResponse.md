# CompleteClaimResponse



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ResponseTime | Sim |  | {"type": "string", "format": "date-time"} |  |
| /CorrelationId | Sim |  | {"type": "string", "pattern": "^[0-9a-fA-F]{32}$"} | Identificador de correlação para suporte operacional |
| /Claim | Sim |  | {} |  |
| /Claim/Type | Sim |  | {"type": "string", "enum": ["OWNERSHIP", "PORTABILITY"]} | Tipo de reivindicação |
| /Claim/Key | Sim |  | {"type": "string", "maxLength": 77} |  |
| /Claim/KeyType | Sim |  | {} |  |
| /Claim/ClaimerAccount | Sim |  | {"type": "object"} | Dados de conta transacional no Brasil. |
| /Claim/ClaimerAccount/Participant | Sim |  | {} |  |
| /Claim/ClaimerAccount/Branch | Não |  | {"type": "string", "pattern": "^[0-9]{1,4}$"} | Agência, sem dígito verificador. |
| /Claim/ClaimerAccount/AccountNumber | Sim |  | {"type": "string", "pattern": "^[A-Z0-9]{1,20}$"} | Número de conta, incluindo verificador. Se verificador for letra, substituir por 0. |
| /Claim/ClaimerAccount/AccountType | Sim |  | {"enum": ["CACC", "TRAN", "SLRY", "SVGS", "OTHR"], "type": "string", "pattern": "^[A-Z]{4}$"} | Tipo de conta, conforme dicionário de domínio para a mensagem pacs.008 do SPI. |
| /Claim/ClaimerAccount/OpeningDate | Sim |  | {"type": "string", "format": "date-time"} | Data de abertura da conta. Para o horário, caso não seja conhecido, convenciona-se o início do dia em BRT |
| /Claim/Claimer | Sim |  | {"type": "object"} | Dados de pessoa física ou jurídica |
| /Claim/Claimer/Type | Sim | oneOf NATURAL_PERSON | {"type": "string"} | Tipo de pessoa |
| /Claim/Claimer/TaxIdNumber | Sim | oneOf NATURAL_PERSON | {"type": "string", "pattern": "^[0-9]{11}$"} | CPF - Cadastro de Pessoa Física |
| /Claim/Claimer/Name | Sim | oneOf NATURAL_PERSON | {"type": "string", "maxLength": 150, "pattern": "^([A-Za-zÀ-ÖØ-öø-ÿ' -]+)$"} | Nome completo |
| /Claim/Claimer/Type | Sim | oneOf LEGAL_PERSON | {"type": "string"} | Tipo de pessoa |
| /Claim/Claimer/TaxIdNumber | Sim | oneOf LEGAL_PERSON | {"type": "string", "pattern": "^[A-Z0-9]{12}[0-9]{2}$"} | CNPJ - Cadastro Nacional de Pessoa Jurídica |
| /Claim/Claimer/Name | Sim | oneOf LEGAL_PERSON | {"type": "string", "maxLength": 150, "pattern": "^[\\u0020-\\u007E\\u00A1-\\u00FF]+$"} | Razão social. |
| /Claim/Claimer/TradeName | Não | oneOf LEGAL_PERSON | {"type": "string", "maxLength": 100, "pattern": "^(?!\\*+$)[\\u0020-\\u007E\\u00A1-\\u00FF]+$"} | Nome fantasia. |
| /Claim/DonorParticipant | Sim |  | {} |  |
| /Claim/Id | Sim |  | {"type": "string", "format": "uuid"} |  |
| /Claim/Status | Sim |  | {"type": "string", "enum": ["OPEN", "WAITING_RESOLUTION", "CONFIRMED", "CANCELLED", "COMPLETED"]} |  |
| /Claim/ResolutionPeriodEnd | Sim |  | {"type": "string", "format": "date-time"} | Data-hora quando termina o período de resolução. |
| /Claim/CompletionPeriodEnd | Não |  | {"type": "string", "format": "date-time"} | Data-hora quando termina o período de encerramento. Apenas para reivindicação de posse. |
| /Claim/LastModified | Sim |  | {"type": "string", "format": "date-time"} | Data-hora da última modificação do status da reivindicação |
| /Claim/ConfirmReason | Não |  | {} |  |
| /Claim/CancelReason | Não |  | {} |  |
| /Claim/CancelledBy | Não |  | {"type": "string", "enum": ["DONOR", "CLAIMER"]} | Participante que realizou o cancelamento (caso tenha sido cancelada) |
| /EntryCreationDate | Sim |  | {"type": "string", "format": "date-time"} | Data de criação do vínculo. |
| /KeyOwnershipDate | Sim |  | {"type": "string", "format": "date-time"} | Data a partir da qual o dono tem posse ininterrupta da chave de endereçamento.<br>Posse da chave aqui é definida pela existência de um vínculo associando a chave ao dono,<br>possivelmente com contas distintas. |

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
    "Claim": {
      "$ref": "#/components/schemas/ExtendedClaim"
    },
    "EntryCreationDate": {
      "$ref": "#/components/schemas/EntryCreationDate"
    },
    "KeyOwnershipDate": {
      "$ref": "#/components/schemas/KeyOwnershipDate"
    }
  },
  "required": [
    "ResponseTime",
    "CorrelationId",
    "Claim",
    "EntryCreationDate",
    "KeyOwnershipDate"
  ]
}
```
