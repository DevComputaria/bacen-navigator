# KeyType

Tipo de chave. _Novos tipos podem surgir_.

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |

## Esquema original

```json
{
  "type": "string",
  "description": "Tipo de chave. _Novos tipos podem surgir_.",
  "enum": [
    "CPF",
    "CNPJ",
    "PHONE",
    "EMAIL",
    "EVP"
  ],
  "example": "CPF"
}
```
