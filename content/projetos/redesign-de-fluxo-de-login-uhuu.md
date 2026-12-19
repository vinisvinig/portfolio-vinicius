---
titulo: Redesign Autenticação
descricao: Login, cadastro e perfil da Uhuu, redesenhados a partir de dados de uso.
rotulo: Site
destaque: sim
ordem: 2
imagem1: 1vSinkxZkJRq69yadby8JbA8Zcg.jpg
imagem2: xwMGEJDGlzKitwb7yd2JvGRdTPM.jpg
imagem3: QP9KRqcsI9XUlexy8fuiqCgwJc.jpg
imagem4: FhdcSC4xqBijnI36iy3GPBZsw4.jpg
imagem5: hNWGTppewB0oijTQv6PGES1dhs.jpg
---

## Resumo

**Problema:** 50% de perda entre login e carrinho, 4.788 chamados de suporte sobre conta em 6 meses e estrangeiros sem conseguir se cadastrar.

**O que fiz:** fui o único designer e, em 7 semanas, refiz login, cadastro, recuperação e perfil, com Magic Link, mobile-first e sobre o Design System Uhuu.

**Status:** em desenvolvimento, perto de produção. Vou medir conclusão de cadastro, sucesso de login e chamados.

Liderei o redesign completo do fluxo de autenticação (Login, Cadastro, Recuperação de Senha e Perfil) da Uhuu, uma das principais plataformas de entretenimento do Brasil. Em 7 semanas, como único designer do projeto, transformei um fluxo fragmentado, dependente de um sistema legado externo e com alta fricção, em uma experiência unificada, mobile-first e acessível. O projeto incluiu a migração de toda a arquitetura de contas para dentro de casa, telas construídas sobre o [Uhuu Design System](/uhuu-design-system) e a abertura da plataforma para o mercado internacional. O projeto está em desenvolvimento, perto de ir para produção.

<!-- secao -->

## O Problema

A experiência de autenticação da Uhuu apresentava desafios críticos que impactavam diretamente o negócio:

- **Dependência de sistema legado:** o sistema de contas e o banco de dados ficavam com um fornecedor externo, e a Uhuu não conseguia editar os dados dos usuários. Para trocar nome, e-mail ou telefone, que muda com frequência, o usuário precisava falar com o suporte; o time de Operação confirmava a identidade e abria uma solicitação ao fornecedor, que fazia a alteração. Às vezes o evento já tinha passado quando o dado era corrigido, e a venda se perdia. <span class="lgap"></span>

- **Custo no atendimento:** entre outubro de 2025 e março de 2026, atualização de cadastro foi o terceiro maior motivo de chamados: 4.788 de 45.834 tickets, cerca de 10%. Foi também o segundo motivo no Reclame Aqui e o primeiro nas redes sociais. <span class="lgap"></span>

- **Fricção e duplicidade:** Fluxos separados para login e cadastro geravam confusão, resultando em contas duplicadas e abandono de carrinho. <span class="lgap"></span>

- **Login como gargalo da compra:** no funil do site levantado pelo time de Produto, 650 mil usuários chegaram ao login e só 327 mil seguiram para o carrinho, uma queda de 50%. O login não explica sozinho essa perda, mas é a etapa em que a fricção de entrar e cadastrar pesa. <span class="lgap"></span>

- **Bloqueio de conta:** depois de algumas tentativas de senha erradas, o sistema bloqueava a conta. Como o login é obrigatório para comprar, o bloqueio impedia a compra. <span class="lgap"></span>

- **Barreira internacional:** A exigência obrigatória de CPF e a ausência de suporte a telefones internacionais impediam o cadastro de estrangeiros. A "solução" existente era um botão que direcionava o estrangeiro para falar com o suporte para criar uma conta manualmente. <span class="lgap"></span>

- **Recuperação de senha ineficiente:** O fluxo era confuso, sem feedback claro, gerando alto volume de chamados no suporte. <span class="lgap"></span>

- **Design ultrapassado:** Havia um projeto anterior (2023) feito por outro designer que era datado e não escalável. A proposta era adaptar esse design antigo com ajustes pontuais, o que recusei por não ser escalável. Se era para atualizar o sistema, precisava ser algo escalável e funcional a longo prazo.

### Decisões Baseadas em Dados: Por que Magic Link?

Analisando os dados de acesso da plataforma, identifiquei um padrão decisivo para a arquitetura da solução:

| Período | Novos Cadastros | Apenas 1 compra | Sem compra | Recorrentes (2+) |
| --- | --- | --- | --- | --- |
| Desde 2020 | 2.963.441 | 53,2% | 21,7% | 25,1% |
| Desde 2025 | 690.858 | 60,6% | 25,9% | 13,5% |
| Em 2026 | 171.229 | 57,3% | 35,0% | 7,7% |

**O dado mais relevante: dos cadastros feitos em 2026, 92,3% compraram no máximo uma vez (57,3% com uma compra e 35% sem nenhuma).** Quem compra tão raramente provavelmente não lembra de uma senha criada meses atrás.  
  
Essa descoberta justificou a implementação do Magic Link como método principal de autenticação: o usuário entra com e-mail ou telefone, recebe um código e acessa. Seguro, rápido e alinhado com o comportamento real dos usuários. Também mantive o login com Google. O login com Apple estava previsto, mas o time de desenvolvimento avaliou a implementação como complexa demais para o prazo; fiz o trade-off de lançar sem ele, já que o acesso por e-mail ou telefone cobre todos os usuários.

## Meu Papel e Processo

Fui o único designer do projeto, com o PO apoiando nas regras de negócio e na finalização das telas de perfil. Meu processo envolveu:

### 1. Postura e Liderança

Ao iniciar o projeto, havia uma proposta de adaptar o design ultrapassado existente (2023) com ajustes pontuais. Recusei essa abordagem. Se o objetivo era migrar o sistema de contas para dentro de casa, a interface precisava acompanhar: escalável, moderna e reutilizável em múltiplos contextos (site, sistemas internos, aplicações institucionais). Propus e executei o redesign completo.

### 2. Pesquisa e Alinhamento com Stakeholders

Conduzi reuniões com múltiplas equipes para alinhar requisitos e resolver conflitos:

- **Equipe de Risco:** Definição de quais campos podem ser editáveis pelo usuário sem comprometer a segurança. <span class="lgap"></span>

- **Marketing:** Alinhamento da identidade visual e tom de comunicação. <span class="lgap"></span>

- **Jurídico:** Conformidade com LGPD, especialmente no fluxo de exclusão de conta. <span class="lgap"></span>

- **Financeiro:** Impacto da autonomia do usuário na redução de chargebacks e tickets.

Houve conflitos entre áreas (ex: "o usuário pode editar o nome?" Risco dizia não, Jurídico dizia sim). Resolvi com benchmarking: utilizei o modelo do Spotify como referência, onde todos os campos são editáveis e o usuário possui um ID interno inalterável. Assim, mesmo que o usuário edite tudo, a referência de segurança permanece intacta.

### 3. Reestruturação da Arquitetura de Conta

- **Entrada Unificada:** Projetei um fluxo de "Entrar ou criar conta" com um único campo inteligente ("E-mail ou Telefone"), eliminando a decisão cognitiva inicial. <span class="lgap"></span>

- **Magic Link:** Método principal de verificação baseado nos dados de acesso (92% dos cadastros de 2026 compraram no máximo uma vez). <span class="lgap"></span>

- **Autonomia do Usuário:** O usuário agora pode editar a maioria dos seus dados sem depender de suporte. CPF e data de nascimento permanecem não editáveis pelo usuário, mas o suporte interno pode alterar via back office. <span class="lgap"></span>

- **Suporte a Estrangeiros:** Cadastro autônomo com passaporte ou documento de identidade, sem necessidade de contatar suporte. <span class="lgap"></span>

- **Sem bloqueio de conta:** excesso de tentativas passa a pedir uma verificação de reCAPTCHA em vez de bloquear a conta, e o código de acesso dispensa lembrar a senha.

### 4. Design System e UI (Mobile-First)

Desenhei uma interface limpa e focada em conversão sobre o Uhuu Design System: tipografia **Barlow Semi Condensed**, **Rosa Uhuu (#EE3680)** e componentes reutilizáveis e acessíveis. O Contas foi o primeiro projeto a usar o design system, e os dois cresceram juntos: quando uma tela precisava de um botão ou campo novo, eu criava o componente no design system e reaproveitava no Contas. As primeiras telas demoraram mais, porque os componentes ainda não existiam; as seguintes saíram bem mais rápido, porque já estavam prontos.

### 5. Conformidade e Segurança

Integrei requisitos da LGPD, especialmente no fluxo de exclusão de conta, garantindo transparência legal.

# A Evolução Visual (Antes e Depois)

A transformação visual e de usabilidade é evidente ao compararmos as versões:

![](/assets/img/YiSLNxNhDkEJ8w0KXEhHvXAaw.png)

**Versão 2023:** Design datado, com excesso de elementos visuais, reCAPTCHA intrusivo e hierarquia confusa.

![](/assets/img/zhRlDVOf7r2viC6UnRUUYxuzw50.png)

**Interface em produção:** Melhoria sutil sobre versão de 2023, mas ainda mantém separação entre Login e Cadastro, gerando atrito cognitivo. Estrangeiros são direcionados ao suporte.

![](/assets/img/8k76oCWB48ql4bnhpWxRvRnlU.png)

**Minha Solução (2026):** Design minimalista, focado na conversão. Entrada unificada ("Entrar ou criar conta"), campo inteligente, tipografia moderna e hierarquia clara das opções de login social.

## Jornadas Completas Projetadas

Além da tela inicial, projetei todos os fluxos adjacentes para garantir uma experiência fluida de ponta a ponta:

- **Fluxo de Login:** Detecção automática de usuário existente e opções flexíveis de verificação (senha, e-mail, SMS). <span class="lgap"></span>

- **Fluxo de Cadastro:** Coleta progressiva de dados, suporte a estrangeiros e onboarding simplificado. <span class="lgap"></span>

- **Recuperação de Senha:** Fluxo dedicado, com feedback visual claro e redução de passos. <span class="lgap"></span>

- **Perfil do Usuário:** Gestão centralizada de dados, campos editáveis pelo usuário (modelo Spotify com ID fixo), link para suporte em campos restritos (CPF, data de nascimento), e fluxo de exclusão de conta em conformidade com a LGPD. Comecei os layouts do perfil; o Lorenzo, PO do projeto e com experiência em design, finalizou as telas seguindo o design system, e eu revisei e aprovei. <span class="lgap"></span>

- **Créditos:** a área de créditos da Uhuu ganhou hierarquia da informação mais clara, melhor usabilidade e a identidade visual nova. É uma melhoria de interface, sem impacto esperado em métricas. <span class="lgap"></span>

- **Comunicação Sistêmica:** Padronização de **13 templates** de e-mail transacionais para manter a consistência da marca fora da plataforma.

<!-- secao -->

## Status e o que espero medir

O projeto está em desenvolvimento, perto de ir para produção, então ainda não há resultados medidos. Também não houve teste com usuários: login e cadastro seguem padrões consolidados, e me apoiei em heurísticas de usabilidade e boas práticas. Estes são os efeitos esperados, que vou acompanhar depois do lançamento:

- **Reduzir custos operacionais:** A autonomia do usuário para editar dados e o Magic Link podem reduzir significativamente o volume de chamados no suporte, eliminando a dependência do fornecedor externo. Linha de base: 4.788 chamados de atualização de cadastro em seis meses. <span class="lgap"></span>

- **Impactar positivamente a conversão:** A eliminação da fricção inicial, o Magic Link alinhado ao comportamento real (92% compram no máximo uma vez) e o design mobile-first tendem a facilitar a conclusão de cadastros e compras. Linha de base: queda de 50% entre o login e o carrinho. <span class="lgap"></span>

- **Expansão de Mercado:** O suporte a estrangeiros abre a plataforma para um público internacional que antes era bloqueado. <span class="lgap"></span>

- **Garantir escalabilidade:** O sistema de contas agora é interno, com Design System documentado, permitindo evolução contínua sem dependência externa.

Os indicadores definidos com o time de Produto para acompanhar o lançamento são: taxa de conclusão e tempo médio de cadastro, taxa de sucesso de login, chamados de alteração cadastral, de redefinição de senha e de cadastro de estrangeiros, e duplicidade de contas.

## Conclusão

A decisão mais importante do projeto veio do dado, não da tela: quem compra uma vez por ano não lembra senha, e isso definiu a arquitetura de acesso. Somando o alinhamento entre as áreas e a recusa de um remendo de curto prazo, o resultado é um fluxo de contas que a Uhuu controla e pode evoluir sem depender de fornecedor.

O novo fluxo de autenticação foi **projetado para ser reutilizável em múltiplos contextos:** site uhuu.com, sistemas internos e aplicações institucionais.
