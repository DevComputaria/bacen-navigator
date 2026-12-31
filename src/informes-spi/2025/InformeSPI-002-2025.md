# Informe SPI 002/2025

2025-04-10 · [PDF no BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/informesspi/InformeSPI-002-2025.pdf)

# Informe SPI - 002/2025, de 10/4/2025

# O Banco Central do Brasil comunica:

O leiaute do arquivo com a **relação de participantes diretos e indiretos do SPI** cadastrados em ambiente de produção, de que tratou o [<u>**Informe SPI - 012/2021**</u>](https://www.bcb.gov.br/content/estabilidadefinanceira/informesspi/InformeSPI-012-2021.pdf), será alterado para incluir o **CNPJ** da instituição participante do SPI. O arquivo, com codificação em UTF-8 e no formato .csv, é formado por um cabeçalho, na primeira linha, e cada instituição participante do SPI aparece em uma linha própria subsequente. As colunas que formam cada linha, **separadas por ";" (ponto e vírgula),** estarão, nesta ordem:

1. Participante = ISPB da instituição. Formato: 8 caracteres numéricos
2. **CNPJ = CNPJ da instituição. Formato: 14 caracteres sem formatação, conforme regra definida no Catálogo de Mensagens**
3. nomeParticipante = nome da instituição. Formato: máximo 255 caracteres alfanuméricos
4. nomeReduzidoParticipante = nome reduzido da instituição. Formato: máximo 60 caracteres alfanuméricos
5. modalidadeParticipacaoPix = modalidade de Participação no Arranjo PIX. Conforme domínio constante da mensagem camt.014 do Catálogo de Mensagens
6. tipoParticipanteSpi = tipo de participação no SPI. Conforme domínio constante da mensagem camt.014 do Catálogo de Mensagens
7. dataHoraInicioOperacaoSpi = data e horário de início de operação da instituição no SPI para fins de liquidação de ordens de pagamentos instantâneos (Pix) e, no caso de participantes diretos, para as demais movimentações na Conta PI (formato padrão UTC: YYYY-MM-DD'T'hh:mm:ss.sss'Z'). O exemplo em anexo deve ser utilizado pelas instituições para preparar seus sistemas para a nova versão do arquivo que estará disponível para uso a partir do dia **24 de abril de 2025**. O link para download do arquivo, atualizado diariamente às 6h da manhã, continuará sendo o mesmo divulgado anteriormente: [<u>https://www.bcb.gov.br/content/estabilidadefinanceira/spi/participantes-spi-</u>](https://www.bcb.gov.br/content/estabilidadefinanceira/spi/participantes-spi-AAAAMMDD.csv) [<u>**AAAAMMDD**</u>](https://www.bcb.gov.br/content/estabilidadefinanceira/spi/participantes-spi-AAAAMMDD.csv)[<u>.csv</u>](https://www.bcb.gov.br/content/estabilidadefinanceira/spi/participantes-spi-AAAAMMDD.csv)

onde:

- AAAA = ano;
- MM = mês; e
- DD = o dia corrente.

DEBAN - Departamento de Operações Bancárias e de Sistema de Pagamentos <u>Email:</u> [<u>**spi@bcb.gov.br**</u>](mailto:spi@bcb.gov.br)

## Imagens do informe

![Página 1, imagem 1](assets/InformeSPI-002-2025/p001-001.png)

![Página 1, imagem 2](assets/InformeSPI-002-2025/p001-002.png)

![Página 1, imagem 3](assets/InformeSPI-002-2025/p001-003.png)
