# ContactInformation

Informações de contato do participante criador do registro.

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Email | Sim |  | {} |  |
| /Phone | Sim |  | {} |  |

## Esquema original

```json
{
  "description": "Informações de contato do participante criador do registro.",
  "type": "object",
  "properties": {
    "Email": {
      "allOf": [
        {
          "$ref": "#/components/schemas/Email"
        },
        {
          "description": "Email para contato."
        }
      ]
    },
    "Phone": {
      "allOf": [
        {
          "$ref": "#/components/schemas/Phone"
        },
        {
          "description": "Telefone para contato."
        }
      ]
    }
  },
  "required": [
    "Email",
    "Phone"
  ]
}
```
