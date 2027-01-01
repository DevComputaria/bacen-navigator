# Entry

O diretório de identificadores de contas transacionais é um conjunto de vínculos.
Um vínculo é uma associação entre uma chave de endereçamento, uma conta transacional e seu dono.
O dono pode ser uma pessoa física ou uma pessoa jurídica. A chave de endereçamento é usada para identificar unicamente um vínculo.

Exemplo de vínculo:

|  Chave          | Conta                                 | Dono                              |
|-----------------|---------------------------------------|-----------------------------------|
| +5510998765432  | Banco Fictício/Ag.7263-4/Cc.748627-1  | José João da Silva                |

### Chave

Uma chave é uma string que identifica um vínculo de forma única no diretório de identificadores.
A existência de uma chave no diretório implica a existência de um vínculo.

Os tipos de chave suportadas atualmente são as seguintes:

<table>
  <thead>
    <tr>
      <th>Tipo</th>
      <th>Exp. regular</th>
      <th>Exemplo</th>
      <th>Comentário</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>CPF</td>
      <td>^[0-9]{11}$</td>
      <td>12345678901</td>
      <td></td>
    </tr>
    <tr>
      <td>CNPJ</td>
      <td>^[A-Z0-9]{12}[0-9]{2}$</td>
      <td>12345678901234</td>
      <td></td>
    </tr>
    <tr>
      <td>PHONE</td>
      <td>^\+[1-9]\d{1,14}$</td>
      <td>+5510998765432</td>
      <td></td>
    </tr>
    <tr>
      <td>EMAIL</td>
      <td>^[a-z0-9.!#$'*+\/=?^_`{|}~-]+@[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)*$</td>
      <td>pix@bcb.gov.br</td>
      <td>E-mail deve possuir no máximo 77 caracteres e deve ser em minúsculo</td>
    </tr>
    <tr>
      <td>EVP</td>
      <td>^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$</td>
      <td>123e4567-e89b-12d3-a456-426655440000</td>
      <td>Endereço Virtual de Pagamento é um tipo de chave é gerado pelo DICT</td>
    </tr>
  </tbody>
</table>
