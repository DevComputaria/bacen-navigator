# Changelog

Todas as mudanças notáveis neste projeto serão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.0.0/),
e este projeto adere ao [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [Unreleased]

### REG-02 — Proveniência normativa (31/12/2026)

- Contrato `bacen-provenance/v1` para RC 16/17, com identidade do ato
  BCB/CMN distinta da chave anual de captura, data do ato, publicação e
  marco de vigência explícito, vínculos informados pelo BCB e URLs oficiais.
- Arquivo append-only por SHA-256: 2 snapshots exatos, manifestos e catálogo
  com 220 locators, offsets Unicode, hashes de texto/bloco/snapshot, blob
  SHA-1 e versão informada. Esquemas JSON Schema versionados e publicáveis.
- Exportador offline com checagem sem escrita, rejeição de identidade
  divergente, alterações no inventário de locators, perda/adulteração de
  histórico e catálogo obsoleto. Integração ao workflow de atualização,
  CI e build estático sem alterar os JSON legados nem pins dos consumidores.
- Validador compara IDs compostos por ano e valida identidade do documento
  detalhado; colisão de bare ID em outro ano não mascara item ausente.
- Conferidos 173/173 + 47/47 textos/locators em comparação com a estrutura
  corrigida LexFlow REG-01; conferida também a projeção da resposta atual
  da API pública do BCB. Testes de mutação e versão sintética preservam
  snapshots anteriores. Sem interpretação jurídica ou declaração de
  conformidade. Escopo de v1 restrito às duas resoluções.

### Adicionado

- Configuração Git Flow para gerenciamento de branches
- Documentação Git Flow (`GITFLOW.md`)
- Arquivo de configuração `.gitflow`

### Alterado

- Correções de lint nos arquivos Markdown
- Atualização do workflow GitHub Pages

## [1.0.0] - 2025-12-25

### Adicionado

- Visualização em matriz organizada por tipo de normativa e mês
- Visualização em lista com tabela ordenada por data
- Visualização em timeline cronológica
- Filtro por texto (busca no nome e descrição)
- Filtro por tipo de normativa (CMN, BCB, Instrução Normativa)
- Filtro por mês de publicação
- Modal de detalhes com link direto para o site do BCB
- Exportação dos dados filtrados em JSON
- Tooltip com resumo rápido ao passar o mouse
- Design responsivo para mobile
- Sidebar com toggle para dispositivos móveis
- Estatísticas em tempo real (total, por tipo)
- GitHub Actions para deploy no GitHub Pages
- GitHub Actions para lint de arquivos Markdown

### Tecnologias

- HTML5 semântico
- CSS3 com variáveis customizadas, Flexbox e Grid
- JavaScript ES6+ (Vanilla JS)
- Font Awesome para ícones
- Google Fonts (Roboto)
