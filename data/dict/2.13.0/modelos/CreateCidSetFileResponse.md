# CreateCidSetFileResponse



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ResponseTime | Sim |  | {"type": "string", "format": "date-time"} |  |
| /CorrelationId | Sim |  | {"type": "string", "pattern": "^[0-9a-fA-F]{32}$"} | Identificador de correlação para suporte operacional |
| /CidSetFile | Sim |  | {"type": "object"} |  |
| /CidSetFile/Id | Sim |  | {"type": "integer"} |  |
| /CidSetFile/Status | Sim |  | {} |  |
| /CidSetFile/Participant | Sim |  | {} |  |
| /CidSetFile/KeyType | Sim |  | {"type": "string", "enum": ["CPF", "CNPJ", "PHONE", "EMAIL", "EVP"]} | Tipo de chave. _Novos tipos podem surgir_. |
| /CidSetFile/RequestTime | Sim |  | {"type": "string", "format": "date-time"} | Data-hora de solicitação da geração do arquivo. |
| /CidSetFile/CreationTime | Não |  | {"type": "string", "format": "date-time"} | Data-hora em que o arquivo foi gerado. Presente quando status for `AVAILABLE`. |
| /CidSetFile/Url | Não |  | {"type": "string", "maxLength": 500} | URL para download do arquivo. Presente quando status for `AVAILABLE`. |
| /CidSetFile/Bytes | Não |  | {"type": "integer"} | Tamanho do arquivo. Presente quando status for `AVAILABLE`. |
| /CidSetFile/Sha256 | Não |  | {"type": "string", "pattern": "^[0-9a-fA-F]{64}$"} | SHA256 do conteúdo do arquivo. Presente quando status for `AVAILABLE`. |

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
    "CidSetFile": {
      "$ref": "#/components/schemas/CidSetFile"
    }
  },
  "required": [
    "ResponseTime",
    "CorrelationId",
    "CidSetFile"
  ]
}
```
