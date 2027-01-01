# BACEN Navigator 🏦

Um navegador visual de normativas do Banco Central do Brasil, inspirado no [MITRE ATT&CK Navigator](https://github.com/mitre/attack-navigator). Os dados resumidos e os textos integrais são atualizados automaticamente a partir das APIs oficiais do BCB.

![BACEN Navigator](https://img.shields.io/badge/version-1.0-blue)
![Anos](https://img.shields.io/badge/anos-2025--2027-orange)

## 📋 Sobre

O BACEN Navigator é uma ferramenta de visualização interativa para explorar e navegar pelas normativas do Banco Central do Brasil. A interface permite visualizar, filtrar, pesquisar e consultar o texto detalhado das normativas.

## ✨ Funcionalidades

### Visualizações

- **📊 Matriz**: Visualização em grid organizada por tipo de normativa e mês
- **📋 Lista**: Tabela com todas as normativas ordenadas por data
- **📅 Timeline**: Visualização cronológica das normativas

### Filtros

- 🔍 **Busca por texto**: Pesquise no nome e descrição
- 📌 **Tipo de normativa**: Resolução CMN, Resolução BCB, Instrução Normativa BCB
- 📆 **Mês**: Filtre por mês de publicação

### Interações

- 🖱️ Clique em uma célula para ver detalhes
- 👆 Hover para ver resumo rápido
- 🔗 Links diretos para as normativas no site do BCB
- 📥 Exportação dos dados filtrados em JSON

## 🚀 Como Usar

### Opção 1: Servidor Local (Python)

```bash
cd bacen-navigator
python3 scripts/build_site.py
python3 -m http.server 8080 --directory dist
```

Acesse: <http://localhost:8080>

### Opção 2: Servidor Local (Node.js)

```bash
cd bacen-navigator
npx serve dist
```

### Opção 3: Live Server (VS Code)

Gere `dist` com `python3 scripts/build_site.py` e abra `dist/index.html` com a extensão Live Server.

## 📁 Estrutura do Projeto

```text
bacen-navigator/
├── src/                 # Aplicação e índices resumidos
├── docs/                # Textos completos, índice e snapshots do feed
├── scripts/             # Conversão, extração, validação e build
├── tests/               # Testes automatizados do pipeline
└── .github/workflows/   # Atualização automática e publicação
```

## 🎨 Tipos de Normativas

| Tipo | Cor | Descrição |
|------|-----|-----------|
| **Resolução CMN** | 🟢 Verde | Conselho Monetário Nacional |
| **Resolução BCB** | 🔵 Azul | Banco Central do Brasil |
| **Instrução Normativa BCB** | 🟣 Roxo | Instruções normativas do BCB |
| **Resolução Conjunta** | 🟠 Laranja | Normas publicadas conjuntamente |
| **Outros** | ⚪ Cinza | Demais tipos encontrados no feed |

## 📊 Estatísticas (2025)

- **Total de normativas**: 287

## 🛠️ Tecnologias

- HTML5
- CSS3 (CSS Variables, Flexbox, Grid)
- JavaScript ES6+ (Vanilla JS)
- Font Awesome (ícones)
- Google Fonts (Roboto)

## 📝 Fonte dos Dados

Os dados são extraídos dos feeds RSS do Banco Central do Brasil:

- URL Base: <https://www.bcb.gov.br/>
- Categoria: Normativos

## Manuais e avisos do BCB

Consulte o [acervo técnico por capítulo](data/manuals/README.md) para obter PDFs, Markdown, figuras e índices destinados à análise SBVR.

A Action `Monitorar manuais e avisos do BCB` consulta diariamente às 08h40
de Brasília a [página de comunicação eletrônica do BCB](https://www.bcb.gov.br/estabilidadefinanceira/comunicacaodados).
Também é possível executar a Action manualmente na main.

- **Manuais e documentos** reúne nomes e links por seção e versão. Um mesmo
  documento pode aparecer em mais de uma seção.
- **Próximos avisos** apresenta os prazos de hoje em diante abaixo do quadro,
  em ordem cronológica e independentemente do ano das normativas.
- O alerta no Navigator mostra a última mudança detectada e abre os detalhes.
  Uma alteração de nome, endereço ou data aparece como remoção e inclusão.
  A primeira coleta estabelece a referência. Coletas idênticas mantêm a data
  da última mudança e não geram novos alertas.

O script `python3 scripts/update_communications.py` registra uma captura
estruturada por dia em `data/communications/AAAA/AAAA-MM-DD.json`.
O histórico Git preserva revisões do mesmo dia. O site lê a captura mais
recente e a última diferença em `src/communications.json`.
A coleta acompanha as informações da página. Substituições de arquivos que
mantêm o mesmo nome e endereço não são detectadas.

O coletor registra prazos das versões do Catálogo SFN e guarda avisos sem
data definida fora da agenda. Novos tipos de aviso podem usar os mesmos
campos `kind`, `name`, `date` (AAAA-MM-DD) e `url`, com `version` e
`reference` opcionais. Execute `python3 -m unittest discover -s tests` para
verificar o processamento e a comparação entre capturas.

## Informes SPI e STR

Abra **Informes SPI** ou **Informes STR** acima da matriz para consultar o ano selecionado.
Cada registro oferece o PDF no Banco Central, a cópia arquivada,
o Markdown e uma galeria das imagens extraídas, quando disponíveis.
Os informes ficam separados dos filtros, contagens e exportações de normativas.

A Action `Atualizar Informes SPI e STR` roda às 22h35 UTC (19h35 de Brasília)
e aceita execução manual na main. Consulta os catálogos públicos do BCB para
o ano corrente e o anterior, inclusive os [Informes STR](https://www.bcb.gov.br/estabilidadefinanceira/str).
Somente PDFs entram na coleta. Para cadastrar uma URL adicional do SPI,
adicione em `scripts/spi/links.json` a chave do ano, contendo um objeto com
o número sem zeros à esquerda como chave e a URL pública do PDF do BCB como valor.

Para coletar o STR com Python 3.12, Node 24 e Tesseract em português
(pacote `tesseract-ocr-por` no Ubuntu), execute

```bash
npm ci --prefix scripts/spi --ignore-scripts
python3 -m pip install -r scripts/spi/requirements.txt
python3 scripts/update_spi.py --series STR --year 2026
python3 -m unittest discover -s tests
```

Sem argumentos, o script coleta as duas séries. O LiteParse lê a camada de
texto e recorre ao OCR quando ela está vazia ou é muito curta. Confira códigos
e horários no PDF original, pois o OCR pode confundir letras e algarismos.
Quando o STR não tem cabeçalho numerado, a data de referência vem do catálogo.
Uma falha preserva a versão anterior e sinaliza erro no workflow.
Os demais registros válidos podem ser publicados independentemente.

As pastas `src/informes-spi/AAAA/` e `src/informes-str/AAAA/` contêm os PDFs,
arquivos Markdown e índices com datas, URLs e hashes SHA-256. O Git preserva versões
anteriores quando o BCB substitui um PDF. Consulte o histórico com
`git log -- src/informes-str/2026/InformeSTR-034-2026.pdf`.
O pypdf e o Pillow salvam as imagens raster incorporadas em
`assets/<informe>/p001-001.png`, com números de três dígitos.
Os links relativos no final do Markdown preservam o vínculo por página.
Em digitalizações, a imagem pode corresponder à página inteira. Elementos
vetoriais permanecem no PDF. Para ler o Markdown offline com as imagens,
mantenha a pasta `assets` ao lado do arquivo.

A Action só cria commit e chama a publicação do Pages quando há mudanças.

## 🔧 Desenvolvimento

### Atualizar e validar dados

O workflow `Update Bacen Data` executa quatro vezes ao dia.
O ano da consulta Atom segue o horário de Brasília. O conversor usa o campo
`updated` de cada entrada e preserva o histórico. O site lista os anos dos
JSONs consolidados e abre no ano corrente, mesmo com o feed ainda vazio.
Para executar localmente após baixar um snapshot do feed:

```bash
YEAR=$(TZ=America/Sao_Paulo date +%Y)
python3 scripts/convert_bacen_feed.py \
  --year "$YEAR" \
  --input-dir docs/feed/$YEAR \
  --output "src/normativas_$YEAR.json"

python3 scripts/extract_bacen_texts.py \
  src/normativas_????.json \
  --output-dir docs --refresh-days 45
```

Para as RC 16/17, o contrato de [proveniência v1](docs/provenance/README.md)
preserva snapshots imutáveis, identidade, datas, 220 fragmentos e hashes
para integração com LexFlow e PRD as Code. Exporte e valide antes de publicar:

```bash
python3 scripts/export_normative_provenance.py
python3 scripts/export_normative_provenance.py --check
```

Valide o conjunto e monte o artefato publicado:

```bash
python3 scripts/validate_bacen_data.py \
  src/normativas_????.json \
  --feed-dir docs/feed/$YEAR --docs-dir docs
python3 scripts/build_site.py
```

## 📄 Licença

Este projeto é fornecido "como está" para fins educacionais e de referência.

## 🙏 Inspiração

Este projeto foi inspirado no excelente [MITRE ATT&CK Navigator](https://github.com/mitre/attack-navigator), adaptando o conceito de navegação em matriz para o contexto de normativas regulatórias.

---

Desenvolvido com ❤️ para facilitar o acesso às normativas do Banco Central do Brasil.
