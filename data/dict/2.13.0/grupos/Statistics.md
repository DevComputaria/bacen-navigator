# Statistics

O DICT fornece dados estatísticos que podem ser usados pelos participantes em seus processos antifraude.

É possível consultar os dados de [chaves registradas](#operation/getEntryStatistics) e de [usuários](#operation/getPersonStatistics).

Os contadores agregados em janelas consideram três períodos:

- **d90** : últimos 89 dias, incluindo o dia corrente
- **m12** : últimos 12 meses, sem incluir o mês corrente
- **m60** : últimos 60 meses, sem incluir o mês corrente

#### Exemplo

No dia 17/11/2023 às 17:00:00Z, as janelas são definidas pelos seguintes intervalos:

- **d90** : *20/08/2023 03:00:00Z* → *17/11/2023 17:00:00Z*
- **m12** : *01/11/2022 03:00:00Z* → *01/11/2023 03:00:00Z*
- **m60** : *01/11/2018 03:00:00Z* → *01/11/2023 03:00:00Z*

> ### 🛈 Nota
> As janelas dos contadores de liquidação possuem uma data de corte de início. Apenas eventos após a data de ativação
> da API v2 (*05/11/2023 03:00:00Z*) são considerados.
