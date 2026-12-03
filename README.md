[Uploading README (2).md…]()
# Natula-ec

Programa da loja **Natula-ec**: montra para clientes, caixa para funcionários e área de administração.

## Links

O programa está publicado em:

| Parte | Endereço |
|---|---|
| Boutique (clientes) | https://ffaustoforteskk.github.io/Natula-ec/ |
| Caixa (funcionários) | https://ffaustoforteskk.github.io/Natula-ec/#caixa |
| Administração | https://ffaustoforteskk.github.io/Natula-ec/#admin |


## O que faz

- **Boutique:** abertura com o N-ec e a folha a voar, produtos com preços por categoria (Vestuário, Fios, Brincos, Bijuteria, Relógios, Perfumes) e página de contacto.
- **Caixa:** entrada com o primeiro e o último nome; senha criada no primeiro acesso; abertura e fecho de caixa; vendas que retiram o produto do stock; exclusões e anulações sempre com justificação; ponto de entrada e saída.
- **Administração:** caixas abertas e fechadas, vendas por funcionário, anulações e produtos excluídos, stock por grupo, armazém (entradas e saídas), recursos humanos com ficha completa, restaurar password, anular colaborador, mensagens dos clientes e dados da loja.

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

Para publicar uma nova versão, substitua o ficheiro `index.html` (Add file › Upload files) e confirme com **Commit changes**. O site atualiza em 1 a 2 minutos.
