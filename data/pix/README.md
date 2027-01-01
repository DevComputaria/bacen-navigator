# Normas e manuais do Pix

O [índice temático](index.json) acompanha os links dos painéis da página
[Normas sobre o Pix](https://www.bcb.gov.br/estabilidadefinanceira/pix-normas).
O recorte inclui atos revogados listados pelo BCB e pode não incluir todos os
atos que mencionam o Pix. Consulte a fonte oficial para confirmar a vigência.

Cada ato tem JSON, Markdown e SHA-256 do Markdown. Quando um ato aparece
em vários painéis, o índice reúne os grupos em uma entrada.

O [índice de manuais](manuals.json) aponta para o acervo técnico e para a
Resolução BCB nº 507 (Manual de Penalidades). A lista `future` reflete os
links de versões futuras encontrados nas capas, sem inferir vigência pela data.
As versões compartilham uma família no LexFlow e têm identificadores próprios.

A rotina diária executa na raiz do projeto os comandos abaixo.

```sh
python3 scripts/update_pix.py
python3 scripts/update_manuals.py
python3 scripts/export_manual_tags.py
python3 scripts/export_manual_tags.py --check
python3 -m unittest discover -s scripts/manuals
```

A coleta de atos relê a API para detectar alterações no texto consolidado.
Os PDFs usam validação HTTP condicional e SHA-256. Sem suporte do servidor
à validação, é necessário receber o arquivo para comparar o conteúdo.
Imagens pendentes de transcrição constam em [review.json](../manuals/review.json).
