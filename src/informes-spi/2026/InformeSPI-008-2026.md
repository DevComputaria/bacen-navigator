# Informe SPI 008/2026

2026-06-24 · [PDF no BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/informesspi/InformeSPI-008-2026.pdf)

Informe SPI - 008/2026, de 24/06/2026

# O Banco Central do Brasil comunica:

Foi disponibilizada hoje, **24/06/2026**, no **ambiente de produção**, a **versão 3.0 do Módulo SPI do SPB-Web**, com a inclusão da funcionalidade de **Gestão de Conexão**, que incorpora o mecanismo de controle de acesso à **ICOM/SPI**, conforme divulgado anteriormente no Informe SPI nº 006/2026, de 08/06/2026. [A funcionalidade, em conformidade ao](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Comunicado&numero=45351) [<u>Comunicado n° 45.351,</u>](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Comunicado&numero=45351) [de 08/06/2026, permite o](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Comunicado&numero=45351) gerenciamento dos endereços IP autorizados para acesso à ICOM/SPI, nos termos do item [<u>2.1 do Manual de Segurança do SFN - Volume II.</u>](http://bcb.gov.br/content/estabilidadefinanceira/cedsfn/Manual%20de%20Seguran%C3%A7a%20do%20SFN%20-%20Vol.II%20-%20v6_00.pdf)

As evoluções do Módulo SPI do SPB-Web estão detalhadas no <u>Manual de Acesso ao Módulo</u> [<u>SPI do SPB-Web, versão 3.0.</u>](https://www.bcb.gov.br/content/estabilidadefinanceira/sistemapagamentosinstantaneos_docs/Manual%20SPI%20SPB-Web-30.pdf)

## Cronograma de obrigatoriedade de cadastro de endereço IP em produção

As instituições participantes diretas do SPI **deverão cadastrar**, no Módulo SPI do SPB-Web, ao menos um endereço IP válido e ativo autorizado para acesso à ICOM/SPI no ambiente de **produção** até **23/07/2026**. Após esse prazo, enquanto a instituição permanecer sem endereço IP válido e ativo cadastrado em produção:

- o acesso à ICOM/SPI será bloqueado em produção; e
- conexões e tentativas de envio de mensagens ao SPI realizadas por IP não cadastrado ou não ativo não serão estabelecidas.

## Cadastramento das novas transações em ambiente de produção

Os masters das instituições deverão providenciar o cadastramento, no Autran de produção, dos operadores responsáveis pelas novas funcionalidades de Gestão de Conexão, mediante atribuição dos respectivos grupos de acesso, conforme o item "2.2.1. Grupos e autorizações necessárias"[<u>, do Manual de Acesso ao Módulo SPI do SPB-Web, versão 3.0.</u>](https://www.bcb.gov.br/content/estabilidadefinanceira/sistemapagamentosinstantaneos_docs/Manual%20SPI%20SPB-Web-30.pdf)

## Esclarecimentos sobre o cadastramento de endereços IPs

Para fins de cadastramento de endereços IP autorizados para acesso à ICOM/SPI, deve ser cadastrado o endereço IP público de origem efetivamente observado pelo Banco Central, ou seja, o IP de saída da conexão. Não devem ser cadastrados endereços IP internos ou privados (por exemplo: 10.x.x.x, 172.16.x.x a 172.31.x.x e 192.168.x.x). Cada participante é responsável por identificar, em sua própria arquitetura, os endereços IP públicos utilizados para originar conexões à ICOM/SPI, inclusive em cenários de contingência,

-----

bem como por manter processo formal de gestão desses endereços (inclusão, exclusão e revisão periódica). Em caso de dúvida, a instituição deve entrar em contato com a **Central de Atendimento do Pix**, 24x7 (Tel.: +55 61 3414-5100, suporte.pix@bcb.gov.br).

O Banco Central do Brasil permanece à disposição para esclarecimentos adicionais. Atenciosamente,

DEBAN - Departamento de Operações Bancárias e de Sistema de Pagamentos <u>Email:</u> [<u>**spi@bcb.gov.br**</u>](mailto:spi@bcb.gov.br)

## Imagens do informe

![Página 1, imagem 1](assets/InformeSPI-008-2026/p001-001.png)

![Página 2, imagem 1](assets/InformeSPI-008-2026/p002-001.png)
