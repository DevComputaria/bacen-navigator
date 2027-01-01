# Acervo técnico do BCB

O [índice geral](index.json) lista os PDFs da captura mais recente de
[Comunicação eletrônica de dados](https://www.bcb.gov.br/estabilidadefinanceira/comunicacaodados).
A mesma URL pode aparecer em diferentes seções do site. Cada documento preserva
essas referências e mantém uma única cópia do PDF. O acervo fica fora de
`src/` e do artefato do GitHub Pages.

## Como usar um capítulo

1. Localize o documento pelo nome, grupo e versão em `index.json`. Siga o
   caminho de `index` para abrir o índice específico.
2. Examine `references`, `url` e `sha256`. Confirme no PDF a versão impressa e
   a vigência aplicável. Um nome no catálogo pode divergir da capa.
3. Em `chapters`, abra `path`. Os caminhos do índice individual são relativos
   ao diretório do documento. Cada capítulo inclui `id`, título, páginas
   físicas inicial e final, hash do Markdown, seções e referências a imagens.
4. Use `sections[].line` e `pages[].line` para localizar a evidência no Markdown
   (linhas e páginas começam em 1). `sections[].y` indica a posição vertical
   do destino do sumário, em pontos. Uma mesma página pode conter trechos
   de dois capítulos. Os links de página apontam para `original.pdf`.
5. Consulte `review` e [a fila de figuras](review.json). Uma página sem texto
   nativo pode ser uma página em branco. O extrator não usa OCR. A ordem de
   leitura de tabelas, colunas, cabeçalhos, notas e trechos no mesmo bloco
   precisa de conferência com o PDF.

Exemplo de leitura do [Manual das Interfaces de Comunicação](manual-das-interfaces-de-comunicacao-1-12-577d8e7c/index.json)
e do [capítulo ICOM](manual-das-interfaces-de-comunicacao-1-12-577d8e7c/chapters/ch-005.md).

## Etapa futura de SBVR

Para cada versão, comece por um capítulo. Separe definições e fatos das
obrigações, permissões e proibições. Registre os atores, condições, exceções
e prazos com o trecho literal e sua localização. Uma referência reproduzível
combina o hash do PDF, hash do capítulo, página física, intervalo de linhas e
commit do acervo. O identificador ordinal do capítulo pode mudar em uma revisão.

Mantenha os candidatos a regras fora dos arquivos gerados. Compare com o PDF
antes da aprovação, incluindo as tabelas e figuras citadas. Este job não
produz regras SBVR nem determina a vigência dos documentos.

## Figuras

O índice `images` registra caminho, dimensões, hash dos pixels e páginas.
Imagens raster são exportadas em PNG. Para fluxos vetoriais detectados pelo
texto e pelos desenhos da página, guarda-se também a página renderizada.
A detecção é heurística e pode incluir uma página de referência a um fluxo.

A pasta `diagrams/` contém transcrições interpretativas em Mermaid e links
para os originais. Elas também aparecem no Markdown do capítulo. As
transcrições resumem os desenhos e podem omitir detalhes ou exceções.

Para adicionar uma transcrição, abra a figura pela fila de revisão, confira
as setas e os participantes no original e cadastre `source` e `mermaid` em
`scripts/manuals/diagrams.json`, usando `pixel_sha256` como chave.
Reprocesse com `--offline --force`. Uma imagem alterada não herda a
transcrição anterior. Ícones e fundos recorrentes podem ficar fora da fila.

## Operação

A Action **Arquivar manuais do BCB** está agendada diariamente às 09h25
de Brasília e permite execução manual na main. Lê `src/communications.json`
da última captura disponível e consulta cada PDF usando HTTP condicional.

O arquivo `http.json` associa URL, ETag, Last-Modified e SHA-256 do PDF.
Antes da consulta, o job confere a cópia local. Se estiver íntegra, envia
`If-None-Match` com o ETag ou, na ausência dele, `If-Modified-Since`.
Com HTTP 304, reutiliza o arquivo sem transferir o corpo do PDF, inclusive
no reprocessamento manual. Na primeira coleta, se faltar um validador ou
se a cópia local estiver danificada, baixa o PDF novamente.

Com HTTP 200, o SHA-256 confirma se o conteúdo mudou. Se apenas o ETag
mudou, o job atualiza o validador e preserva os capítulos. Um PDF novo
ou alterado passa pela extração e validação antes de substituir a cópia
anterior. O resumo da Action lista PDFs e capítulos alterados para consulta
no diff do commit. A detecção remota depende de o BCB atualizar os validadores.
Use curl 7.84 ou posterior para acessar os cabeçalhos com `%header`.

Não coleta ZIP, planilhas ou arquivos do Word. A extração usa PyMuPDF para
ler os destinos do sumário, a posição do texto e as figuras. Sem sumário
clicável, tenta os marcadores do PDF e, em último caso, registra um único
capítulo pendente de revisão.

Execute a partir da raiz com Python 3.12 em um ambiente virtual.

```bash
python3 -m pip install -r scripts/manuals/requirements.txt
python3 scripts/update_manuals.py
python3 -m unittest discover -s scripts/manuals -v
```

Para validar o acervo local sem baixar os PDFs, use `--offline`.
Use `--force` ao alterar o conversor. Os arquivos gerados são substituídos
após a validação do documento. Em caso de erro o job falha antes do commit.
A Action versiona apenas `data/manuals/`. Alterações na mesma URL preservam
o histórico no Git. Documentos retirados do catálogo deixam o índice ativo,
mas seus diretórios anteriores permanecem no repositório.

## Tags de correlação para o LexFlow

O [catálogo de correlação v1](lexflow/v1/catalog.json) aponta para um arquivo
JSON Lines por documento. Cada linha representa um capítulo, seção ou bloco
de texto extraído. Esta extensão para manuais segue a separação de identidade
e revisão da [proveniência regulatória](../../docs/provenance/README.md).
O contrato das resoluções continua independente.

Para localizar o capítulo de fluxos nas versões 5.12 e 5.13 do volume VI,
execute na raiz do repositório

```bash
python3 scripts/export_manual_tags.py --tag 'bcb:manual:catalogo-sfn-vi#fluxos-de-operacoes'
```

Para localizar o trecho sobre os endpoints da API do SPI no Manual das
Interfaces de Comunicação, use

```bash
python3 scripts/export_manual_tags.py \
  --tag 'bcb:manual:interfaces-comunicacao#icom-interface-de-comunicacao-do-spi/api/p-17d73e7695876de5d8210179' \
  --revision 913d7f0a8274c1e86aa7b3990021a83fb5a20fb003c85414af71b42ecb779fa9
```

| Campo | Uso pelo consumidor |
| --- | --- |
| `documentId` | Família e volume sem versão. Uma família ainda não catalogada recebe uma identidade própria. |
| `documentKey` | Diretório da publicação no acervo. |
| `revision` | SHA-256 dos bytes do PDF. |
| `tag`, `parent` | Caminho lógico e vínculo hierárquico. |
| `chapter`, `page`, `line` | Localização no índice, no PDF físico e no Markdown. |
| `span` | Intervalo semiaberto de pontos de código Unicode no capítulo, começando em zero. |
| `sha256` | Hash SHA-256 dos bytes UTF-8 do trecho exato do Markdown, incluindo quebras internas. |
| `ambiguous`, `occurrence` | Identificam repetições no documento. A ordem só tem significado dentro da revisão. |

O LexFlow deve guardar a tag, o commit do acervo, a chave do documento,
a revisão do PDF, o hash do capítulo e o hash do trecho. Guarde também a
ocorrência se houver repetição. Use `--occurrence N` com `--revision` para
selecioná-la. A consulta retorna uma lista e confere os hashes. Para recuperar
uma versão substituída na mesma URL, consulte o commit guardado.

Títulos são normalizados sem o número inicial da seção. O sufixo de parágrafo
usa os primeiros 24 dígitos hexadecimais do SHA-256 do texto em NFC com espaços
normalizados. Uma quebra de linha ou inserção de outro bloco não muda a tag
de um trecho único. Alterações de redação, título ou hierarquia podem mudar a
tag e exigem revisão. A mesma tag não implica equivalência normativa.
Blocos podem conter tabelas e cabeçalhos. Imagens, diagramas Mermaid e
marcadores de página ficam fora dos parágrafos candidatos.

A Action exporta e verifica os índices após a coleta. Para reproduzir localmente

```bash
python3 scripts/export_manual_tags.py
python3 scripts/export_manual_tags.py --check
```
