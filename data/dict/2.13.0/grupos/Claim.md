# Claim

Conforme as chaves mudem de dono ou os usuários finais criem contas transacionais em outros PSPs,
os seguintes cenários precisarão ser tratados:

1. Houve troca de posse de uma chave (telefone, por exemplo) e o novo dono deseja
criar um vínculo para uma conta sua mas o dono anterior já possui vínculo registrado
no DICT com essa chave.
2. Um usuário deseja mudar a vinculação de uma chave sua para outra conta, que
está domiciliada em um participante diferente do atual.

Para o cenário 1, deve ser criada uma _reivindicação de posse_. Já para o cenário 2,
uma _portabilidade_. Em ambos cenários existirá a figura do PSP que irá ceder a chave (PSP Doador),
e o PSP que irá receber a chave (PSP Reivindicador). No cenário de _reivindicação de posse_, o PSP
doador e o reivindicador podem ser o mesmo.

Nessa especificação, _reivindicação_ sem qualificador é usado como termo mais genérico para se referir
tanto à reivindicação de posse quanto à (reivindicação de) portabilidade.

Os processos de reivindicação são sempre iniciados pelo PSP reivindicador.
Uma reivindicação tem as seguintes situações:
  - `OPEN` - Aberta pelo reivindicador, mas ainda não recebida pelo doador.
  - `WAITING_RESOLUTION` - Já foi recebida pelo doador e está aguardando a resolução. Os critérios confirmação
  ou cancelamento da reivindicação seguem normas específicas a depender do tipo (posse ou portabilidade).
  - `CONFIRMED` - O doador confirmou a reivindicação. Isso implica a remoção da chave do DICT e da base interna
  do PSP doador. Está aguardando o reivindicador encerrar o processo.
  - `CANCELLED` - O doador ou reivindicador cancelou a reivindicação.
  - `COMPLETED` - Tanto o DICT quanto o reivindicador atualizaram suas bases com o novo vínculo.

**Diagrama de estados**

```
( OPEN )------->( WAITING_RESOLUTION )------->( CONFIRMED )------->( COMPLETED )
    \                      |                       /
     \                     |                      /
      \                    |                     /
       \                   |                    /
        \                  v                   /
         v---------->( CANCELLED )<-----------v
```

**Importante!**
Os participantes deverão monitorar as reivindicações fazendo _polling_ períodico no _endpoint_
de [listar reivindicações](#operation/listClaims). A periodicidade adequada dependerá
das definições de nível de serviço. Consulte o **Manual de Tempos do Pix**.
