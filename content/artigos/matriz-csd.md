---
titulo: Matriz CSD: separar o que você sabe do que você acha
tag: Pesquisa
categorias: Pesquisa, Processo
leitura: 3 min de leitura
data: 2026-12-12
capa: kIaCqamEkVECpDAC43XHpPqxx0.png
capa_alt: Matriz CSD da jornada de compra da Uhuu
resumo: Uma área achava que o carrinho ajudava a vender. Outra achava o contrário. Nenhuma tinha dado. Como a matriz resolveu isso na jornada de compra.
---

Todo projeto começa com um monte de coisa que todo mundo "sabe". Metade é dado. A outra metade é opinião repetida tantas vezes que virou verdade. A Matriz CSD serve para separar as duas.

## O que é

Três colunas:

- **Certezas:** o que tem evidência. Dado, pesquisa, documento.
- **Suposições:** o que a gente acredita, mas não provou.
- **Dúvidas:** o que a gente não sabe e precisa descobrir.

É simples de propósito. O valor não está na ferramenta, está na conversa que ela força. Quando alguém diz "o usuário não acha o preço", a pergunta é: em que coluna isso vai?

## Como usei na Uhuu

Na Nova Experiência, montei a CSD antes de desenhar qualquer tela, junto com o benchmark e o fluxo da jornada de compra. Alguns itens reais da matriz:

![Matriz CSD da jornada de compra da Uhuu](/assets/img/kIaCqamEkVECpDAC43XHpPqxx0.png)

**Certezas** (tinha dado ou relato)

- Efeito zigue-zague: o usuário vai e volta entre a página de compra e a página do evento.
- Os valores precisam aparecer desde o início da jornada, incluindo taxas de serviço e processamento.
- Não é claro como pedir o estorno quando a pessoa comprou o seguro.
- O campo "Nome no cartão" aceita vários caracteres, mas trava na hora de finalizar.
- É difícil redefinir senha e outros dados, como CPF inválido.

**Suposições** (precisavam de teste)

- Carrinho de compras ajuda na compra.
- Sem carrinho é melhor, porque um fluxo linear gera menos abandono.
- Estar logado na conta ajuda na compra.
- Aumentar o mapa facilita a navegação.
- Muito texto explicativo vai aumentar as vendas.

**Dúvidas** (precisavam de pesquisa)

- O login toma muito tempo de quem quer comprar um ingresso?
- Cupom e BIN (desconto por bandeira do cartão) confundem?
- Qual a quantidade ideal de texto no aceite do seguro?
- Dá para trocar a forma de pagamento depois de escolher? Por exemplo: gerei o QR Code do PIX, não paguei e quero pagar com cartão.
- Dá para colocar a fila virtual dentro da página do evento, antes da escolha do ingresso?

Repare nas duas primeiras suposições. Uma área acreditava que o carrinho ajudava a vender. Outra acreditava no contrário. As duas eram opiniões fortes, e nenhuma tinha dado. Sem a matriz, ganharia quem falasse mais alto na reunião.

## O que acontece depois

A matriz não é entregável. É ponto de partida:

- **Certezas** viram requisito. O zigue-zague virou a página do evento com duas abas, "Informações do evento" e "Comprar ingressos". Os valores explícitos viraram preço, taxa e total desde o primeiro clique.
- **Suposições** viram hipótese de teste. Na Uhuu, testei o desconto em grupo com usuários, e a primeira versão caiu: o participante comprou cinco ingressos avulsos e nem abriu os pacotes.
- **Dúvidas** viram pauta de pesquisa. As conversas com Operação e Atendimento responderam várias. Por exemplo: muita gente achava que o seguro era cancelamento grátis.

## Três dicas

1. **Faça com o time, não sozinho.** A CSD mostra no que cada área acredita. Isso já é informação.
2. **Peça a fonte das certezas.** Se ninguém sabe de onde veio, é suposição.
3. **Volte nela no meio do projeto.** Item que muda de coluna mostra que o projeto está aprendendo.
