# Catálogo de mensagens do SPI

O [manifesto 5.13.2](5.13.2/manifest.yaml) identifica o
[ZIP oficial](https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/Catalogos/spi.5.13.2.zip),
os hashes SHA-256 do pacote e dos arquivos originais, os exemplos e as versões.
O catálogo de 02/10/2026 reúne 27 mensagens e o cabeçalho compartilhado
`head.001`, incorporado nos XSD. O esquema de assinatura está separado.

## Planilhas em Markdown

Cada XLSX de mensagem tem um Markdown em [mensagens](5.13.2/mensagens/).
O manifesto lista o arquivo em `markdown` e os nomes das abas em `abas`.
Cada seção segue a ordem do Excel e conserva a numeração das linhas.
A tabela de domínios repete o elemento nas linhas de continuação.
Veja [pacs.008](5.13.2/mensagens/pacs.008.md) e os três layouts CSV
adicionais em [camt.052](5.13.2/mensagens/camt.052.md).

## Como rastrear uma regra

Em [pacs.002](5.13.2/mensagens/pacs.002.yaml), a linha 14 da aba
`Tabela de Domínios` associa AG01 a `TxInfAndSts/StsRsnInf/Rsn/Cd`.
A [página 89 das notas](5.13.2/NotasDeVersao.pdf#page=89) registra a inclusão
na versão SPI 1.18. O tipo ISO é `pacs.002.001.10`. Consulte também o
[comparativo com 5.13.1](5.13.2/alteracoes.yaml) e o
[histórico em Markdown](5.13.2/historico.md).

Use o identificador do YAML, a aba e a linha para citar uma evidência.
Em `campos`, a aba tem o nome da mensagem. O campo `caminho` segue os níveis
da planilha. O campo `xml` é relativo à raiz da mensagem dentro de Document
ou à raiz AppHdr. Grupos do esquema sem elemento próprio têm `xml` nulo.
Os domínios preservam a descrição original e apontam para o caminho XML,
incluindo atributos como `@Ccy`. As demais abas preservam linhas e colunas.

O [mapa de fluxos](5.13.2/fluxos.yaml) relaciona mensagens, tags de capítulos
do LexFlow e normas. São referências iniciais para revisão. A ordem da lista
não determina a sequência do fluxo nem a obrigatoriedade de uma mensagem.

## Reprodução

Na raiz do repositório, use Python 3.12 e os comandos abaixo.
Omitir `--zip` baixa o pacote do BCB. O extrator está fixado na versão 5.13.2.

```sh
python3 -m pip install -r scripts/catalogo_spi/requirements.txt
python3 scripts/catalogo_spi/extract.py --zip /tmp/spi.zip
python3 -m unittest scripts.catalogo_spi.test_catalog
```

A extração recria os arquivos derivados e preserva o mapa de fluxos
curado separadamente. Os testes verificam os originais, as planilhas,
os caminhos nos esquemas, a alteração da versão e os vínculos do mapa.
