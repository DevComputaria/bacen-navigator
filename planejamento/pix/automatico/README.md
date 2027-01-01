# Pix Automático para LexFlow e PRD as Code

O piloto descreve o comportamento esperado dos participantes. O estado é
**candidato a revisão**. A execução local compara exemplos com uma tabela
de decisões em Python. Não há chamada ao SPI, ao DICT ou a contas reais.

| Issue | Entrega | Onde revisar |
| --- | --- | --- |
| [#23](https://github.com/DevComputaria/bacen-navigator/issues/23) | Evidências, vocabulário e fatos | [Fontes](fontes.yaml) e [candidatos SBVR](lexflow.yaml) |
| [#24](https://github.com/DevComputaria/bacen-navigator/issues/24) | Autorização e recorrência | PRD-AUT-003 e ausência de autorização em PRD-AUT-004 |
| [#25](https://github.com/DevComputaria/bacen-navigator/issues/25) | Agendamento e rejeições | PRD-AUT-001, 002 e 004 |
| [#26](https://github.com/DevComputaria/bacen-navigator/issues/26) | Liquidação, cancelamentos e gestão | PRD-AUT-005 a 009 |
| [#27](https://github.com/DevComputaria/bacen-navigator/issues/27) | Rastreabilidade e cenários | [Testes](../../../scripts/pix_automatico/test_produto.py) |

## Como ler

O [piloto inicial](../piloto.yaml) contém PIX-AUT-001 a 003 e PRD-AUT-001 a 002.
Os testes carregam apenas os IDs do Pix Automático e completam o conjunto com
[lexflow.yaml](lexflow.yaml) e [prd.yaml](prd.yaml). Os formatos são locais.
Os nomes SPI13 e SPI14 do piloto apontam para pain.013 e pain.014.

Exemplo de rastreabilidade do art. 7º, § 17 da IN 513

1. PIX-AUT-017 exige a forma de iniciação AUTO para Pix Automático.
2. PRD-AUT-009 aponta para a linha 24 da planilha pacs.008 do SPI 5.13.2.
3. O teste confere o caminho XML e o domínio no catálogo. O cenário aceita
   AUTO para esse critério e impede envio com valor ausente ou MANU.

## Limites de interpretação

- Cada cenário isola uma condição. Prosseguir significa avaliar as demais
  regras. O resultado não autoriza pagamento. Valores estão em centavos.
- Tempos de agendamento e resposta partem do recebimento da instrução.
  A resposta em duas horas vem do guia. Reenviar na ausência de resposta
  é recomendação ao PSP recebedor. Os horários dos cenários são locais
  na data de referência, com precisão de minuto e extremos inclusivos
  como hipótese a confirmar.
- A tentativa adicional do PSP pagador no mesmo dia difere das novas
  instruções do recebedor. Modelar separadamente art. 7º, §§ 5º e seguintes,
  inclusive limites de datas, fim do ciclo, valor e demais condições.
- Confirmar vigência e exceções antes de ativar regras. A IN 513 arquivada
  preserva redações sucessivas no art. 6º, § 1º, V e art. 7º, § 18.
  Não escolher automaticamente entre zeros e omissão de idConciliacaoRecebedor.
- O hash identifica o arquivo observado. Não determina vigência. Em caso
  de mudança, comparar revisões, revisar os IDs afetados e só então atualizar
  a referência. Validar ainda os formatos de importação nos projetos de destino.

## Reprodução na raiz do repositório

```sh
python3 -m pip install -r scripts/catalogo_spi/requirements.txt
python3 -m unittest scripts.pix_automatico.test_produto -v
```
