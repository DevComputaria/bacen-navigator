# CidSetFile



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Id | Sim |  | {"type": "integer"} |  |
| /Status | Sim |  | {} |  |
| /Participant | Sim |  | {} |  |
| /KeyType | Sim |  | {"type": "string", "enum": ["CPF", "CNPJ", "PHONE", "EMAIL", "EVP"]} | Tipo de chave. _Novos tipos podem surgir_. |
| /RequestTime | Sim |  | {"type": "string", "format": "date-time"} | Data-hora de solicitação da geração do arquivo. |
| /CreationTime | Não |  | {"type": "string", "format": "date-time"} | Data-hora em que o arquivo foi gerado. Presente quando status for `AVAILABLE`. |
| /Url | Não |  | {"type": "string", "maxLength": 500} | URL para download do arquivo. Presente quando status for `AVAILABLE`. |
| /Bytes | Não |  | {"type": "integer"} | Tamanho do arquivo. Presente quando status for `AVAILABLE`. |
| /Sha256 | Não |  | {"type": "string", "pattern": "^[0-9a-fA-F]{64}$"} | SHA256 do conteúdo do arquivo. Presente quando status for `AVAILABLE`. |

## Esquema original

```json
{
  "type": "object",
  "properties": {
    "Id": {
      "type": "integer"
    },
    "Status": {
      "allOf": [
        {
          "$ref": "#/components/schemas/FileStatus"
        },
        {
          "description": "Status de geração do arquivo de CIDs"
        }
      ]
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
    "RequestTime": {
      "type": "string",
      "format": "date-time",
      "description": "Data-hora de solicitação da geração do arquivo."
    },
    "CreationTime": {
      "type": "string",
      "format": "date-time",
      "description": "Data-hora em que o arquivo foi gerado. Presente quando status for `AVAILABLE`."
    },
    "Url": {
      "type": "string",
      "description": "URL para download do arquivo. Presente quando status for `AVAILABLE`.",
      "maxLength": 500,
      "example": "https://alguma_url.algum_dominio/algum_path/nome_do_arquivo_gerado_pelo_dict.tipo"
    },
    "Bytes": {
      "type": "integer",
      "description": "Tamanho do arquivo. Presente quando status for `AVAILABLE`."
    },
    "Sha256": {
      "type": "string",
      "description": "SHA256 do conteúdo do arquivo. Presente quando status for `AVAILABLE`.",
      "pattern": "^[0-9a-fA-F]{64}$",
      "example": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
    }
  },
  "required": [
    "Id",
    "Status",
    "Participant",
    "KeyType",
    "RequestTime"
  ]
}
```
