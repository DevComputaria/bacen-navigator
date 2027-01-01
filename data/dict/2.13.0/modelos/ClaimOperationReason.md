# ClaimOperationReason

Razão da operação

Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |

## Esquema original

```json
{
  "type": "string",
  "enum": [
    "USER_REQUESTED",
    "ACCOUNT_CLOSURE",
    "FRAUD",
    "COURT_ORDER",
    "DEFAULT_OPERATION",
    "RECONCILIATION",
    "RFB_VALIDATION",
    "PARTICIPANT_EXCLUSION"
  ],
  "description": "Razão da operação",
  "x-enumDescriptions": {
    "USER_REQUESTED": "A pedido do usuário (ocorre em confirmação e cancelamento)",
    "ACCOUNT_CLOSURE": "Encerramento de conta (ocorre em confirmação e cancelamento)",
    "FRAUD": "Em situação de fraude (ocorre em cancelamento)",
    "COURT_ORDER": "Por ordem judicial (ocorre em cancelamento)",
    "DEFAULT_OPERATION": "Operação padrão (ocorre em confirmação e cancelamento)",
    "RECONCILIATION": "Reconciliação de registros (ocorre em cancelamento)",
    "RFB_VALIDATION": "Consistência com dados da Receita (ocorre em cancelamento)",
    "PARTICIPANT_EXCLUSION": "Inativação de participante (ocorre em cancelamento, <span style=\"color:red\">USO INTERNO DO DICT</span>)"
  }
}
```
