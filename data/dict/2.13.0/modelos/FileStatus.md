# FileStatus

Status de geração do arquivo.

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |

## Esquema original

```json
{
  "type": "string",
  "description": "Status de geração do arquivo.",
  "enum": [
    "REQUESTED",
    "PROCESSING",
    "AVAILABLE",
    "UNAVAILABLE",
    "ERROR"
  ],
  "example": "AVAILABLE"
}
```
