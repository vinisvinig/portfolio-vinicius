---
titulo: Quando o Risco diz não e o Jurídico diz sim
tag: Stakeholders
categorias: Processo, Produto
leitura: 3 min de leitura
data: 2026-12-23
capa: QP9KRqcsI9XUlexy8fuiqCgwJc.jpg
capa_alt: Novo login da Uhuu com código de acesso
resumo: No redesign das contas da Uhuu, duas áreas discordavam sobre o usuário editar o próprio nome. Um benchmark resolveu.
---

Em projeto com várias áreas, conflito não é exceção. É parte do trabalho. No redesign das contas da Uhuu, a pergunta “o usuário pode editar o nome?” teve duas respostas opostas.

![Entrada unificada da Uhuu: entrar ou criar conta com e-mail ou telefone](/assets/img/8k76oCWB48ql4bnhpWxRvRnlU.png)

## O contexto

O sistema de contas ficava com um fornecedor externo, e a Uhuu não conseguia editar os dados dos usuários. Para trocar nome, e-mail ou telefone, a pessoa falava com o suporte, a Operação confirmava a identidade e abria uma solicitação ao fornecedor. Às vezes o evento já tinha passado quando o dado era corrigido.

Com a migração das contas para dentro de casa, dava para dar autonomia ao usuário. Faltava combinar quanto.

## Quem participou

- **Risco:** quais campos podem ser editados sem comprometer a segurança.
- **Marketing:** identidade visual e tom de comunicação.
- **Jurídico:** LGPD, principalmente no fluxo de exclusão de conta.
- **Financeiro:** impacto da autonomia do usuário em chargebacks e chamados.

## O conflito

Risco dizia que o nome não podia ser editado. Jurídico dizia que podia. Cada posição fazia sentido do ponto de vista da própria área.

## O que resolveu

Benchmark. Usei o modelo do Spotify como referência: todos os campos são editáveis, e o usuário tem um ID interno que não muda. Mesmo que a pessoa edite tudo, a referência de segurança continua a mesma.

No fim, o usuário edita a maioria dos dados sozinho. CPF e data de nascimento ficam fora da edição pelo usuário, mas o suporte interno pode alterar pelo back office.

## O que eu tiro disso

1. **Pergunte o motivo, não só a posição.** “Não pode” quase sempre esconde um risco específico.
2. **Traga uma referência de fora.** Um exemplo que já funciona em produção tira a conversa do campo da opinião.
3. **Desenhe a regra, não só a tela.** O ID fixo é uma decisão de arquitetura, e foi ela que resolveu o conflito.

Designer não precisa ganhar a discussão. Precisa achar a regra que atende todo mundo.
