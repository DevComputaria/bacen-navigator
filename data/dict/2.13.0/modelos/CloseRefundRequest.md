# CloseRefundRequest



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /RefundId | Sim |  | {"type": "string", "format": "uuid"} | ID da solicitação de devolução |
| /Participant | Sim |  | {} |  |
| /RefundAnalysisResult | Sim |  | {"type": "string", "enum": ["TOTALLY_ACCEPTED", "PARTIALLY_ACCEPTED", "REJECTED"]} | Resultado da análise da requisição de devolução pelo constestado. |
| /RefundAnalysisDetails | Não |  | {} |  |
| /RefundRejectionReason | Não |  | {} |  |
| /RefundTransactionId | Não |  | {"type": "string", "pattern": "\\w{32}"} | Transação de devolução (completa ou parcial) |
| /EffectiveRefundedAmount | Não |  | {"type": "number", "format": "currency"} | Valor efetivamente devolvido. &lt;br&gt;<br>&lt;span style="color:red"&gt;Obs.: Utilizado apenas no contexto de Recuperação de Valores.<br>Neste caso, o campo é de preenchimento &lt;b&gt;obrigatório&lt;/b&gt; para qualquer transação de devolução.&lt;/span&gt; |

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
    "RefundId": {
      "type": "string",
      "format": "uuid",
      "description": "ID da solicitação de devolução"
    },
    "Participant": {
      "allOf": [
        {
          "$ref": "#/components/schemas/ISPB"
        },
        {
          "description": "Identificador SPB do participante contestado"
        }
      ]
    },
    "RefundAnalysisResult": {
      "$ref": "#/components/schemas/RefundAnalysisResult"
    },
    "RefundAnalysisDetails": {
      "allOf": [
        {
          "$ref": "#/components/schemas/RefundAnalysisDetails"
        },
        {
          "description": "Obrigatório quando RefundAnalysisResult=REJECT e RefundRejectionReason=INVALID_REQUEST"
        }
      ]
    },
    "RefundRejectionReason": {
      "allOf": [
        {
          "$ref": "#/components/schemas/RefundRejectionReason"
        },
        {
          "description": "Razão da rejeição da solicitação de devolução. `INVALID_REQUEST` só pode ser usada quando RefundReason for `OPERATIONAL_FLAW` ."
        }
      ]
    },
    "RefundTransactionId": {
      "type": "string",
      "description": "Transação de devolução (completa ou parcial)",
      "example": "D9999901012341234123412345678900",
      "pattern": "\\w{32}"
    },
    "EffectiveRefundedAmount": {
      "type": "number",
      "format": "currency",
      "description": "Valor efetivamente devolvido. <br>\n<span style=\"color:red\">Obs.: Utilizado apenas no contexto de Recuperação de Valores.\nNeste caso, o campo é de preenchimento <b>obrigatório</b> para qualquer transação de devolução.</span>"
    }
  },
  "required": [
    "RefundId",
    "Participant",
    "RefundAnalysisResult"
  ]
}
```
