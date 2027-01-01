# AccountType

Tipo de conta, conforme dicionário de domínio para a mensagem pacs.008 do SPI.

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |

## Esquema original

```json
{
  "enum": [
    "CACC",
    "TRAN",
    "SLRY",
    "SVGS",
    "OTHR"
  ],
  "type": "string",
  "description": "Tipo de conta, conforme dicionário de domínio para a mensagem pacs.008 do SPI.",
  "example": "CACC",
  "pattern": "^[A-Z]{4}$"
}
```
