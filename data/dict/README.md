# API do DICT

O [mapa 2.13.0](2.13.0/README.md) usa a [especificação do BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html).
O extrator lê o OpenAPI incorporado na página e o histórico oficial.
Nenhuma operação bancária é chamada.

Cada operação tem um contrato JSON, documentação Markdown e arquivos XML
de exemplo por resposta HTTP e por corpo de requisição, quando publicado.
Os caminhos observados usam nomes locais e indicam atributos com `@`.
Consulte o XML original para os namespaces e o OpenAPI para as restrições.
A obrigatoriedade no esquema deve ser lida junto com as regras gerais de
assinatura e as condições específicas da operação.

O [backlog](2.13.0/backlog.md) reúne pendências de revisão do Navigator.
O [histórico](2.13.0/historico.md) contém as mudanças publicadas pelo BCB.
As políticas são vinculadas por correspondência literal do identificador.

Para atualizar a partir do BCB, execute `python3 scripts/dict_api/extract.py`.
Para reproduzir o acervo sem rede, execute na raiz do projeto com Python 3.12

```sh
python3 scripts/dict_api/extract.py --offline data/dict/2.13.0
python3 -m unittest scripts.dict_api.test_dict
```
