# ExtendedClaim



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Type | Sim |  | {"type": "string", "enum": ["OWNERSHIP", "PORTABILITY"]} | Tipo de reivindicação |
| /Key | Sim |  | {"type": "string", "maxLength": 77} |  |
| /KeyType | Sim |  | {} |  |
| /ClaimerAccount | Sim |  | {"type": "object"} | Dados de conta transacional no Brasil. |
| /ClaimerAccount/Participant | Sim |  | {} |  |
| /ClaimerAccount/Branch | Não |  | {"type": "string", "pattern": "^[0-9]{1,4}$"} | Agência, sem dígito verificador. |
| /ClaimerAccount/AccountNumber | Sim |  | {"type": "string", "pattern": "^[A-Z0-9]{1,20}$"} | Número de conta, incluindo verificador. Se verificador for letra, substituir por 0. |
| /ClaimerAccount/AccountType | Sim |  | {"enum": ["CACC", "TRAN", "SLRY", "SVGS", "OTHR"], "type": "string", "pattern": "^[A-Z]{4}$"} | Tipo de conta, conforme dicionário de domínio para a mensagem pacs.008 do SPI. |
| /ClaimerAccount/OpeningDate | Sim |  | {"type": "string", "format": "date-time"} | Data de abertura da conta. Para o horário, caso não seja conhecido, convenciona-se o início do dia em BRT |
| /Claimer | Sim |  | {"type": "object"} | Dados de pessoa física ou jurídica |
| /Claimer/Type | Sim | oneOf NATURAL_PERSON | {"type": "string"} | Tipo de pessoa |
| /Claimer/TaxIdNumber | Sim | oneOf NATURAL_PERSON | {"type": "string", "pattern": "^[0-9]{11}$"} | CPF - Cadastro de Pessoa Física |
| /Claimer/Name | Sim | oneOf NATURAL_PERSON | {"type": "string", "maxLength": 150, "pattern": "^([A-Za-zÀ-ÖØ-öø-ÿ' -]+)$"} | Nome completo |
| /Claimer/Type | Sim | oneOf LEGAL_PERSON | {"type": "string"} | Tipo de pessoa |
| /Claimer/TaxIdNumber | Sim | oneOf LEGAL_PERSON | {"type": "string", "pattern": "^[A-Z0-9]{12}[0-9]{2}$"} | CNPJ - Cadastro Nacional de Pessoa Jurídica |
| /Claimer/Name | Sim | oneOf LEGAL_PERSON | {"type": "string", "maxLength": 150, "pattern": "^[\\u0020-\\u007E\\u00A1-\\u00FF]+$"} | Razão social. |
| /Claimer/TradeName | Não | oneOf LEGAL_PERSON | {"type": "string", "maxLength": 100, "pattern": "^(?!\\*+$)[\\u0020-\\u007E\\u00A1-\\u00FF]+$"} | Nome fantasia. |
| /DonorParticipant | Sim |  | {} |  |
| /Id | Sim |  | {"type": "string", "format": "uuid"} |  |
| /Status | Sim |  | {"type": "string", "enum": ["OPEN", "WAITING_RESOLUTION", "CONFIRMED", "CANCELLED", "COMPLETED"]} |  |
| /ResolutionPeriodEnd | Sim |  | {"type": "string", "format": "date-time"} | Data-hora quando termina o período de resolução. |
| /CompletionPeriodEnd | Não |  | {"type": "string", "format": "date-time"} | Data-hora quando termina o período de encerramento. Apenas para reivindicação de posse. |
| /LastModified | Sim |  | {"type": "string", "format": "date-time"} | Data-hora da última modificação do status da reivindicação |
| /ConfirmReason | Não |  | {} |  |
| /CancelReason | Não |  | {} |  |
| /CancelledBy | Não |  | {"type": "string", "enum": ["DONOR", "CLAIMER"]} | Participante que realizou o cancelamento (caso tenha sido cancelada) |

## Esquema original

```json
{
  "allOf": [
    {
      "$ref": "#/components/schemas/Claim"
    },
    {
      "type": "object",
      "xml": {
        "name": "Claim"
      },
      "properties": {
        "DonorParticipant": {
          "allOf": [
            {
              "$ref": "#/components/schemas/ISPB"
            },
            {
              "description": "Identificador SPB do participante que doa a chave reinvidicada"
            }
          ]
        },
        "Id": {
          "type": "string",
          "format": "uuid"
        },
        "Status": {
          "$ref": "#/components/schemas/ClaimStatus"
        },
        "ResolutionPeriodEnd": {
          "type": "string",
          "format": "date-time",
          "description": "Data-hora quando termina o período de resolução."
        },
        "CompletionPeriodEnd": {
          "type": "string",
          "format": "date-time",
          "description": "Data-hora quando termina o período de encerramento. Apenas para reivindicação de posse."
        },
        "LastModified": {
          "type": "string",
          "format": "date-time",
          "description": "Data-hora da última modificação do status da reivindicação"
        },
        "ConfirmReason": {
          "allOf": [
            {
              "$ref": "#/components/schemas/ClaimOperationReason"
            },
            {
              "description": "Razão utilizada pelo doador para confirmar a operação (caso já tenha sido confirmada)"
            }
          ]
        },
        "CancelReason": {
          "allOf": [
            {
              "$ref": "#/components/schemas/ClaimOperationReason"
            },
            {
              "description": "Razão utilizada pelo participante que cancelou a operação (caso já tenha sido cancelada)"
            }
          ]
        },
        "CancelledBy": {
          "type": "string",
          "description": "Participante que realizou o cancelamento (caso tenha sido cancelada)",
          "enum": [
            "DONOR",
            "CLAIMER"
          ]
        }
      },
      "required": [
        "DonorParticipant",
        "Id",
        "Status",
        "ResolutionPeriodEnd",
        "LastModified"
      ]
    }
  ]
}
```
