# ListCidSetEventsResponse



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ResponseTime | Sim |  | {"type": "string", "format": "date-time"} |  |
| /CorrelationId | Sim |  | {"type": "string", "pattern": "^[0-9a-fA-F]{32}$"} | Identificador de correlação para suporte operacional |
| /HasMoreElements | Sim |  | {"type": "boolean"} | Existem mais elementos para iterar |
| /Participant | Sim |  | {} |  |
| /KeyType | Sim |  | {"type": "string", "enum": ["CPF", "CNPJ", "PHONE", "EMAIL", "EVP"]} | Tipo de chave. _Novos tipos podem surgir_. |
| /StartTime | Sim |  | {"type": "string", "format": "date-time"} | Data-hora do primeiro evento da lista |
| /EndTime | Sim |  | {"type": "string", "format": "date-time"} | Data-hora do último evento da lista |
| /SyncVerifierStart | Sim |  | {} |  |
| /SyncVerifierEnd | Sim |  | {} |  |
| /CidSetEvents | Não |  | {"type": "array"} |  |
| /CidSetEvents[]/Type | Não |  | {"type": "string", "enum": ["ADDED", "REMOVED"]} |  |
| /CidSetEvents[]/Cid | Não |  | {"type": "string", "pattern": "^[0-9a-fA-F]{64}$"} | Identificador de conteúdo |
| /CidSetEvents[]/Timestamp | Não |  | {"type": "string", "format": "date-time"} | Data-hora do evento |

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
    "StartTime": {
      "type": "string",
      "format": "date-time",
      "description": "Data-hora do primeiro evento da lista"
    },
    "EndTime": {
      "type": "string",
      "format": "date-time",
      "description": "Data-hora do último evento da lista"
    },
    "SyncVerifierStart": {
      "allOf": [
        {
          "$ref": "#/components/schemas/SyncVerifier"
        },
        {
          "description": "Verificador de sincronismo após primeiro evento"
        }
      ]
    },
    "SyncVerifierEnd": {
      "allOf": [
        {
          "$ref": "#/components/schemas/SyncVerifier"
        },
        {
          "description": "Verificador de sincronismo após último evento"
        }
      ]
    },
    "CidSetEvents": {
      "type": "array",
      "items": {
        "$ref": "#/components/schemas/CidSetEvent"
      }
    }
  },
  "required": [
    "ResponseTime",
    "CorrelationId",
    "HasMoreElements",
    "Participant",
    "KeyType",
    "StartTime",
    "EndTime",
    "SyncVerifierStart",
    "SyncVerifierEnd"
  ]
}
```
