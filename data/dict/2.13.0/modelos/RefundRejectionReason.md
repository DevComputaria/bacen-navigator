# RefundRejectionReason

Razão da rejeição da solicitação de devolução.<br>
<span style="color:red">Obs.: A razão PARTICIPANT_EXCLUSION é exclusiva de <b>uso interno</b> do
    DICT, utilizada em casos de rejeição por inativação do participante.</span>

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |

## Esquema original

```json
{
  "type": "string",
  "enum": [
    "NO_BALANCE",
    "ACCOUNT_CLOSURE",
    "INVALID_REQUEST",
    "OTHER",
    "PARTICIPANT_EXCLUSION"
  ],
  "description": "Razão da rejeição da solicitação de devolução.<br>\n<span style=\"color:red\">Obs.: A razão PARTICIPANT_EXCLUSION é exclusiva de <b>uso interno</b> do \n    DICT, utilizada em casos de rejeição por inativação do participante.</span>"
}
```
