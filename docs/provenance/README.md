# Contrato de proveniência regulatória v1

REG-02 ([Issue #12](https://github.com/DevComputaria/bacen-navigator/issues/12)).
Escopo explícito: Resoluções Conjuntas BCB/CMN 16 e 17 de 28/11/2025.
O contrato descreve a fonte arquivada; não interpreta juridicamente a resolução,
não substitui DOU/Sisbacen e não representa estado de conformidade.

## Identidade, revisão e integridade

| Campo | Significado |
| --- | --- |
| `act.id` | Identidade composta: jurisdição, emissores, tipo, ano/data do ato e número |
| `source.documentKey` | Partição do feed: ano + ID; não é identidade universal do ato |
| `revision.id` | SHA-256 dos bytes do snapshot JSON imutável |
| `revision.gitBlobSha1` | Identificador Git do blob exato, compatível com pins anteriores |
| `revision.contentSha256` | SHA-256 JSON canônico do conteúdo da captura, exclui timestamps do envelope |
| `revision.textSha256` | SHA-256 do texto armazenado, sem renormalização |
| `revision.bcbReportedVersion` | Versão informada pelo BCB; não substitui hash de revisão |
| `source.capturedAt` | Data da captura; não significa data de publicação ou início de vigência |

A identidade de cada ato é conferida com a epígrafe, a data da API, emissores
no preâmbulo, ID BCB e URLs oficiais. O início de vigência é registrado
quando a resolução declara expressamente a publicação como marco (arts.
25/14); não se infere de captura ou data do feed. As relações fornecidas
pelo BCB são `listed-by-bcb`, não interpretação automática de alteração,
revogação ou regulamentação complementar. Dados de publicação são os
informados na fonte, não validação independente do DOU.

## Leitura por consumidor

Depois de publicar Pages, usar `provenance/v1/catalog.json` à raiz do site.
O catálogo indica `currentSnapshotSha256` (snapshot local corrente, não
validade legal), todas as revisões e os caminhos relativos para o manifesto
e snapshot de cada captura. Os esquemas públicos são `manifest.schema.json`
e `catalog.schema.json`.

Para referenciar uma cláusula, persistir:

- `act.id`;
- `source.documentKey`;
- `revision.snapshotSha256`;
- `fragment.id` e `fragment.sha256`.

Exemplo de locator: `2025/normativos_52766#art-4-par-2`, com a revisão fixada
`c67577fad810d225d1feb0c269b17fc69ef01665c650b146bfa76fcb2ccefa77`.
O fragmento tem capítulo, pai hierárquico, texto e hash. `span` delimita
o bloco original rotulado em `conteudo.texto` do snapshot: intervalo
semiaberto `[start,end)` de pontos de código Unicode (não bytes nem unidades
UTF-16). `raw_block_sha256` permite validar esse trecho bruto. O texto da
cláusula exclui o rótulo e normaliza apenas espaços e caracteres invisíveis;
pontuação, acentos e conectivos são preservados. O identificador é semântico,
não uma âncora HTML.

A versão inicial possui 173 + 47 locators coincidentes com LexFlow REG-01.
O Navigator arquiva; o LexFlow interpreta e formaliza; PRD as Code projeta
requisitos e testes. Nenhum consumidor deve refixar pins automaticamente.

## Geração e validação

Da raiz, sem rede:

```bash
python3 scripts/export_normative_provenance.py
python3 scripts/export_normative_provenance.py --check
python3 -m unittest discover -s tests -v
python3 -m pip install -r requirements-test.txt
python3 scripts/validate_provenance_schema.py
python3 scripts/build_site.py
```

O exportador escreve pares de manifesto e snapshot com nome pelo digest,
sem reescrever os arquivos `normativa.json` legados. Após uma nova captura
do mesmo ato, cria outra revisão e mantém o par anterior. `--check` valida
integridade dos pares, digests, conteúdo reconstruído e catálogo, não escreve.
Não há suporte a deletar uma revisão. O pipeline diário executa o exportador
após a extração bem-sucedida e antes do commit/deploy; CI valida consistência
e JSON Schema, e Pages inclui o diretório de proveniência.

A estrutura e inventário conhecidos (8/7 capítulos, 25/14 artigos, 173/47
fragmentos) são deliberadamente fail-closed: nova edição com mudança estrutural
exige atualização revisada do contrato/parser, não descarte silencioso.
Para outros atos, ampliar e testar explicitamente o escopo. A precedência de
vigência/efeito jurídico e o vínculo semântico com normas complementares
continuam sujeitos à revisão. Não altera o agendamento/ano da coleta
nem reescreve snapshots históricos existentes.
