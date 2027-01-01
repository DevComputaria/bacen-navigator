# ExtendedRefund



Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.

| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |
| --- | --- | --- | --- | --- |
| /TransactionId | Sim |  | {"type": "string", "pattern": "\\w{32}"} | Transação sendo contestada. |
| /RefundReason | Sim |  | {"type": "string", "enum": ["FRAUD", "OPERATIONAL_FLAW", "REFUND_CANCELLED (DEPRECATED)", "PIX_AUTOMATICO"], "x-enumDescriptions": {"FRAUD": "Em caso de fraude (apenas para Notificações de Infração remanescentes do MED 1)", "OPERATIONAL_FLAW": "Por falha operacional", "REFUND_CANCELLED (DEPRECATED)": "Descontinuado", "PIX_AUTOMATICO": "Por falha operacional em Pix Automático"}} | Razão da solicitação de devolução. |
| /RefundAmount | Sim |  | {"type": "number", "format": "currency"} | Valor solicitado para devolução. |
| /RefundDetails | Não |  | {"maxLength": 2000} | Breve descrição do motivo da solicitação de devolução. Obrigatório se RefundReason for `OPERATIONAL_FLAW`. |
| /Id | Sim |  | {"type": "string", "format": "uuid"} |  |
| /Status | Sim |  | {"type": "string", "enum": ["OPEN", "CLOSED", "CANCELLED"]} |  |
| /RequestingParticipant | Sim |  | {} |  |
| /ContestedParticipant | Sim |  | {} |  |
| /CreationTime | Sim |  | {"type": "string", "format": "date-time"} | Data-hora da criação da requisição de devolução. |
| /LastModified | Sim |  | {"type": "string", "format": "date-time"} | Data-hora da última atualização de status. |
| /InfractionReportId | Não |  | {"type": "string", "format": "uuid"} | Identificador da notificação de infração no caso de devolução por fraude. |
| /FundsRecoveryId | Não |  | {"type": "string", "format": "uuid"} | Identificador da recuperação de valores. Presente caso a solicitação de devolução tenha sido gerada em uma recuperação de valores. |
| /AnalysisResult | Não |  | {"type": "string", "enum": ["TOTALLY_ACCEPTED", "PARTIALLY_ACCEPTED", "REJECTED"]} | Resultado da análise da requisição de devolução pelo constestado. |
| /AnalysisDetails | Não |  | {"maxLength": 2000} | Detalhes da análise da requisição de devolução indicando a motivação do resultado. |
| /RefundRejectionReason | Não |  | {} |  |
| /RefundTransactionId | Não |  | {"type": "string", "pattern": "\\w{32}"} | Transação de devolução (completa ou parcial) |
| /RefundAccount | Não |  | {"type": "object"} | Dados de conta para devolução. &lt;br&gt;<br>&lt;span style="color:red"&gt;Obs.: Utilizado apenas no contexto de Recuperação de Valores.&lt;/span&gt; |
| /RefundAccount/TaxIdNumber | Sim |  | {} |  |
| /RefundAccount/Participant | Sim |  | {} |  |
| /RefundAccount/Branch | Não |  | {"type": "string", "pattern": "^[0-9]{1,4}$"} | Agência, sem dígito verificador. |
| /RefundAccount/AccountNumber | Sim |  | {"type": "string", "pattern": "^[A-Z0-9]{1,20}$"} | Número de conta, incluindo verificador. Se verificador for letra, substituir por 0. |
| /RefundAccount/AccountType | Sim |  | {"enum": ["CACC", "TRAN", "SLRY", "SVGS", "OTHR"], "type": "string", "pattern": "^[A-Z]{4}$"} | Tipo de conta, conforme dicionário de domínio para a mensagem pacs.008 do SPI. |
| /MonitorAccount | Não |  | {"type": "boolean", "default": false} | Indica se a conta deve ser monitorada para bloqueios, seguindo o procedimento descrito na <br>seção 17 do Manual Operacional do Dict. |
| /EffectiveRefundedAmount | Não |  | {"type": "number", "format": "currency"} | Valor efetivamente devolvido. |

## Esquema original

```json
{
  "allOf": [
    {
      "$ref": "#/components/schemas/Refund"
    },
    {
      "type": "object",
      "xml": {
        "name": "Refund"
      },
      "properties": {
        "Id": {
          "type": "string",
          "format": "uuid"
        },
        "Status": {
          "$ref": "#/components/schemas/RefundStatus"
        },
        "RequestingParticipant": {
          "allOf": [
            {
              "$ref": "#/components/schemas/ISPB"
            },
            {
              "description": "Identificador SPB do participante solicitante da devolução."
            }
          ]
        },
        "ContestedParticipant": {
          "allOf": [
            {
              "$ref": "#/components/schemas/ISPB"
            },
            {
              "description": "Identificador SPB do participante sendo contestado."
            }
          ]
        },
        "CreationTime": {
          "type": "string",
          "format": "date-time",
          "description": "Data-hora da criação da requisição de devolução."
        },
        "LastModified": {
          "type": "string",
          "format": "date-time",
          "description": "Data-hora da última atualização de status."
        },
        "InfractionReportId": {
          "type": "string",
          "format": "uuid",
          "description": "Identificador da notificação de infração no caso de devolução por fraude."
        },
        "FundsRecoveryId": {
          "type": "string",
          "format": "uuid",
          "description": "Identificador da recuperação de valores. Presente caso a solicitação de devolução tenha sido gerada em uma recuperação de valores."
        },
        "AnalysisResult": {
          "$ref": "#/components/schemas/RefundAnalysisResult"
        },
        "AnalysisDetails": {
          "$ref": "#/components/schemas/RefundAnalysisDetails"
        },
        "RefundRejectionReason": {
          "allOf": [
            {
              "$ref": "#/components/schemas/RefundRejectionReason"
            },
            {
              "description": "Razão da rejeição da solicitação de devolução."
            }
          ]
        },
        "RefundTransactionId": {
          "type": "string",
          "description": "Transação de devolução (completa ou parcial)",
          "example": "D9999901012341234123412345678900",
          "pattern": "\\w{32}"
        },
        "RefundAccount": {
          "$ref": "#/components/schemas/RefundAccount"
        },
        "MonitorAccount": {
          "type": "boolean",
          "description": "Indica se a conta deve ser monitorada para bloqueios, seguindo o procedimento descrito na \nseção 17 do Manual Operacional do Dict.",
          "default": false
        },
        "EffectiveRefundedAmount": {
          "type": "number",
          "format": "currency",
          "description": "Valor efetivamente devolvido.",
          "example": 50
        }
      },
      "required": [
        "Id",
        "Status",
        "RequestingParticipant",
        "ContestedParticipant",
        "CreationTime",
        "LastModified"
      ]
    }
  ]
}
```
