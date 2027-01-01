# camt.014 · Catálogo SPI 5.13.2

[Planilha original](../xlsx/CAMT014.xlsx) · [YAML](camt.014.yaml) · [Manifesto](../manifest.yaml)

ISO 20022 `camt.014.001.04`

[XSD SPI 1.6](../xsd/camt.014.spi.1.6.xsd)

## camt.014

### Linha 2 · &lt;RtrMmb&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 0.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;RtrMmb&gt; |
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
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Common business identification for the message. |
| Comentários | cabeçalho |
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
| Definição | Definition: Point to point reference, as assigned by the instructing party, and sent to the next party in the chain to unambiguously identify the message.<br>Usage: The instructing party has to make sure that MessageIdentification is unique per instructed partyfor a pre-agreed period. |
| Comentários | Identificação de cada mensagem |
| Regra para o Brasil | Deve ser preenchido no formato padrão Mxxxxxxxxkkkkkkkkkkkkkkkkkkkkkkk (32 caracteres; case sensitive, isso é, diferencia letras maiúsculas e minúsculas). Considerando que:<br>- M: fixo (1 caractere); <br>- xxxxxxxx:  ISPB do emissor da mensagem  (8 caracteres alfanuméricos &#91;0-9A-Z&#93;{8});<br>- kkkkkkkkkkkkkkkkkkkkkkk:  23 caracteres alfanuméricos &#91;a-z&#124;A-Z&#124;0-9{23}&#93;;<br>O participante direto do SPI deve garantir que o &lt;MsgId&gt; gerado por ele seja único, não se repetindo em qualquer outra mensagem enviada ao sistema. |

### Linha 5 · CreationDateTime &lt;CreDtTm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | CreationDateTime &lt;CreDtTm&gt; |
| Nome no Brasil | dataHoraCriacaoParaEmissao |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | DateTime |
| Tamanho no Brasil | YYYY-MM-DD'T'hh:mm:ss.sss'Z' |
| Definição | Date and time at which the message was created. |
| Comentários | Data e hora de criação da mensagem pelo sistema de liquidação durante o processo de emissão ao participante. |
| Regra para o Brasil | Deve ser preenchido no formato padrão UTC (YYYY-MM-DD'T'hh:mm:ss.sss'Z') |

### Linha 6 · ReportOrError &lt;RptOrErr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | ReportOrError &lt;RptOrErr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Reports on members. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 7 · ReportOrError &lt;Rpt&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | ReportOrError &lt;Rpt&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Reports on members. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 8 · MemberIdentification &lt;MmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | MemberIdentification &lt;MmbId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique and unambiguous identification of a member within a system, assigned using the member identification scheme of the system. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 9 · &lt;ClrSysMmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;ClrSysMmbId&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Information used to identify a member within a clearing system. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 10 · MemberIdentification &lt;MmbId&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | MemberIdentification &lt;MmbId&gt; |
| Nome no Brasil | participante |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 8 caracteres alfanuméricos |
| Definição | Identification of a member of a clearing system. |
| Comentários | Identificação do participante registrado ou descontinuado junto ao SPI. |
| Regra para o Brasil | Preenchido com ISPB do participante incluído ou excluído. |

### Linha 11 · MemberOrError &lt;MmbOrErr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | MemberOrError &lt;MmbOrErr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Reports either on a member or a business error. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 12 · Member &lt;Mmb&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Member &lt;Mmb&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Requested member data when found in the system. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 13 · Name &lt;Nm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Name &lt;Nm&gt; |
| Nome no Brasil | nomeReduzidoParticipante |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | Máximo 140 caracteres alfanuméricos. |
| Definição | Word by which something is called or known or the family name of a person. |
| Comentários | Nome reduzido do participante do SPI |
| Regra para o Brasil | Preenchido com o nome reduzido do participante do SPI, que deve ser utilizado pelos demais participantes para inclusão ou exclusão em seus respectivos sistemas. |

### Linha 14 · &lt;RtrAdr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;RtrAdr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Physical/logical address belonging to a member, segregated from its main address that is used for normal operations. The fund return address is used to route messages that require specific attention/exception handling, for example returns or rejects. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 15 · &lt;Othr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | &lt;Othr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unique identification of an agent, as assigned by an institution, using an identification scheme. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 16 · Identification &lt;Id&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 7.0 |
| Nome do Elemento &lt;XML Tag&gt; | Identification &lt;Id&gt; |
| Nome no Brasil | cnpjDoParticipante |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 14 caracteres alfanuméricos |
| Definição | Unique and unambiguous identification of a financial institution. |
| Comentários | Identificação CNPJ do participante registrado ou descontinuado. |
| Regra para o Brasil | Preenchido com o CNPJ do participante incluído ou excluído. |

### Linha 17 · Type &lt;Tp&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Type &lt;Tp&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Nature of the relationship a member has with a system. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 18 · Code &lt;Cd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Code &lt;Cd&gt; |
| Nome no Brasil | tipoParticipanteSpi |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | System member type, in a coded form. |
| Comentários | Tipo de participante do SPI |
| Regra para o Brasil | Preenchido com uma das opções estabelecidas na tabela de domínios. |

### Linha 19 · Status &lt;Sts&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 5.0 |
| Nome do Elemento &lt;XML Tag&gt; | Status &lt;Sts&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Status of a member in a system, for example enabled or deleted. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 20 · Code &lt;Cd&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 6.0 |
| Nome do Elemento &lt;XML Tag&gt; | Code &lt;Cd&gt; |
| Nome no Brasil | situacaoParticipante |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | System member status, in a coded form. |
| Comentários | Status do participante no SPI. |
| Regra para o Brasil | Preenchido com uma das opções estabelecidas na tabela de domínios. |

### Linha 21 · PartyRoleIdentificationSD1V01 &lt;PtyRoleIdSD1&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 1.0 |
| Nome do Elemento &lt;XML Tag&gt; | PartyRoleIdentificationSD1V01 &lt;PtyRoleIdSD1&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..&#42;&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Unambiguous reference to the location where the supplementary data must be inserted in the message instance.  In the case of XML, this is expressed by a valid XPath. |
| Comentários |  |
| Regra para o Brasil | Uso do campo Supplementarydata |

### Linha 22 · FullLegalName &lt;FullLglNm&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | FullLegalName &lt;FullLglNm&gt; |
| Nome no Brasil | nomeCompletoParticipante |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | Text |
| Tamanho no Brasil | 350 caracteres alfanuméricos |
| Definição | Name by which a party is known and which is usually used to identify that party. |
| Comentários | Nome completo do participante do SPI. |
| Regra para o Brasil | Preenchido com o nome completo do participante do SPI. |

### Linha 23 · RolePlayer &lt;RolePlyr&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 2.0 |
| Nome do Elemento &lt;XML Tag&gt; | RolePlayer &lt;RolePlyr&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;0..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Type of entity that plays a specific role in a specific context. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 24 · PartyRole &lt;PtyRole&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 3.0 |
| Nome do Elemento &lt;XML Tag&gt; | PartyRole &lt;PtyRole&gt; |
| Nome no Brasil |  |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | ± |
| Tamanho no Brasil |  |
| Definição | Choice between a code and or a data source scheme to determine the role of the party. |
| Comentários |  |
| Regra para o Brasil |  |

### Linha 25 · Proprietary &lt;Prtry&gt;

| Coluna | Valor |
| --- | --- |
| Nível | 4.0 |
| Nome do Elemento &lt;XML Tag&gt; | Proprietary &lt;Prtry&gt; |
| Nome no Brasil | modalidadeParticipacaoPix |
| Mult. ISO | &#91;1..1&#93; |
| Mult. Brasil | &#91;1..1&#93; |
| OR Brasil |  |
| Tipo Base | CodeSet |
| Tamanho no Brasil | 4 caracteres alfanuméricos |
| Definição | Role expressed as a proprietary code. |
| Comentários | Modalidade de participação no Pix. |
| Regra para o Brasil | Preenchido com as opções estabelecidas na tabela de domínios. |

## Tabela de Domínios

Mensagem ISO 20022 · Domínio para o Brasil

### Linha 3 · DRCT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RptOrErr&gt; ReportOrError<br>        &lt;Rpt&gt; ReportOrError<br>                &lt;MmbOrErr&gt; MemberOrError<br>                                &lt;Mmb&gt; Member<br>                                                                &lt;Tp&gt; Type<br>                                                                                                                                &lt;Cd&gt; Code |
| Código | DRCT |
| Nome | Direct |
| Descrição | Member has full rights in the system. In principle, this membership status entails financial responsibility for its own operations and sponsored members' operations submitted to the system. |
| Comentários | Participante direto do SPI (titular de conta PI) |
| Fonte de referência | ExternalSystemMemberType1Code |

### Linha 4 · IDRT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RptOrErr&gt; ReportOrError<br>        &lt;Rpt&gt; ReportOrError<br>                &lt;MmbOrErr&gt; MemberOrError<br>                                &lt;Mmb&gt; Member<br>                                                                &lt;Tp&gt; Type<br>                                                                                                                                &lt;Cd&gt; Code |
| Código | IDRT |
| Nome | Indirect |
| Descrição | Member has limited rights in the system specifications. In principle, this membership status entails no financial responsibility for its operations submitted to the system. |
| Comentários | Participante indireto do SPI |
| Fonte de referência |  |

### Linha 5 · DLTD

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RptOrErr&gt; ReportOrError<br>        &lt;Rpt&gt; ReportOrError<br>                &lt;MmbOrErr&gt; MemberOrError<br>                                &lt;Mmb&gt; Member<br>                                                                &lt;Sts&gt; Status<br>                                                                                                                                &lt;Cd&gt; Code |
| Código | DLTD |
| Nome | Deleted |
| Descrição | Member is no longer live on the system. |
| Comentários | Exclusão  ou Suspensão de participante no SPI |
| Fonte de referência | MemberStatus1Code |

### Linha 6 · ENBL

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;RptOrErr&gt; ReportOrError<br>        &lt;Rpt&gt; ReportOrError<br>                &lt;MmbOrErr&gt; MemberOrError<br>                                &lt;Mmb&gt; Member<br>                                                                &lt;Sts&gt; Status<br>                                                                                                                                &lt;Cd&gt; Code |
| Código | ENBL |
| Nome | Enabled |
| Descrição | Member is live on the system. |
| Comentários | Inclusão ou Reativação de participante no SPI |
| Fonte de referência |  |

### Linha 7 · GOVE

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtyRoleIdSD1&gt; PartyRoleIdentificationSD1V01<br>        &lt;RolePlyr&gt; RolePlayer<br>                &lt;PtyRole&gt; PartyRole<br>                                &lt;Prtry&gt; Proprietary |
| Código | GOVE |
| Nome | Ente Governamental |
| Descrição | Entidade ligada ao governo federal. |
| Comentários |  |
| Fonte de referência | ProprietaryType |

### Linha 8 · ITUS

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtyRoleIdSD1&gt; PartyRoleIdentificationSD1V01<br>        &lt;RolePlyr&gt; RolePlayer<br>                &lt;PtyRole&gt; PartyRole<br>                                &lt;Prtry&gt; Proprietary |
| Código | ITUS |
| Nome | Instituição Usuária |
| Descrição | Instituição financeira ou a instituição de pagamento autorizada a funcionar pelo Banco Central do Brasil que tenha como objetivo exclusivo, no âmbito do Pix, realizar transações para pagamentos ou recebimentos decorrentes, exclusivamente, de obrigações e de direitos próprios. |
| Comentários |  |
| Fonte de referência |  |

### Linha 9 · LESP

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtyRoleIdSD1&gt; PartyRoleIdentificationSD1V01<br>        &lt;RolePlyr&gt; RolePlayer<br>                &lt;PtyRole&gt; PartyRole<br>                                &lt;Prtry&gt; Proprietary |
| Código | LESP |
| Nome | Liquidante Especial |
| Descrição | Instituição financeira ou a instituição de pagamento autorizada a funcionar pelo Banco Central do Brasil que, no âmbito do Pix, tenha como objetivo exclusivo prestar serviço de liquidação para outros participantes, não ofertando envio ou recebimento de um Pix a usuários finais; que atenda aos requisitos para atuar como participante liquidante no SPI; e que não se enquadre no critério de obrigatoriedade de participação no Pix. |
| Comentários |  |
| Fonte de referência |  |

### Linha 10 · PDCT

| Coluna | Valor |
| --- | --- |
| Message Element | &lt;PtyRoleIdSD1&gt; PartyRoleIdentificationSD1V01<br>        &lt;RolePlyr&gt; RolePlayer<br>                &lt;PtyRole&gt; PartyRole<br>                                &lt;Prtry&gt; Proprietary |
| Código | PDCT |
| Nome | Provedor de Conta Transacional |
| Descrição | Instituição financeira ou a instituição de pagamento que oferte conta de depósito ou conta de pagamento pré-paga ao usuário final, inclusive instituição de pagamento não sujeita a autorização de funcionamento pelo Banco Central do Brasil. |
| Comentários |  |
| Fonte de referência |  |

## Exemplos

| Linha | Nome |
| ---: | --- |
| 2 | camt.014&#95;msg.xml |
