---
titulo: Login sem senha: quando o Magic Link faz sentido
tag: Autenticação
categorias: Usabilidade, Produto
leitura: 3 min de leitura
data: 2026-12-19
capa: QP9KRqcsI9XUlexy8fuiqCgwJc.jpg
capa_alt: Novo login da Uhuu com código de acesso
resumo: 92,3% dos cadastros de 2026 na Uhuu compraram no máximo uma vez. Por isso o acesso principal virou um código, sem senha.
---

Senha parece o jeito normal de entrar em qualquer site. Mas ela pressupõe que a pessoa volta com frequência. Na Uhuu, os dados diziam o contrário.

![Novo login da Uhuu com código de acesso](/assets/img/QP9KRqcsI9XUlexy8fuiqCgwJc.jpg)

## O dado que decidiu

Dos cadastros feitos em 2026, 92,3% compraram no máximo uma vez: 57,3% com uma compra e 35% sem nenhuma. Quem compra ingresso tão raramente provavelmente não lembra de uma senha criada meses atrás.

## O que a senha custava

- **Bloqueio de conta:** depois de algumas tentativas erradas, o sistema bloqueava a conta. Como o login é obrigatório para comprar, o bloqueio impedia a compra.
- **Atendimento:** entre outubro de 2025 e março de 2026, atualização de cadastro foi o terceiro maior motivo de chamados, com 4.788 de 45.834 tickets.
- **Funil:** 650 mil usuários chegaram ao login e só 327 mil seguiram para o carrinho. O login não explica sozinho essa queda, mas é onde a fricção de entrar pesa.

![Login da Uhuu na versão de 2023](/assets/img/YiSLNxNhDkEJ8w0KXEhHvXAaw.png)

## Como ficou

1. **Um campo só.** “Entrar ou criar conta”, com e-mail ou telefone. A pessoa não precisa decidir antes se já tem conta.
2. **Código em vez de senha.** A pessoa recebe um código e entra. A senha continua como opção, mas não é o caminho principal.
3. **Sem bloqueio.** Excesso de tentativas pede uma verificação de reCAPTCHA em vez de bloquear a conta.
4. **Estrangeiro entra sozinho.** Cadastro com passaporte ou documento de identidade, sem falar com o suporte.

## O que ficou de fora

O login com Google continuou, como atalho para quem já usa. O login com Apple estava previsto, mas o time de desenvolvimento avaliou como complexo demais para o prazo. Lancei sem ele, porque o acesso por e-mail ou telefone cobre todo mundo.

## Não é regra para todo produto

A decisão veio do comportamento de quem usa a Uhuu. Num produto que a pessoa abre todo dia, a conta pode ser outra.

O projeto está em desenvolvimento, perto de produção, então ainda não há resultado medido. Vou acompanhar conclusão de cadastro, sucesso de login e chamados.

Antes de escolher o método de login, olhe com que frequência as pessoas voltam.
