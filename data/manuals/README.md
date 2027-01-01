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
da última captura disponível, baixa os PDFs e compara o conteúdo por SHA-256.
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
