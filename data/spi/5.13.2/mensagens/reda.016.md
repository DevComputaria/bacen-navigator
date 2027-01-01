# reda.016 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/REDA016.xlsx) · [YAML](reda.016.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `reda.016.001.01`

[XSD SPI 1.5](../xsd/reda.016.spi.1.5.xsd)

## reda.016

### Linha 2 · &lt;PtyStsAdvc&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;PtyStsAdvc&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 3 · MessageHeader &lt;MsgHdr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | MessageHeader &lt;MsgHdr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Common business identification for the message. |
| Comentários | Cabeçalho |
| Regra para o Brasil |  |

### Linha 4 · MessageIdentification &lt;MsgId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | MessageIdentification &lt;MsgId&gt; |
| Nome no Brasil | idMensagem |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Definition:Point to point reference, as assigned by the sender, to unambiguously identify the message.<br>Usage: The instructing party has to make sure that MessageIdentification is unique per instructed party for a pre-agreed period. |
| Comentários | Identificação única de cada mensagem enviada |
| Regra para o Brasil | Deve ser preenchido no formato padrão Mxxxxxxxxkkkkkkkkkkkkkkkkkkkkkkk (32 caracteres; case sensitive, isso é, diferencia letras maiúsculas e minúsculas). Considerando que:<br>- M: fixo (1 caractere); <br>- xxxxxxxx:  ISPB do emissor da mensagem  (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br>- kkkkkkkkkkkkkkkkkkkkkkk:  23 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9&#93;{23};<br>O participante direto do SPI deve garantir que o &lt;MsgId&gt; gerado por ele seja único, não se repetindo em qualquer outra mensagem enviada ao sistema. |

### Linha 5 · CreationDateTime &lt;CreDtTm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | CreationDateTime &lt;CreDtTm&gt; |
| Nome no Brasil | dataHoraCriacaoParaEmissao |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | DateTime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição | Date and time at which the message was created. |
| Comentários | Data e hora de criação da mensagem pelo participante durante o processo de emissão ao sistema de liquidação, ou data e hora de criação da mensagem pelo sistema de liquidação durante o processo de emissão ao participante. |
| Regra para o Brasil | Deve ser preenchido no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z') |

### Linha 6 · OriginalBusinessInstruction &lt;OrgnlBizInstr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | OriginalBusinessInstruction &lt;OrgnlBizInstr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique identification of the original instruction. |
| Comentários | Identificação única da instrução original. |
| Regra para o Brasil |  |

### Linha 7 · MessageIdentification &lt;MsgId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | MessageIdentification &lt;MsgId&gt; |
| Nome no Brasil | idMensagemOriginal |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 32 caracteres alfanuméricos |
| Definição | Point to point reference, as assigned by the original initiating party, to unambiguously identify the original instruction message. |
| Comentários | Identificação da mensagem original. |
| Regra para o Brasil | Deve ser preenchido com o &lt;MsgId&gt; da instrução original. |

### Linha 8 · PartyStatus &lt;PtySts&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | PartyStatus &lt;PtySts&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Status of the party involved in the originating message. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 9 · Status &lt;Sts&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | Status &lt;Sts&gt; |
| Nome no Brasil | situacaoSolicitacao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Status of the party maintenance instruction. |
| Comentários | Especifica o status da solicitação original, em um formato codificado. |
| Regra para o Brasil | Deve ser preenchido com uma das opções estabelecidas na tabela de domínios. |

### Linha 10 · StatusReason &lt;StsRsn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | StatusReason &lt;StsRsn&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the underlying reason for the status of an object. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 11 · Reason &lt;Rsn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Reason &lt;Rsn&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the reason for the status report. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 12 · Proprietary &lt;Prtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Proprietary &lt;Prtry&gt; |
| Nome no Brasil | codigoDeErro |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Reason for the status, in a proprietary form. |
| Comentários | Conjunto de elementos que fornece informações detalhadas sobre o motivo do status, caso o status for rejeitado. |
| Regra para o Brasil | Campo opcional. Deve ser preenchido com os códigos de erros estabelecidas na tabela de domínios. |

### Linha 13 · SystemPartyIdentification &lt;SysPtyId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | SystemPartyIdentification &lt;SysPtyId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifications of a party defined within a system. |
| Comentários |  |
| Regra para o Brasil | Os campos de identificação dos participantes devem ser preenchidos caso o campo Status &lt;Sts&gt; for preenchido com a opção 'COMP'. |

### Linha 14 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique identification to unambiguously identify the party within the system. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 15 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique identification of the party. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 16 · ProprietaryIdentification &lt;PrtryId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | ProprietaryIdentification &lt;PrtryId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique and unambiguous identifier, as assigned to a financial institution using a proprietary identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 17 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | participante |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Proprietary information, often a code, issued by the data source scheme issuer. |
| Comentários | Identificação do participante. |
| Regra para o Brasil | Pode conter: <br>(1) ISPB do participante indireto registrado / descontinuado no caso de solicitação da Reda.014 / Reda.031; <br>(2) ISPB do participante direto que solicita a atualização dos dados de contato no caso de requisição da Reda.022. |

### Linha 18 · Issuer &lt;Issr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Issuer &lt;Issr&gt; |
| Nome no Brasil | BCB |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 3 caracteres alfanuméricos |
| Definição | Entity that assigns the identification. |
| Comentários | Entidade Emissora da Identificação |
| Regra para o Brasil | O campo deve ser preenchido com as opções estabelecidas na tabela de domínios. |

### Linha 19 · ResponsiblePartyIdentification &lt;RspnsblPtyId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | ResponsiblePartyIdentification &lt;RspnsblPtyId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique identification of the party responsible for the maintenance of the party reference data. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 20 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique identification of the party. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 21 · ProprietaryIdentification &lt;PrtryId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | ProprietaryIdentification &lt;PrtryId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique and unambiguous identifier, as assigned to a financial institution using a proprietary identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 22 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | participanteDireto |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Proprietary information, often a code, issued by the data source scheme issuer. |
| Comentários | Identificação do participante direto responsável pelas informações. |
| Regra para o Brasil | Deve ser preenchido com o ISPB  do participante direto responsável pelo registro, exclusão e atualização dos dados de contato. |

### Linha 23 · Issuer &lt;Issr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Issuer &lt;Issr&gt; |
| Nome no Brasil | BCB |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 3 caracteres alfanuméricos |
| Definição | Entity that assigns the identification. |
| Comentários | Entidade Emissora da Identificação |
| Regra para o Brasil | O campo deve ser preenchido com as opções estabelecidas na tabela de domínios. |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

### Linha 3 · COMP

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtySts&gt; PartyStatus<br>        &lt;Sts&gt; Status |
| Código | COMP |
| Nome | Completed |
| Descrição | Processing has been completed. |
| Comentários | Instrução foi processada com sucesso. |
| Fonte de referência | Status6Code |

### Linha 4 · QUED

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtySts&gt; PartyStatus<br>        &lt;Sts&gt; Status |
| Código | QUED |
| Nome | Queued |
| Descrição | Instruction is queued. |
| Comentários | Instrução, temporariamente, em suspenso. Este código será retornado quando houver uma solicitação de registro de um participante indireto que já possui vínculo ativo com um liquidante. |
| Fonte de referência |  |

### Linha 5 · REJT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtySts&gt; PartyStatus<br>        &lt;Sts&gt; Status |
| Código | REJT |
| Nome | Rejected |
| Descrição | Instruction has been rejected. |
| Comentários | Instrução foi rejeitada. |
| Fonte de referência |  |

### Linha 6 · ATC7

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtySts&gt; PartyStatus<br>        &lt;StsRsn&gt; StatusReason<br>                &lt;Rsn&gt; Reason<br>                                &lt;Prtry&gt; Proprietary |
| Código | ATC7 |
| Nome | Atualização das informações de contato de uma instituição diversa do solicitante. |
| Descrição | Participante Direto solicita a atualização das informações de contato de um outra instituição. |
| Comentários | Participante que preenche o Erro/Campo: SPI |
| Fonte de referência | CodigoDeErroCode |

### Linha 7 · CAI4

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtySts&gt; PartyStatus<br>        &lt;StsRsn&gt; StatusReason<br>                &lt;Rsn&gt; Reason<br>                                &lt;Prtry&gt; Proprietary |
| Código | CAI4 |
| Nome | Cadastro Inexistente de participante indireto |
| Descrição | CNPJ do participante indireto não cadastrado no Arranjo PIX. |
| Comentários | Participante que preenche o Erro/Campo: SPI |
| Fonte de referência |  |

### Linha 8 · CP10

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtySts&gt; PartyStatus<br>        &lt;StsRsn&gt; StatusReason<br>                &lt;Rsn&gt; Reason<br>                                &lt;Prtry&gt; Proprietary |
| Código | CP10 |
| Nome | CPF do diretor ou ocupante de cargo de administração equivalente não informado |
| Descrição | Participante Direto solicita a atualização das informações de contato, porém deixa de informar o CPF do diretor estatutário ou ocupante de cargo de administração equivalente que seja o responsável pelo cumprimento das normas relativas ao SPI e à Conta PI. |
| Comentários | Participante que preenche o Erro/Campo: SPI |
| Fonte de referência |  |

### Linha 9 · CTT9

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtySts&gt; PartyStatus<br>        &lt;StsRsn&gt; StatusReason<br>                &lt;Rsn&gt; Reason<br>                                &lt;Prtry&gt; Proprietary |
| Código | CTT9 |
| Nome | Dados de contato dos funcionários responsáveis pela gestão da Conta PI não informados |
| Descrição | Participante Direto solicita a atualização das informações de contato, porém deixa de informar os dados de contato. |
| Comentários | Participante que preenche o Erro/Campo: SPI |
| Fonte de referência |  |

### Linha 10 · DI11

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtySts&gt; PartyStatus<br>        &lt;StsRsn&gt; StatusReason<br>                &lt;Rsn&gt; Reason<br>                                &lt;Prtry&gt; Proprietary |
| Código | DI11 |
| Nome | Dados do diretor estatutário ou ocupante de cargo de administração equivalente responsável pelo cumprimento das normas relativas ao SPI e à Conta PI  não informados |
| Descrição | Participante Direto solicita a atualização das informações de contato, porém deixa de informar os dados do diretor estatutário ou ocupante de cargo de administração equivalente que seja o responsável pelo cumprimento das normas relativas ao SPI e à Conta PI |
| Comentários | Participante que preenche o Erro/Campo: SPI |
| Fonte de referência |  |

### Linha 11 · DIR1

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtySts&gt; PartyStatus<br>        &lt;StsRsn&gt; StatusReason<br>                &lt;Rsn&gt; Reason<br>                                &lt;Prtry&gt; Proprietary |
| Código | DIR1 |
| Nome | Registro/descontinuidade de um participante direto |
| Descrição | Participante direto solicita o registro ou descontinuidade de um participante direto. |
| Comentários | Participante que preenche o Erro/Campo: SPI |
| Fonte de referência |  |

### Linha 12 · DIR2

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtySts&gt; PartyStatus<br>        &lt;StsRsn&gt; StatusReason<br>                &lt;Rsn&gt; Reason<br>                                &lt;Prtry&gt; Proprietary |
| Código | DIR2 |
| Nome | Participante direto solicitante do registro não corresponde ao participante remetente da mensagem |
| Descrição | ISPB do participante direto solicitante do registro é diferente do ISPB do participante remetente da mensagem. |
| Comentários | Participante que preenche o Erro/Campo: SPI |
| Fonte de referência |  |

### Linha 13 · EXP5

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtySts&gt; PartyStatus<br>        &lt;StsRsn&gt; StatusReason<br>                &lt;Rsn&gt; Reason<br>                                &lt;Prtry&gt; Proprietary |
| Código | EXP5 |
| Nome | Prazo de confirmação da instrução expirado |
| Descrição | Prazo de confirmação de instrução de registro de um participante indireto expirado. |
| Comentários | Participante que preenche o Erro/Campo: SPI |
| Fonte de referência |  |

### Linha 14 · IND2

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtySts&gt; PartyStatus<br>        &lt;StsRsn&gt; StatusReason<br>                &lt;Rsn&gt; Reason<br>                                &lt;Prtry&gt; Proprietary |
| Código | IND2 |
| Nome | Registro de participante indireto com vínculo de liquidação |
| Descrição | Participante direto solicita o registro de um participante indireto, com o qual  já mantém vínculo de prestação de serviço de liquidação (duplicidade de registro). |
| Comentários | Participante que preenche o Erro/Campo: SPI |
| Fonte de referência |  |

### Linha 15 · IND3

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtySts&gt; PartyStatus<br>        &lt;StsRsn&gt; StatusReason<br>                &lt;Rsn&gt; Reason<br>                                &lt;Prtry&gt; Proprietary |
| Código | IND3 |
| Nome | Descontinuidade de participante indireto sem vínculo de liquidação |
| Descrição | Participante direto solicita a descontinuidade de um participante indireto, com o qual não mantém vínculo de prestação de serviço de liquidação. |
| Comentários | Participante que preenche o Erro/Campo: SPI |
| Fonte de referência |  |

### Linha 16 · IND4

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtySts&gt; PartyStatus<br>        &lt;StsRsn&gt; StatusReason<br>                &lt;Rsn&gt; Reason<br>                                &lt;Prtry&gt; Proprietary |
| Código | IND4 |
| Nome | Registro de instituição que prescinde de autorização de funcionamento do BCB como participante indireta, sendo não responsável por ela no arranjo PIX |
| Descrição | Participante direto solicita o registro de uma instituição dispensada de autorização de funcionamento do BCB como participante indireto do SPI, sem ser o responsável pelo registro dela no arranjo PIX. |
| Comentários | Participante que preenche o Erro/Campo: SPI |
| Fonte de referência |  |

### Linha 17 · IND5

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtySts&gt; PartyStatus<br>        &lt;StsRsn&gt; StatusReason<br>                &lt;Rsn&gt; Reason<br>                                &lt;Prtry&gt; Proprietary |
| Código | IND5 |
| Nome | Registro de Participante Indireto com raiz de 8 dígitos do CNPJ duplicada |
| Descrição | Participante direto solicita o registro de um participante indireto que possui a raiz de 8 dígitos do CNPJ igual a de um participante indireto já cadastrado no SPI. |
| Comentários | Participante que preenche o Erro/Campo: SPI |
| Fonte de referência |  |

### Linha 18 · ITC6

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtySts&gt; PartyStatus<br>        &lt;StsRsn&gt; StatusReason<br>                &lt;Rsn&gt; Reason<br>                                &lt;Prtry&gt; Proprietary |
| Código | ITC6 |
| Nome | Instrução recusada devido recebimento de uma outra instrução em suspenso |
| Descrição | Solicitação de registro de um participante indireto recusada em razão da existência de outro pedido em suspenso. |
| Comentários | Participante que preenche o Erro/Campo: SPI |
| Fonte de referência |  |

### Linha 19 · PCH8

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtySts&gt; PartyStatus<br>        &lt;StsRsn&gt; StatusReason<br>                &lt;Rsn&gt; Reason<br>                                &lt;Prtry&gt; Proprietary |
| Código | PCH8 |
| Nome | Palavra-chave não informada |
| Descrição | Participante Direto solicita a atualização das informações de contato, porém deixa de informar a palavra-chave. |
| Comentários | Participante que preenche o Erro/Campo: SPI |
| Fonte de referência |  |

### Linha 20 · RP13

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtySts&gt; PartyStatus<br>        &lt;StsRsn&gt; StatusReason<br>                &lt;Rsn&gt; Reason<br>                                &lt;Prtry&gt; Proprietary |
| Código | RP13 |
| Nome | Tipo do responsável pelo participante incorreto |
| Descrição | Participante Direto solicita a atualização das informações de contato, porém informa o tipo do responsável incorreto no conjunto de elementos referentes aos funcionários responsáveis pela gestão de conta PI de titularidade da instituição e/ou no conjunto de elementos referentes ao diretor estatutário ou ocupante de cargo de administração equivalente que seja responsável pelo cumprimento das normas relativas ao SPI e à conta PI. |
| Comentários | Participante que preenche o Erro/Campo: SPI |
| Fonte de referência |  |

### Linha 21 · BCB

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtySts&gt; PartyStatus<br>        &lt;SysPtyId&gt; SystemPartyIdentification<br>                &lt;PrtryId&gt; ProprietaryIdentification<br>                                &lt;Issr&gt; Issuer |
| Código | BCB |
| Nome | Banco Central do Brasil |
| Descrição | Entidade Emissora da Identificação ISPB |
| Comentários | Participante que preenche o Erro/Campo: SPI |
| Fonte de referência | IssrType |

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | reda.016&#95;erro&#95;msg.xml |
| 3 | reda.016&#95;queued&#95;msg.xml |
| 4 | reda.016&#95;sucesso&#95;msg.xml |
