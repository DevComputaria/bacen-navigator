# PolicyCategory

Categoria de política de limitação de acesso em que se encontra o participante.

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |

## Esquema original

```json
{
  "enum": [
    "A",
    "B",
    "C",
    "D",
    "E",
    "F"
  ],
  "type": "string",
  "description": "Categoria de política de limitação de acesso em que se encontra o participante.",
  "example": "A",
  "pattern": "^[A-F]{1}$"
}
```
