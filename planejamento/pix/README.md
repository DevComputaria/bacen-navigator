# Planejamento do Pix para LexFlow e PRD as Code

Proposta para revisão de Produto, Compliance e Engenharia. O [piloto em YAML](piloto.yaml)
é um formato de trabalho local. A compatibilidade com os importadores dos dois projetos
ainda precisa ser confirmada. Nenhuma regra está aprovada para produção.

## Como separar o conteúdo

| Pergunta sobre o trecho | Destino | Exemplo |
| --- | --- | --- |
| Que conceito, papel ou relação ele define? | Vocabulário e fatos no LexFlow | PSP pagador recebe uma instrução vinculada a uma autorização |
| Quem deve, pode ou está proibido de fazer algo, em quais condições? | Regra SBVR candidata | Rejeitar valor superior ao máximo de uma autorização variável |
| Como o produto cumpre e demonstra essa decisão? | PRD as Code | Ler o valor da pain.013, impedir agendamento, responder e testar o limite |
| Qual é o formato aceito pela integração? | Contrato referenciado pelo PRD | XSD, namespace, cardinalidade, XML, códigos de resposta |
| O trecho é exemplo, FAQ, recomendação ou histórico? | Evidência para revisão | Reenvio recomendado pelo guia após ausência de resposta |

Um trecho pode alimentar os dois destinos. A condição de negócio recebe um ID estável.
O PRD referencia esse ID e especifica comportamento observável. Versão e vigência
ficam associadas à evidência. Uma mudança de layout pode exigir novo teste de contrato
sem alterar a regra de negócio.

## Mapa do acervo

| Fonte | LexFlow | PRD as Code |
| --- | --- | --- |
| [Regulamento Pix](../../data/pix/normas/resolucao-bcb-1/normativa.md), Regulamento SPI (Res. 195) | Papéis, elegibilidade, responsabilidades e liquidação | Jornadas por participante, estados, conciliação e evidências |
| [Manuais](../../data/manuals/index.json) I e IV | Condições obrigatórias de uso da marca e experiência | Telas, textos, acessibilidade e critérios visuais |
| II, III e IX | Iniciação, autorização, transições permitidas, prazos e exceções | QR Code, orquestração, relógios, respostas e tratamento de falhas |
| V a VIII e DRTs | Responsabilidades e controles exigidos | Redes, segurança, interfaces, testes de integração e migração |
| X e XI, Res. 507 (XII) | Chaves, fraude, recuperação, disputas e penalidades | Processos operacionais, filas, dossiês e trilha de auditoria |
| Guia e FAQ do Pix Automático | Termos e interpretações a confrontar com a norma | Cenários, exemplos, testes de borda e dúvidas |
| [SPI 5.13.2](../../data/spi/5.13.2/manifest.yaml) | Predicados das regras brasileiras e significado dos domínios | XSD, multiplicidades, mensagens, exemplos e regressão por versão |
| [DICT 2.13.0](../../data/dict/2.13.0/README.md) | Elegibilidade, conflitos, prazos e transições por operação | Endpoints, autenticação, assinatura, idempotência, erros e políticas |

### Triagem dos 22 atos do índice Pix

Agrupamento por assunto para definir responsáveis. Conferir o [índice de atos](../../data/pix/index.json)
e a redação aplicável à data do evento antes de formalizar cada dispositivo.

| Frente | Resoluções BCB | IN BCB | Primeiro resultado |
| --- | --- | --- | --- |
| Arranjo, adesão, homologação e saída | 1 | 511, 508, 243, 76 | Matriz de papéis e pré-requisitos |
| Capital, liquidez e liquidação | 195, 175 | 748, 16 | Condições por tipo de instituição |
| Pagamentos, limites e dispositivos | — | 513, 512, 491 | Tabelas de decisão e casos de fronteira |
| Incidentes e prestação de informações | — | 412, 32 | Gatilho, destinatário, prazo e comprovante |
| Tarifas, saque, troco e serviços | 19 | 313, 199, 198, 192 | Elegibilidade, cálculo e divulgação |
| Penalidades | 507 | 183 | Infração, procedimento e prazo de correção |
| Histórico | — | 200 | Revogada no índice. Reter para reconstrução histórica |

## Sequência de entrega proposta

1. **Preparar a evidência.** Compliance identifica artigo, inciso, redação,
   vigência, exceções e papel afetado. Engenharia registra hash, versão e localização.
   Reutilizar as tags dos manuais e adaptar o [contrato de proveniência](../../docs/provenance/README.md),
   hoje restrito às RC 16 e 17. A IN 513 contém redações sucessivas do art. 6º,
   § 1º, V. Evitar ativar ambas. Manter edições futuras em cenários separados.
2. **Validar dois pilotos.** Produto revisa os exemplos do YAML com Compliance.
   Engenharia confere os contratos e transforma cada aceite em teste. Saída esperada
   de cada piloto inclui um caso que aciona a regra e um que não a aciona.
3. **Completar os fluxos.** Expandir Pix Automático para os demais impedimentos,
   cancelamento e prazos. Depois modelar chaves e reivindicações, liquidação direta
   e indireta, devolução e MED. Separar acesso ao DICT de participação no SPI.
   No MED, cruzar art. 78-N, Manual X capítulo 20, FundsRecovery e pacs.008/004.
   Revisar as [lacunas das políticas](../../data/dict/2.13.0/backlog.md) antes de parametrizar limites.
4. **Escalar com controle de mudança.** O CI proposto verifica IDs, referências,
   hashes, cobertura por teste e intervalos de vigência. Mudança de fonte abre
   revisão dos itens dependentes. Publicação exige decisão de Compliance sobre
   aplicabilidade, aceite de Produto e testes de Engenharia aprovados.

Medir separadamente dispositivos triados, regras aprovadas com fonte válida,
requisitos vinculados e casos executados. Um arquivo extraído não equivale
a uma regra revisada. Registrar exclusões e respectivos motivos.
