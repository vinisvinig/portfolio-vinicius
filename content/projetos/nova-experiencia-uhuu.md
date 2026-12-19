---
titulo: Nova Experiência Uhuu
descricao: Redesenho da compra de ingressos da Uhuu, guiado por dados e testado com usuários.
rotulo: Site
destaque: sim
ordem: 1
imagem1: 8t5yGiTRfxZ8FLIzrgMrzEtLYu0.jpg
imagem1_alt: Home antiga e nova home da Uhuu.com lado a lado, com o logo ao centro.
imagem2: g8gDxhQcrt1uSwMN7bDgS8cTf8.jpg
imagem2_alt: Home da Uhuu antes e depois, no desktop e no celular.
imagem3: p6QvlY608XYLXGaevCHz6iQw.jpg
imagem3_alt: Página do evento no celular, antes e depois.
imagem4: F75TVLnpF0iZEd09389KuKBC9TI.jpg
imagem4_alt: Cortesia automática no pedido e checkout no celular.
imagem5: tAN7NYPuKQcgjVwhz68mHlC4Ss.jpg
imagem5_alt: Painel com os achados dos testes com usuários, organizados por etapa.
---

## Resumo

**Problema:** 63% das pessoas param entre a página do evento e a escolha de setores, 75% entre setores e login, e a página do evento converte 2,1%, num funil de 8 mi de visitantes.

**O que fiz:** fui o único designer, da análise de dados (GA4, Hotjar, Mouseflow e 243 relatos) até um protótipo funcional em código, testado com 8 pessoas em 4 rodadas.

**Resultado até agora:** 4,2/5 de facilidade, 27 de 33 problemas corrigidos antes do lançamento e uma regra de mapa que evita custo de Seats.io. O combo automático, que propus, foi aprovado e está em desenvolvimento. O site ainda não foi lançado; o A/B contra a home atual já está definido.

Na Uhuu, a maior perda do funil acontece antes do carrinho: 63% das pessoas param entre a página do evento e a escolha de setores, e 75% param entre setores e login. Liderei a frente de UX da Nova Experiência, o novo site da Uhuu.com, da análise de dados à validação com usuários.

Fui o único designer do projeto. Revisei o design anterior, de cerca de três anos, à luz de dados atuais: Mouseflow, Hotjar, GA4, 243 relatos de clientes e acompanhamentos com os times de Operação e Relacionamento. Como ele não resolvia os problemas de hoje, refiz a experiência do zero, apoiada no [Uhuu Design System](/uhuu-design-system), que também criei: redesenhei a home e uni a página do evento e a compra em uma só tela. Construí um protótipo funcional no Kiro e testamos com 8 pessoas em 4 rodadas.

Também comparei duas formas de oferecer desconto para grupos: pacotes separados e cortesia automática. A cortesia automática foi a preferida, foi aprovada pelas áreas e está em desenvolvimento.

Dá para testar a compra no [protótipo funcional](https://vinisvinig.github.io/kiro-testes/#/), que construí no Kiro e publiquei no meu GitHub (acesso com senha, enviada sob pedido). Os eventos Guns N’Roses e Kim Walker-Smith mostram a cortesia automática.

| Visão geral | Informação |
| --- | --- |
| Empresa | Uhuu.com, plataforma de venda de ingressos |
| Meu papel | Product Designer, único designer do projeto |
| Período | 2026, logo após o projeto Contas. Em andamento |
| Plataformas | Site responsivo, com foco em mobile (cerca de 90% dos acessos) |
| Equipe | Produto (moderação dos testes), PO do projeto Contas (área de perfil), Marketing, Tecnologia e áreas de negócio |
| Ferramentas | Figma, Kiro, ChatGPT, Mouseflow, Hotjar, GA4, Notion |
| Status | Ainda não lançado; o combo automático foi aprovado e está em desenvolvimento |
| Protótipo | Funcional, feito por mim no Kiro, com acesso por senha: [abrir o protótipo](https://vinisvinig.github.io/kiro-testes/#/) |

## O problema

As pessoas chegam com intenção de compra, mas a jornada as faz voltar atrás. No funil acumulado de janeiro a maio de 2026, só 2,1% de quem abriu a página de um evento concluiu a compra. E cerca de 90% dos usuários acessam pelo celular, então desenhei e testei pensando primeiro na tela pequena.

| Etapa | Pessoas | Perda na etapa |
| --- | --- | --- |
| Home | 8,08 mi | – |
| Página do evento | 7,11 mi | −12% |
| Setores | 2,61 mi | −63% |
| Login | 650 mil | −75% |
| Carrinho | 327 mil | −50% |
| Pagamento | 249 mil | −24% |
| Cartão ou PIX | 240 mil | −3% |
| Compra concluída | 147 mil | −39% |

Três sinais apontavam para a mesma causa.

**A informação e a compra estavam em páginas diferentes.** No GA4, o caminho mais comum no evento Flashdance foi Evento → Setores → Evento → Setores. A pessoa voltava para conferir data, local, preço e descrição antes de decidir.

**A área mais nobre da home não levava ao evento.** Uma grade de botões de locais ocupava o espaço logo abaixo da busca e recebia uma fração mínima dos cliques.

**Não havia evidência de usuário para decidir.** No último ano, o site não tinha passado por nenhum teste A/B ou pesquisa, e a busca interna nem era medida corretamente.

O custo disso aparece no atendimento: 45.834 tickets em seis meses, de outubro de 2025 a março de 2026. E 34,98% dos novos cadastros de 2026 nunca fizeram uma compra.

Para entender o que as pessoas relatam, classifiquei 243 relatos de clientes sobre a jornada de compra (171 tickets e 72 do Reclame Aqui, de dezembro de 2025 a maio de 2026):

| Etapa da jornada | Relatos |
| --- | --- |
| Validação do pagamento por código na fatura | 112 |
| Navegação, seleção e continuidade da compra | 49 |
| Pagamento, confirmação e Meus Ingressos | 46 |
| Clareza sobre o seguro Ingresso Protegido | 28 |
| Cupom, desconto, benefício e tipos de ingresso | 8 |

A validação por código e o login ficam com outros projetos, como o Contas. A Nova Experiência ataca o que acontece antes e durante a escolha: navegação, clareza de preço, seguro e descontos.

<!-- secao -->

## Meu papel

Fui o único designer da Nova Experiência e desenhei a experiência de ponta a ponta, usando o design system que eu mesmo criei. Analisei os dados de uso e escrevi o relatório que embasou a nova home. Desenhei a home, a página do evento e o fluxo de compra no Figma, e construí o protótipo funcional no Kiro com três variantes de desconto para grupos.

Planejei os testes com usuários e escrevi o roteiro, com perguntas extras da PO. Conduzimos as sessões em dupla e revezávamos: em uma eu entrevistava e ela anotava, na seguinte invertíamos. Organizei as evidências por etapa da jornada e transformei cada achado em ajuste no protótipo. Também especifiquei uma solução paliativa para o site atual, que reduz o custo do mapa de assentos.

Antes de desenhar, revisei o design anterior, feito por outro designer cerca de três anos antes (análise de UX/UI em abril e análise crítica em junho) e acompanhei presencialmente os times de Operação, por 3h30, e de Relacionamento, por 2h.

A área de perfil do usuário faz parte do site, mas pertence ao projeto Contas. Comecei os layouts, e o Lorenzo, PO do Contas com experiência em design, finalizou as telas seguindo o design system. Eu revisei e aprovei a versão final.

As decisões de negócio, como aprovar o combo automático, ficam com as áreas da Uhuu. Meu papel foi gerar as evidências para essa decisão.

## Discovery

Comecei revisando o que já existia e ouvindo quem atende o cliente. Depois, os dados mostraram que a home gastava sua área mais visível com o que as pessoas menos usavam.

### Ponto de partida: um design de três anos

Existia um design anterior, feito por outro designer cerca de três anos antes, com home, busca e página do evento. Em abril, fiz uma análise de UX/UI dessas telas em modo claro e escuro e priorizei os ajustes com MoSCoW:

- A fonte padrão do Figma deu lugar à Barlow, usada em toda a comunicação da Uhuu.
- As categorias, que ocupavam 4 linhas de cards grandes, viraram atalhos compactos.
- Faltavam filtros, ordenação e breadcrumb nas páginas de resultado, e o header nas páginas de erro.
- Textos secundários em cinza claro ficavam no limite do contraste mínimo da WCAG.

Em junho, consolidei os dados de funil e de atendimento numa análise crítica que redirecionou o projeto para três pilares: descoberta eficiente, jornada sem fricção e transparência de preço e setores.

A conclusão foi que ajustar não bastava. O design antigo não resolvia os problemas que os dados de hoje mostravam, então refiz a experiência do zero, apoiando as telas no design system que criei.

### Ouvindo quem atende o cliente

Passei uma tarde com o time de Operação e outra com o de Relacionamento. Três pontos voltaram para o desenho do site:

- **Seguro:** clientes entendem o Ingresso Protegido como um cancelamento livre e o acionam fora do prazo. A recomendação foi mostrar o que cobre e o que não cobre com o mesmo destaque.
- **Dúvidas evitáveis:** muitos contatos perguntam sobre local, lugar e troca de assento, informações que já estão no site mas não ficam visíveis.
- **Mapa de assentos:** montar um mapa no Seats.io pode levar dias, e o mapa interativo carregava até para quem ia comprar pista.

### A home: quem recebe os cliques

No Mouseflow, entre 30/07 e 10/08/2026, as páginas ligadas aos 17 botões de locais, que chamamos de vitrines, somaram 983 dos 34.698 cliques do site. As categorias somaram 5.

| Elemento da home | Cliques | Participação |
| --- | --- | --- |
| Vitrines de locais (17 botões) | 983 de 34.698 no site | 2,83% |
| Categorias | 5 de 34.698 no site | 0,014% |
| Pop-up de seleção de cidade | 260 de 872 na home (julho) | 29,82% |

O uso das vitrines era concentrado: duas delas, Teatro Riachuelo Natal e Teatro Bradesco SP, tinham 55,44% dos cliques do grupo. Outras chegavam a zero. No mapa de calor, a atenção ia para a busca, o banner e os cards de evento.

O pop-up de cidade era obrigatório e distorcia a leitura: quase 3 em cada 10 cliques da home eram só para fechá-lo ou preenchê-lo. Excluí esses cliques da comparação.

Recomendei tirar as vitrines da primeira dobra e priorizar busca, eventos em alta e agenda local. As páginas dos locais continuam existindo para SEO e campanhas. Deixei explícito no relatório um limite do método: o export do Mouseflow é agregado por página de destino, e não por botão. Por isso, recomendei medir o clique por elemento ou rodar um teste A/B antes do lançamento.

Levei a recomendação ao CEO e aos heads de Marketing, Negócio e Operação, e ela foi aprovada. Precisei insistir com os dados e negociar:

- **Vitrines:** saíram da home, mas as páginas continuam no ar. As pessoas chegam nelas por e-mail marketing, Instagram e Google, e não pela home.
- **Categorias:** ficaram menores e subiram na página. A regra combinada é simples: se não receberem cliques depois do lançamento, voltam para baixo.

### O mapa de assentos também custava dinheiro

O mapa interativo usa o Seats.io, que cobra por assento usado: cada lugar reservado ou selecionado conta, inclusive em áreas de pista. No plano Gold, o assento adicional custa €0,12. No site atual, a pista passava pelo mapa interativo mesmo sem lugar marcado.

Especifiquei um modelo híbrido. Ele já entrou no site atual como solução paliativa e, na Nova Experiência, vale para todos os eventos. Na pista, a seleção é por tipo e quantidade, sem carregar o Seats.io. Nos setores de lugar marcado, aparece primeiro uma prévia estática e leve do local. O mapa interativo só carrega quando a pessoa escolhe um setor com assento marcado.

É uma regra de negócio mais do que de usabilidade. Nos testes, as pessoas gostavam de clicar no mapa, mas na pista a posição não muda nada e o mapa estático já mostra onde fica cada setor. A economia ainda não foi medida: ela depende de quantos ingressos de pista deixam de passar pelo Seats.io.

### O que as pessoas precisam saber antes de comprar

Nas perguntas de hábito, no início de cada teste, os participantes repetiram o que precisam antes de comprar: preço, tipos de ingresso como meia-entrada, data e localização do setor. A maioria compra pelo celular e para mais de uma pessoa.

### Referências

Mapeei o fluxo antigo numa matriz CSD (certezas, suposições e dúvidas) e estudei concorrentes no celular. Cada referência respondeu a uma pergunta específica.

| Referência | O que levei para a Uhuu |
| --- | --- |
| Fever e Sympla | Informação do evento e compra na mesma página |
| Buyticket | Busca com sugestões e quantidade de ingressos visível |
| Petlove | Checkout em etapas que se revelam uma de cada vez |
| Shopee | Saldo da carteira aplicado com um toque, base das Moedas Uhuu |
| iFood | Desconto de cupom e benefícios destacados no resumo |

### Imersão: da referência à jornada votada

A jornada não saiu de uma opinião só. Num dia de imersão, em 22/09/2026, partimos do benchmark de nove plataformas de ingressos e de seis fluxos de compra percorridos no desktop e no celular. Cada participante gerou uma jornada para a Uhuu com uma ferramenta de IA diferente: Manus, Lovable, Stitch, Kiro e Figma.

Colocamos os prints lado a lado no FigJam e cada pessoa votou nas melhores soluções de cada etapa. As mais votadas viraram uma jornada única, a base da Nova Experiência. Desenhei essa jornada no Figma, primeiro no desktop, e levei para o Kiro, que já entregava as telas responsivas. Com o protótipo estável, passei o mobile para o Figma.

## Decisões de design

Cada decisão responde a um dos sinais do discovery. O princípio foi um só: a pessoa precisa decidir sem sair da tela em que está.

### 1. Uma home que leva ao evento

A busca foi para o topo, com campo de data. Logo abaixo vêm o destaque principal, as categorias como atalhos e a seção Em alta agora, com selos como Mais vendidos, Acabando e Últimos ingressos. Depois vêm a agenda da cidade, as coleções e, no fim, as casas de show. Cada card de evento já mostra a faixa de preço, como “De R$ 89 a R$ 450”, para a pessoa comparar antes de clicar.

### 2. Informação e compra na mesma página

Para acabar com o vai-e-volta entre evento e setores, a página do evento ganhou duas abas: Informações do evento e Comprar ingressos. Fever e Sympla já seguem esse modelo, e a Sympla foi a referência mais citada pelos participantes dos testes. Na aba de informações, os ingressos aparecem em uma tabela por setor, com preço, taxa e total, junto de local, horário, classificação, acessibilidade, estacionamento e pontos de venda.

### 3. Preço total desde o primeiro clique

A pessoa vê o preço “a partir de”, a taxa e o total à vista já na página do evento. Na compra, o resumo do pedido fica fixo ao lado no desktop e numa barra inferior no celular, e se atualiza a cada ingresso adicionado. No cartão, cada opção de parcelamento mostra o total com juros.

### 4. Setor livre ou assento marcado, sem adivinhar

Os setores ficam em uma lista única. Os de lugar marcado têm um selo próprio, e só eles abrem o mapa interativo. O mapa do local aparece como referência ao lado da lista.

No evento da Kim, testamos escolher primeiro todos os assentos e depois todas as tarifas. Alguns participantes disseram preferir esse modelo, mas na prática se perdiam menos escolhendo um assento e a tarifa dele por vez, principalmente no celular. A jornada ficou assim: um assento, uma tarifa.

### 5. Reserva visível

Um temporizador mostra por quanto tempo os ingressos ficam reservados. Isso responde a um medo comum: perder o lugar durante o cadastro.

### 6. Um checkout que se revela em etapas

O checkout virou uma jornada progressiva: resumo e cupom, seguro, Clube Planeta, entrega e pagamento, e cada etapa libera a próxima. A referência foi o checkout da Petlove. O seguro começa desmarcado, com o botão “Continuar sem seguro” em destaque, e cada oferta abre em camadas: o que cobre, o que não cobre e quem opera o seguro.

O seguro começa desmarcado. Marcar por padrão colocaria no total um custo que a pessoa não escolheu, um dark pattern. O protótipo e o Figma seguem essa regra.

### 7. Todos os estados, e não só o caminho feliz

Só o fluxo de compra no celular tem 32 telas no Figma, da página do evento ao pedido confirmado. Além delas, desenhei os estados que costumam ficar para depois: carregamento, busca sem resultado, páginas de erro, reserva acabando, tempo esgotado, evento encerrado com a opção Avise-me, fila virtual para eventos concorridos, validação de cartão parceiro, dois cupons no mesmo pedido, endereço de entrega e pagamento recusado. Também entraram modo escuro, atalhos de acessibilidade e o aviso da Lei Brasileira de Inclusão.

## O experimento do combo

O desconto para grupos só funciona se a pessoa não precisar procurá-lo. Na primeira rodada, ninguém comprou o combo quando ele era uma opção separada. Na comparação direta, o modelo em que o desconto entra sozinho foi o preferido.

### O combo que ninguém comprava

O desenho partiu das regras que Operação e Produto fecharam para o MVP do combo, em agosto: um combo por pedido, ingressos de um mesmo setor e composição de inteiras com uma cortesia de valor zerado. A pergunta para o design era como mostrar isso sem que a pessoa precisasse procurar.

Na primeira versão, o combo era um caminho à parte: a pessoa escolhia entre Ingresso e Pacote de ingressos. No cenário “você vai com mais 4 amigos, encontre a opção mais vantajosa”, um participante comprou cinco ingressos avulsos e nunca abriu os pacotes. Outros clicaram no combo só para entender o que era e seguiram pelo menor preço.

Um participante explicou o motivo: para ele, “combo” lembrava pipoca e refrigerante de cinema, e não desconto em ingresso. O nome e a posição da oferta escondiam a vantagem.

### Três variantes no protótipo

Para comparar, montei três eventos no protótipo, cada um com uma regra.

| Evento | Como o desconto aparece | Resultado |
| --- | --- | --- |
| O Estranho Mundo de Jack | Pacotes separados: cinco opções de 5 ingressos, escolhidas antes do setor | Descartado. Nota 3 de 5 na comparação direta; nomes e benefícios parecidos confundiram |
| Guns N’ Roses | Cortesia automática: a cada 5 ingressos, 1 sai de graça, com um contador mostrando quanto falta | Aprovado no teste. Nota 4 de 5 na comparação direta |
| Kim Walker-Smith | Duas regras automáticas ao mesmo tempo: 5 inteiras dão 1 grátis; 2 inteiras e 1 meia dão a meia grátis | Testado com usuários. A regra dupla segue em validação com as áreas de negócio |

Na variante automática, o desconto aparece no resumo como uma linha própria. Por exemplo, 5 inteiras de R$ 195,50 viram 4 pagas e 1 cortesia, com R$ 195,50 a menos no total.

O que ainda precisa de ajuste: o participante que preferiu o automático entendeu que, ao comprar cinco, ganharia um sexto. A regra real é outra: cinco no total, um deles grátis. A próxima versão precisa dizer quantos ingressos são pagos e quantos são cortesia antes do clique, e não só no resumo.

Na quarta rodada, depois dos ajustes no texto, o resultado foi outro. O participante entendeu o benefício progressivo logo de cara e decidiu levar mais um ingresso para ganhar a cortesia: fechou com 4 inteiras e 1 ingresso grátis de Pista Premium e deu nota 5 para a facilidade da compra.

## Validação com usuários

Testamos o protótipo com 8 pessoas em 4 rodadas, entre 10 e 18 de novembro de 2026. A nota média de facilidade foi 4,2 de 5, considerando as 7 notas registradas, e o pagamento foi apontado como a parte mais fácil.

Cada sessão tinha perguntas de hábito, um cenário de compra e perguntas pós-teste, e o participante gravava a tela. As notas eram feitas ao vivo, então cada evidência do painel aponta para o trecho da gravação. Os cenários cobriram compra padrão, escolha de assentos lado a lado, cupom com cartão recusado e compra em grupo. Entre uma rodada e outra, eu corrigia o protótipo e testávamos de novo.

| Rodada | Participante | Perfil de compra | Dispositivo | Cenário | Nota (1 a 5) |
| --- | --- | --- | --- | --- | --- |
| 10/11 | P1 | Eventual, compra para a família | iPhone | Compra padrão | 4,5 |
| 10/11 | P2 | 2 vezes por ano | Computador | Assentos lado a lado | 5 |
| 10/11 | P3 | 1 vez por ano | Android | Cupom e cartão recusado | 3 |
| 10/11 | P4 | Raro, compra só para si | Celular | Compra para 5 pessoas | 4 |
| 12/11 | P5 | 4 a 5 vezes por ano | iPhone | Compra para 5 pessoas, com cadeira | 4 |
| 12/11 | P6 | Baixa frequência | Celular | Compra livre | Não registrada |
| 17/11 | P7 | 3 vezes por ano | Celular | Combo automático x pacotes | 4 (automático) e 3 (pacotes) |
| 18/11 | P8 | Menos de 5 vezes por ano | Celular | Compra livre, com benefício progressivo | 5 |

### O que aprendi e o que mudou

Organizei 33 evidências em seis etapas da jornada, cada uma com o print e o trecho da gravação. Ao fim da quarta rodada, 27 estavam resolvidas no protótipo, 5 foram descartadas com justificativa registrada e 1 seguia em revisão.

A quarta rodada, em 18/11, trouxe pontos novos de descoberta no celular: o campo de busca começava fora da vista, a busca não sugeria o evento quando o nome era digitado de outro jeito (“Guns and ro”) e o banner do evento ocupava boa parte da tela. O participante também pediu para ver o mapa antes dos tipos de ingresso e disse que sairia para procurar um cupom antes de pagar. Foi uma intenção declarada, não um abandono observado.

| Achado | Evidência | O que mudou |
| --- | --- | --- |
| Ninguém queria ler seguro e clube | Blocos longos antes do pagamento. Ao recusar o seguro, a rolagem automática fez um participante achar que tinha voltado no fluxo | Redesenhei a etapa com benefício, preço e “Continuar sem” em destaque, e a tela deixou de rolar sozinha |
| Preços e tipos de ingresso ficavam escondidos | Uma participante não quis avançar sem ver valores e precisou de ajuda para achar a meia-entrada | Preço, taxa e total passaram a aparecer na página do evento e no card de cada setor |
| O “a partir de” confundia | O menor preço exibido era o da meia (R$ 89), e a inteira custava R$ 178 | Em revisão: dizer a qual tarifa o menor preço se refere |
| O mapa de referência parecia clicável | Três participantes tocaram no mapa estático esperando escolher o lugar ali | Em revisão: sinalizar que é referência e ligar mapa e lista de setores |
| Escolher o tipo de ingresso cadeira por cadeira cansava | Dois participantes pediram para escolher todos os lugares primeiro e definir inteira ou meia depois. Um terceiro preferiu o contrário | Em aberto: depende do que a integração com o Seats.io permite |
| O limite do cupom não ficava claro | Um participante achou que o desconto valia para todos os ingressos | Em revisão: mostrar quantos ingressos recebem o desconto e o valor em reais |

Algumas falhas eram do protótipo, e não do design: a tela parava no rodapé depois do login, não subia ao escolher PIX e mostrava parcelamento na tela do QR Code. Separei essas falhas dos achados de experiência para que não contaminassem a análise. As duas falhas do PIX já foram corrigidas.

O que funcionou e deve ser mantido: participantes descreveram a compra como “simples, clara, limpa” e “simples, rápido, seguro”. Outro achou a jornada mais rápida e com menos passos que a atual. A recuperação do cartão recusado foi fácil e intuitiva.

<!-- secao -->

## IA no processo

Usei IA para chegar mais rápido ao teste com usuário, e não para pular etapas de decisão.

**Protótipo funcional no Kiro, com Claude Opus.** Construí e publiquei o protótipo no meu GitHub. Em vez de um protótipo de cliques no Figma, os participantes usaram um site que calcula preço, taxa, cupom e cortesia de verdade, com login, cartão recusado e PIX simulados. Isso permitiu testar regras de negócio, como o combo automático, que um protótipo estático não mostraria. As quatro rodadas couberam em nove dias, com o protótipo corrigido entre elas.

**Síntese das evidências.** Usei o ChatGPT para organizar os feedbacks em um painel por etapa da jornada, com o print e o minuto da gravação. Revisei cada registro contra o vídeo e o roteiro, e separei o que era opinião de um participante do que se repetia entre vários.

**Exploração.** No Brainstorm do Figma há telas e cards gerados com IA como ponto de partida, lado a lado com os concorrentes. Elas serviram para abrir alternativas, e as decisões vieram dos dados e dos testes.

O custo também apareceu: algumas falhas da segunda rodada vinham do protótipo gerado, e não do design. Por isso, cada achado no painel indica se é problema de experiência ou do protótipo.

## Resultados e limites

A Nova Experiência ainda não foi lançada, então ainda não há impacto em conversão para mostrar. O que existe hoje é uma recomendação para a home baseada em dados, com método e limites documentados, e uma regra de carregamento do mapa que evita o custo do Seats.io em setores sem assento marcado.

Também existe um protótipo funcional validado com 8 pessoas, com nota média de 4,2 de 5, e 33 evidências com print e gravação, num site que até junho não tinha passado por nenhum teste ou pesquisa no último ano. A cortesia automática, que propus para o desconto de grupo, foi aprovada pelas áreas e está em desenvolvimento.

### Limites

Oito participantes mostram problemas, mas não medem proporções. A comparação direta entre os modelos de combo foi feita por uma pessoa, e a cortesia automática foi testada por duas, com leituras diferentes da regra. O recrutamento foi por conveniência, e parte dos participantes trabalha com design ou em empresas próximas da Uhuu. Os dados do Mouseflow são agregados por página, e não por botão da home.

### Como vamos medir depois do lançamento

As métricas principais são a passagem da página do evento para a escolha de setores, hoje com perda de 63%, e de setores para login, hoje com perda de 75%. Também vamos acompanhar a conversão a partir da página do evento, hoje em 2,1%, o uso da busca e os cliques em eventos na home, num teste A/B contra a home atual. Para o combo, a medida é a quantidade de pedidos com cortesia aplicada e o tamanho médio do pedido.

## O que este projeto demonstra

**Decidir com dado e dizer até onde ele vai.** A recomendação da home veio com os números e com o limite do método.

**Design que considera custo.** A regra do mapa de assentos reduz um custo por uso sem piorar a escolha do lugar.

**Testar regra de negócio, e não só tela.** O protótipo funcional permitiu comparar modelos de desconto com preços calculados de verdade.

**Iterar rápido entre rodadas.** Cada achado virou ajuste no protótipo antes da rodada seguinte.

**Separar sinal de opinião.** Alguns participantes disseram preferir escolher todos os assentos antes das tarifas, mas se perdiam menos escolhendo um assento e uma tarifa por vez. Fiquei com o que observei, e não com o que foi dito.
