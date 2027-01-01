# reda.022 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/REDA022.xlsx) · [YAML](reda.022.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `reda.022.001.01`

[XSD SPI 1.4](../xsd/reda.022.spi.1.4.xsd)

## reda.022

### Linha 2 · &lt;PtyModReq&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;PtyModReq&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição |  |
| Comentários | Código da mensagem |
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
| Regra para o Brasil | Deve ser preenchido no formato padrão Mxxxxxxxxkkkkkkkkkkkkkkkkkkkkkkk (32 caracteres; case sensitive, isso é, diferencia letras maiúsculas e minúsculas). Considerando que:<br>-  M: fixo (1 caractere); <br>- xxxxxxxx: ISPB do emissor da mensagem  (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br>- kkkkkkkkkkkkkkkkkkkkkkk: 23 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9&#93;{23};<br>O participante direto do SPI deve garantir que o &lt;MsgId&gt; gerado por ele seja único, não se repetindo em qualquer outra mensagem enviada ao sistema. |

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

### Linha 6 · SystemPartyIdentification &lt;SysPtyId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | SystemPartyIdentification &lt;SysPtyId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique identification, as assigned by the executing system, to unambiguously identify the party to be modified. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 7 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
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

### Linha 8 · Identification &lt;Id&gt;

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
| Definição | Unique identification of the party. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 9 · ProprietaryIdentification &lt;PrtryId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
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

### Linha 10 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | participanteDireto |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Proprietary information, often a code, issued by the data source scheme issuer. |
| Comentários | Identificação do participante solicitante. |
| Regra para o Brasil | O campo deve ser preenchido com o ISPB do participante direto que solicita a atualização dos contatos da instituição. |

### Linha 11 · Issuer &lt;Issr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Issuer &lt;Issr&gt; |
| Nome no Brasil | BCB |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 3 caracteres alfanuméricos |
| Definição | Entity that assigns the identification. |
| Comentários | Entidade Emissora da identificação |
| Regra para o Brasil | O campo deve ser preenchido com as opções estabelecidas na tabela de domínios. |

### Linha 12 · Modification &lt;Mod&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | Modification &lt;Mod&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;4..4&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Identifies the list of requested modifications to be executed by the system. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 13 · ScopeIndication &lt;ScpIndctn&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | ScopeIndication &lt;ScpIndctn&gt; |
| Nome no Brasil | tipoModificacao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Specifies the type of requested modification. |
| Comentários | Especificação do tipo de modificação solicitada. |
| Regra para o Brasil | O campo deve ser preenchido com as opções estabelecidas na tabela de domínios. |

### Linha 14 · RequestedModification &lt;ReqdMod&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | RequestedModification &lt;ReqdMod&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the set of elements to be modified for the party reference data. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 15 · ContactDetails &lt;CtctDtls&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | ContactDetails &lt;CtctDtls&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil | {Or |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the options on how to contact the party. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 16 · &lt;ReqdModContato&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;ReqdModContato&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil | {Or |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the set of elements to be modified for the party reference data. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 17 · PhoneNumber &lt;PhneNb&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | PhoneNumber &lt;PhneNb&gt; |
| Nome no Brasil | telefone01Responsavel |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 30 caracteres alfanuméricos/especiais, sem espaços. |
| Definição | Collection of information that identifies a phone number, as defined by telecom services. |
| Comentários | Telefone de contato 1 |
| Regra para o Brasil | Formato ISO: inicia com "+", seguido do código DDI do país com 1 a 4 números, caractere especial " - ", e código de área DDD, seguido do número de telefone. Exemplo: +55-6144444444. |

### Linha 18 · MobileNumber &lt;MobNb&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | MobileNumber &lt;MobNb&gt; |
| Nome no Brasil | telefone02Responsavel |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 30 caracteres alfanuméricos/especiais, sem espaços. |
| Definição | Collection of information that identifies a mobile phone number, as defined by telecom services. |
| Comentários | Telefone de contato 2 |
| Regra para o Brasil | Formato ISO: inicia com "+", seguido do código DDI do país com 1 a 4 números, caractere especial " - ", e código de área DDD, seguido do número de telefone. Exemplo: +55-6144444444. |

### Linha 19 · FaxNumber &lt;FaxNb&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | FaxNumber &lt;FaxNb&gt; |
| Nome no Brasil | telefone03Responsavel |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 30 caracteres alfanuméricos/especiais, sem espaços. |
| Definição | Collection of information that identifies a FAX number, as defined by telecom services. |
| Comentários | Telefone de contato 3 |
| Regra para o Brasil | Formato ISO: inicia com "+", seguido do código DDI do país com 1 a 4 números, caractere especial " - ", e código de área DDD, seguido do número de telefone. Exemplo: +55-6144444444. |

### Linha 20 · EmailAddress &lt;EmailAdr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | EmailAddress &lt;EmailAdr&gt; |
| Nome no Brasil | emailParaInformeSPI |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 77 caracteres alfanuméricos/especiais |
| Definição | Address for electronic mail (e-mail). |
| Comentários | E-mail de contato |
| Regra para o Brasil | Formato do email: contém "@", tamanho máximo de 77 caracteres. |

### Linha 21 · Responsibility &lt;Rspnsblty&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Responsibility &lt;Rspnsblty&gt; |
| Nome no Brasil | tipoResponsavel |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 10 caracteres alfanuméricos |
| Definição | Role of a person in an organisation. |
| Comentários | Tipo do responsável pelo participante |
| Regra para o Brasil | Deve ser preenchido com a opção: CONTATOPSP. |

### Linha 22 · &lt;ReqdModDiretor&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;ReqdModDiretor&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil | Or} |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the set of elements to be modified for the party reference data. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 23 · Name &lt;Nm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Name &lt;Nm&gt; |
| Nome no Brasil | nomeDiretor |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 140 caracteres alfanuméricos |
| Definição | Name of the party responsible. |
| Comentários | Nome |
| Regra para o Brasil | Nome completo. |

### Linha 24 · PhoneNumber &lt;PhneNb&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | PhoneNumber &lt;PhneNb&gt; |
| Nome no Brasil | telefone01Diretor |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 30 caracteres alfanuméricos/especiais, sem espaços. |
| Definição | Collection of information that identifies a phone number, as defined by telecom services. |
| Comentários | Telefone de contato 1 |
| Regra para o Brasil | Formato ISO: inicia com "+", seguido do código DDI do país com 1 a 4 números, caractere especial " - ", e código de área DDD, seguido do número de telefone. Exemplo: +55-6144444444. |

### Linha 25 · MobileNumber &lt;MobNb&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | MobileNumber &lt;MobNb&gt; |
| Nome no Brasil | telefone02Diretor |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;0..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 30 caracteres alfanuméricos/especiais, sem espaços. |
| Definição | Collection of information that identifies a mobile phone number, as defined by telecom services. |
| Comentários | Telefone de contato 2 |
| Regra para o Brasil | Formato ISO: inicia com "+", seguido do código DDI do país com 1 a 4 números, caractere especial " - ", e código de área DDD, seguido do número de telefone. Exemplo: +55-6144444444. |

### Linha 26 · EmailAddress &lt;EmailAdr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | EmailAddress &lt;EmailAdr&gt; |
| Nome no Brasil | emailDiretor |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 77 caracteres alfanuméricos/especiais |
| Definição | Address for electronic mail (e-mail). |
| Comentários | E-mail de contato |
| Regra para o Brasil | Formato do email: contém "@", tamanho máximo de 77 caracteres. |

### Linha 27 · Responsibility &lt;Rspnsblty&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Responsibility &lt;Rspnsblty&gt; |
| Nome no Brasil | tipoResponsavel |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 10 caracteres alfanuméricos |
| Definição | Role of a person in an organisation. |
| Comentários | Tipo do responsável pelo participante |
| Regra para o Brasil | Deve ser preenchido com a opção: DIRETORPSP. |

### Linha 28 · &lt;ReqdModChave&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;ReqdModChave&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil | Or |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the set of elements to be modified for the party reference data. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 29 · TechnicalAddress &lt;TechAdr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | TechnicalAddress &lt;TechAdr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique technical address to unambiguously identify a party for receiving messages from the executing system. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 30 · TechnicalAddress &lt;TechAdr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | TechnicalAddress &lt;TechAdr&gt; |
| Nome no Brasil | palavraChave |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Technical address of the party is defined in a free text format. |
| Comentários | Palavra-chave para verificação de autenticidade do funcionário responsável pela gestão da Conta PI |
| Regra para o Brasil | Recomenda-se a escolha de palavra-chave que seja fácil de ser lida e compreendida por telefone. |

### Linha 31 · &lt;ReqdModCpf&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;ReqdModCpf&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil | Or} |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Specifies the set of elements to be modified for the party reference data. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 32 · MarketSpecificAttribute &lt;MktSpcfcAttr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | MarketSpecificAttribute &lt;MktSpcfcAttr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Additional attributes defined by a central security depositary for a party. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 33 · Name &lt;Nm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Name &lt;Nm&gt; |
| Nome no Brasil | nomeAtributo |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 10 caracteres alfanuméricos |
| Definição | Specifies the name of the market-specific attribute. |
| Comentários | Nome do atributo |
| Regra para o Brasil | Deve ser preenchido com a opção: CPFDIRETOR. |

### Linha 34 · Value &lt;Val&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Value &lt;Val&gt; |
| Nome no Brasil | cpfDiretor |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 11 caracteres numéricos |
| Definição | Specifies the value of the market-specific attribute. |
| Comentários | Número de inscrição CPF do Diretor estatutário ou ocupante de cargo de administração equivalente responsável pelo cumprimento das normas relativas ao SPI e à Conta PI |
| Regra para o Brasil | O CPF deve ser informado com dígito verificador, sem pontos ou traços. |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

### Linha 3 · BCB

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;SysPtyId&gt; SystemPartyIdentification<br>        &lt;PrtryId&gt; ProprietaryIdentification<br>                &lt;Issr&gt; Issuer |
| Código | BCB |
| Nome | Banco Central do Brasil |
| Descrição | Entidade Emissora da Identificação ISPB |
| Comentários |  |
| Fonte de referência | IssrCode |

### Linha 4 · INSE

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Mod&gt; Modification<br>        &lt;ScpIndctn&gt; ScopeIndication |
| Código | INSE |
| Nome | InsertNewDataSet |
| Descrição | Insert a new set of data. |
| Comentários | Registro de novos dados |
| Fonte de referência | DataModification1Code |

### Linha 5 · CONTATOPSP

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Mod&gt; Modification<br>        &lt;ReqdMod&gt; RequestedModification<br>                &lt;CtctDtls&gt; ContactDetails<br>                                &lt;ReqdModContato&gt; <br>                                                                &lt;Rspnsblty&gt; Responsibility |
| Código | CONTATOPSP |
| Nome | Funcionários responsáveis pela gestão da Conta PI de titularidade da instituição |
| Descrição | Tipo do responsável pelo participante |
| Comentários |  |
| Fonte de referência | RspnsbltyCode |

### Linha 6 · DIRETORPSP

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Mod&gt; Modification<br>        &lt;ReqdMod&gt; RequestedModification<br>                &lt;CtctDtls&gt; ContactDetails<br>                                &lt;ReqdModContato&gt; <br>                                                                &lt;Rspnsblty&gt; Responsibility |
| Código | DIRETORPSP |
| Nome | Diretor estatutário ou ocupante de cargo de administração equivalente que seja o responsável pelo |
| Descrição | Tipo do responsável pelo participante |
| Comentários |  |
| Fonte de referência |  |

### Linha 7 · CPFDIRETOR

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;Mod&gt; Modification<br>        &lt;ReqdMod&gt; RequestedModification<br>                &lt;ReqdModCpf&gt; <br>                                &lt;MktSpcfcAttr&gt; MarketSpecificAttribute<br>                                                                &lt;Nm&gt; Name |
| Código | CPFDIRETOR |
| Nome | CPF do diretor estatutário ou ocupante de cargo de administração equivalente que seja o responsável |
| Descrição | Nome do atributo específico do diretor estatutário ou ocupante de cargo de administração equivalente que seja o responsável pelo cumprimento das normas relativas ao SPI e à Conta PI |
| Comentários |  |
| Fonte de referência | NmCode |

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | reda.022&#95;msg.xml |
