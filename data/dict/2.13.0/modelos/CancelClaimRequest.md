# CancelClaimRequest



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ClaimId | Sim |  | {"type": "string", "format": "uuid"} |  |
| /Participant | Sim |  | {} |  |
| /Reason | Sim |  | {"type": "string", "enum": ["USER_REQUESTED", "ACCOUNT_CLOSURE", "FRAUD", "COURT_ORDER", "DEFAULT_OPERATION", "RECONCILIATION", "RFB_VALIDATION", "PARTICIPANT_EXCLUSION"], "x-enumDescriptions": {"USER_REQUESTED": "A pedido do usuário (ocorre em confirmação e cancelamento)", "ACCOUNT_CLOSURE": "Encerramento de conta (ocorre em confirmação e cancelamento)", "FRAUD": "Em situação de fraude (ocorre em cancelamento)", "COURT_ORDER": "Por ordem judicial (ocorre em cancelamento)", "DEFAULT_OPERATION": "Operação padrão (ocorre em confirmação e cancelamento)", "RECONCILIATION": "Reconciliação de registros (ocorre em cancelamento)", "RFB_VALIDATION": "Consistência com dados da Receita (ocorre em cancelamento)", "PARTICIPANT_EXCLUSION": "Inativação de participante (ocorre em cancelamento, &lt;span style=\"color:red\"&gt;USO INTERNO DO DICT&lt;/span&gt;)"}} | Razão da operação |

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
    "ClaimId": {
      "type": "string",
      "format": "uuid"
    },
    "Participant": {
      "allOf": [
        {
          "$ref": "#/components/schemas/ISPB"
        },
        {
          "description": "Identificador SPB do doador ou reivindicador"
        }
      ]
    },
    "Reason": {
      "$ref": "#/components/schemas/ClaimOperationReason"
    }
  },
  "required": [
    "ClaimId",
    "Participant",
    "Reason"
  ]
}
```
