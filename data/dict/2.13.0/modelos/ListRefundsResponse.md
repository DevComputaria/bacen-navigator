# ListRefundsResponse



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /Signature | Não |  | {"type": "object", "xml": {"prefix": "ds", "namespace": "http://www.w3.org/2000/09/xmldsig#"}} |  |
| /ResponseTime | Sim |  | {"type": "string", "format": "date-time"} |  |
| /CorrelationId | Sim |  | {"type": "string", "pattern": "^[0-9a-fA-F]{32}$"} | Identificador de correlação para suporte operacional |
| /HasMoreElements | Sim |  | {"type": "boolean"} | Existem mais elementos para iterar |
| /NextCursor | Não |  | {"type": "string"} |  |
| /Refunds | Não |  | {"type": "array"} |  |
| /Refunds[]/TransactionId | Sim |  | {"type": "string", "pattern": "\\w{32}"} | Transação sendo contestada. |
| /Refunds[]/RefundReason | Sim |  | {"type": "string", "enum": ["FRAUD", "OPERATIONAL_FLAW", "REFUND_CANCELLED (DEPRECATED)", "PIX_AUTOMATICO"], "x-enumDescriptions": {"FRAUD": "Em caso de fraude (apenas para Notificações de Infração remanescentes do MED 1)", "OPERATIONAL_FLAW": "Por falha operacional", "REFUND_CANCELLED (DEPRECATED)": "Descontinuado", "PIX_AUTOMATICO": "Por falha operacional em Pix Automático"}} | Razão da solicitação de devolução. |
| /Refunds[]/RefundAmount | Sim |  | {"type": "number", "format": "currency"} | Valor solicitado para devolução. |
| /Refunds[]/RefundDetails | Não |  | {"maxLength": 2000} | Breve descrição do motivo da solicitação de devolução. Obrigatório se RefundReason for `OPERATIONAL_FLAW`. |
| /Refunds[]/Id | Sim |  | {"type": "string", "format": "uuid"} |  |
| /Refunds[]/Status | Sim |  | {"type": "string", "enum": ["OPEN", "CLOSED", "CANCELLED"]} |  |
| /Refunds[]/RequestingParticipant | Sim |  | {} |  |
| /Refunds[]/ContestedParticipant | Sim |  | {} |  |
| /Refunds[]/CreationTime | Sim |  | {"type": "string", "format": "date-time"} | Data-hora da criação da requisição de devolução. |
| /Refunds[]/LastModified | Sim |  | {"type": "string", "format": "date-time"} | Data-hora da última atualização de status. |
| /Refunds[]/InfractionReportId | Não |  | {"type": "string", "format": "uuid"} | Identificador da notificação de infração no caso de devolução por fraude. |
| /Refunds[]/FundsRecoveryId | Não |  | {"type": "string", "format": "uuid"} | Identificador da recuperação de valores. Presente caso a solicitação de devolução tenha sido gerada em uma recuperação de valores. |
| /Refunds[]/AnalysisResult | Não |  | {"type": "string", "enum": ["TOTALLY_ACCEPTED", "PARTIALLY_ACCEPTED", "REJECTED"]} | Resultado da análise da requisição de devolução pelo constestado. |
| /Refunds[]/AnalysisDetails | Não |  | {"maxLength": 2000} | Detalhes da análise da requisição de devolução indicando a motivação do resultado. |
| /Refunds[]/RefundRejectionReason | Não |  | {} |  |
| /Refunds[]/RefundTransactionId | Não |  | {"type": "string", "pattern": "\\w{32}"} | Transação de devolução (completa ou parcial) |
| /Refunds[]/RefundAccount | Não |  | {"type": "object"} | Dados de conta para devolução. &lt;br&gt;<br>&lt;span style="color:red"&gt;Obs.: Utilizado apenas no contexto de Recuperação de Valores.&lt;/span&gt; |
| /Refunds[]/RefundAccount/TaxIdNumber | Sim |  | {} |  |
| /Refunds[]/RefundAccount/Participant | Sim |  | {} |  |
| /Refunds[]/RefundAccount/Branch | Não |  | {"type": "string", "pattern": "^[0-9]{1,4}$"} | Agência, sem dígito verificador. |
| /Refunds[]/RefundAccount/AccountNumber | Sim |  | {"type": "string", "pattern": "^[A-Z0-9]{1,20}$"} | Número de conta, incluindo verificador. Se verificador for letra, substituir por 0. |
| /Refunds[]/RefundAccount/AccountType | Sim |  | {"enum": ["CACC", "TRAN", "SLRY", "SVGS", "OTHR"], "type": "string", "pattern": "^[A-Z]{4}$"} | Tipo de conta, conforme dicionário de domínio para a mensagem pacs.008 do SPI. |
| /Refunds[]/MonitorAccount | Não |  | {"type": "boolean", "default": false} | Indica se a conta deve ser monitorada para bloqueios, seguindo o procedimento descrito na <br>seção 17 do Manual Operacional do Dict. |
| /Refunds[]/EffectiveRefundedAmount | Não |  | {"type": "number", "format": "currency"} | Valor efetivamente devolvido. |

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
    "ResponseTime": {
      "type": "string",
      "format": "date-time"
    },
    "CorrelationId": {
      "$ref": "#/components/schemas/CorrelationId"
    },
    "HasMoreElements": {
      "type": "boolean",
      "description": "Existem mais elementos para iterar"
    },
    "NextCursor": {
      "type": "string"
    },
    "Refunds": {
      "type": "array",
      "items": {
        "$ref": "#/components/schemas/ExtendedRefund"
      }
    }
  },
  "required": [
    "ResponseTime",
    "CorrelationId",
    "HasMoreElements"
  ]
}
```
