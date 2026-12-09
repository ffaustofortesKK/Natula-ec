# Natula-ec

Programa da loja **Natula-ec**: montra para clientes, caixa para funcionários e área de administração.

## Links

O programa está publicado em:

| Parte | Endereço |
|---|---|
| Boutique (clientes) | https://ffaustoforteskk.github.io/Natula-ec/ |
| Caixa (funcionários) | https://ffaustoforteskk.github.io/Natula-ec/#caixa |
| Administração | https://ffaustoforteskk.github.io/Natula-ec/#admin |


## Apps (Android e iPhone)

| App | Link (iPhone: Safari › Partilhar › Adicionar ao ecrã principal) | Android |
|---|---|---|
| Caixa | https://ffaustoforteskk.github.io/Natula-ec/caixa/ | [Natula-ec-Caixa.apk](https://github.com/ffaustofortesKK/natula-ec-ap/releases/latest/download/Natula-ec-Caixa.apk) |
| Administrador | https://ffaustoforteskk.github.io/Natula-ec/admin/ | [Natula-ec-Admin.apk](https://github.com/ffaustofortesKK/natula-ec-ap/releases/latest/download/Natula-ec-Admin.apk) |
| Stock | https://ffaustoforteskk.github.io/Natula-ec/stock/ | [Natula-ec-Stock.apk](https://github.com/ffaustofortesKK/natula-ec-ap/releases/latest/download/Natula-ec-Stock.apk) |

As páginas `caixa/`, `admin/` e `stock/` são geradas a partir do `index.html` com `python3 ferramentas/gerar_apps.py` (correr sempre que o `index.html` mudar). O projeto Android está no repositório [natula-ec-ap](https://github.com/ffaustofortesKK/natula-ec-ap).

## O que faz

- **Boutique (clientes):**
  - abertura com o N-ec dourado e uma folha a voar sobre as letras;
  - produtos com preços por categoria (Vestuário, Fios, Brincos, Bijuteria, Relógios, Perfumes), com emojis em 3D;
  - **carrinho**: o cliente junta produtos com o cesto "Adicionar ao carrinho", vê o total, muda quantidades ou exclui;
  - **pagar pelo WhatsApp**: o pedido, com a lista e o total, segue para o WhatsApp da loja e fica também registado em Mensagens;
  - página de contacto com formulário.
- **Caixa (funcionários):** entrada com o primeiro e o último nome; senha criada no primeiro acesso; abertura e fecho de caixa; vendas que retiram o produto do stock; exclusões e anulações sempre com justificação; ponto de entrada e saída.
- **Administração:**
  - caixas abertas e fechadas, vendas por funcionário, anulações e produtos excluídos;
  - **Balanço** por período (hoje, ontem, semana, mês, ano ou de data a data): total, vendas por dia, por forma de pagamento, por funcionário, por categoria e produtos mais vendidos, com exportação para Excel e impressão;
  - stock por grupo e armazém (entradas e saídas);
  - recursos humanos com ficha completa, restaurar password e anular colaborador;
  - mensagens e pedidos dos clientes;
  - dados da loja, incluindo o número de WhatsApp que recebe os pedidos;
  - **O meu perfil**, onde o administrador muda a própria senha.

Um pedido feito pelo carrinho não baixa o stock: a venda é registada no Caixa quando o pagamento for confirmado.

Os emojis 3D são os [Fluent Emoji](https://github.com/microsoft/fluentui-emoji) da Microsoft (licença MIT).

## Contacto da loja

- Telefone / WhatsApp: +244 950 897 817
- Morada: Rotunda do Camama, por trás do Arreiou que está junto do viaduto, Luanda
- Horário: terça a domingo, 9h–18h

## Base de dados (Firebase)

O programa usa o Firestore e o Authentication do Firebase quando `FIREBASE_CONFIG` está preenchido no `index.html`.

1. **Authentication** › Sign-in method › ativar **Email/Password**. Em Users, criar duas contas: uma de administrador e uma da loja para os aparelhos do caixa.
2. Em Authentication › Settings › User actions, desligar **Enable create (sign-up)**.
3. **Firestore Database** › criar a base de dados › separador **Rules** › colar o conteúdo de `firestore.rules` (com os emails das duas contas) › Publish.
4. No `index.html`, colar o `firebaseConfig` em `FIREBASE_CONFIG` e o email do administrador em `ADMIN_EMAILS`.
5. Abrir `#admin`, entrar com a conta de administrador e, em Loja, carregar em **Enviar dados deste aparelho para o Firebase**.

Sem o Firebase configurado, o programa funciona em modo local: os dados ficam só no navegador de cada aparelho.

## Atualizar

Para publicar uma nova versão à mão, carregue os ficheiros novos (`index.html`, `README.md`, `firestore.rules`) em Add file › Upload files e confirme com **Commit changes**. Os ficheiros com o mesmo nome são substituídos. O site atualiza em 1 a 2 minutos.
