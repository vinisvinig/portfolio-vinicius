---
titulo: Design system não é biblioteca de componentes
tag: Design System
categorias: Design System
leitura: 3 min de leitura
data: 2026-12-14
capa: G6JQwSHsFZMnIJ625rFqJfLOTNw.jpg
capa_alt: Design system não é biblioteca de componentes
resumo: O difícil não é desenhar o botão. É fazer as pessoas usarem o mesmo botão. O que aprendi criando o DS da Uhuu do zero e trabalhando com o do SESI-RS.
---

Trabalhei com design system no time de produto do SESI-RS e criei do zero o da Uhuu. A lição que se repetiu nos dois: o difícil não é desenhar o botão. É fazer as pessoas usarem o mesmo botão.

![Design system da Uhuu](/assets/img/G6JQwSHsFZMnIJ625rFqJfLOTNw.jpg)

## O que um DS resolve de verdade

Quando entrei na Uhuu, não existia design system. O visual era inconsistente entre as telas. A identidade nova do Marketing não conversava com o produto, e cada mudança visual virava retrabalho no código.

Um DS resolve três coisas:

1. **Consistência.** O usuário aprende uma vez e reconhece em todo lugar.
2. **Velocidade.** Ninguém redesenha o que já existe.
3. **Uma língua comum.** Design, Marketing e Desenvolvimento chamam a mesma coisa pelo mesmo nome.

Se o seu DS só resolve a primeira, ele é um kit de UI bonito. Também tem valor, mas é outra coisa.

## Começa pelas fundações

Antes de componente, vem fundação. Na Uhuu:

- **Cor:** o rosa da marca (#EE3680) virou uma escala de 11 tons (50 a 950), assim como as cores secundária e neutra. A paleta ficou em três grupos: principais, suporte e semântica (sucesso, erro, alerta).
- **Tipografia:** Barlow Semi Condensed, 13 tamanhos em 4 pesos, 52 estilos.
- **Contraste:** as escalas foram montadas mirando WCAG AA.

![Escalas de cor do design system da Uhuu](/assets/img/ARd8blS24hs2ftrHRXxgKVJ4a8k.jpg)![Tipografia do design system da Uhuu](/assets/img/RLrA19hFc9Uf8O00Ak11RgWoM.jpg)

Quem pula essa parte e vai direto para os componentes acaba com 30 botões que parecem iguais e não são.

## Componentes: reaproveite o que der

Não comecei do zero absoluto. Peguei componentes que já tinham variantes prontas e adaptei para a marca. Isso economizou semanas. O DS hoje tem mais de 2.600 componentes e variantes, e só os botões passam de 400 variações entre cor, estilo, estado e tamanho.

![Variações de botão do design system da Uhuu](/assets/img/nKN1KjFInAns7MJnubZ0zIY0DY.jpg)

## O DS tem que existir no código

Um DS que só existe no Figma vira documentação que ninguém lê. Na Uhuu, os tokens e componentes foram para React e Tailwind, e eu trabalhei direto no repositório no GitHub. Assim, o nome da cor no Figma é o mesmo nome no código.

## No SESI: vários produtos, várias realidades

No SESI-RS, o time de produto usava a ATLAS, um design system compartilhado entre os designers. Mesmo assim, cada produto tinha um contexto diferente: aplicativo para o público, sistema interno, plataforma de saúde. Em alguns, o DS foi completo. Em outros, como no Mentis360, ficou num style guide com cores, padrões e componentes reutilizáveis, sem chegar a um DS formal. E está tudo bem: o tamanho do DS acompanha o tamanho do problema.

![Estados de botão na ATLAS - design system do time de produto do SESI-RS](/assets/img/bN9sEEb153usHjrtnYE5JaTlM4.png)

O ganho apareceu depois. Na Linha de Cuidados, reaproveitei dois design systems do SESI que já existiam.

## O que eu faria igual em qualquer DS

- Fundação antes de componente.
- Nome igual no Figma e no código.
- Tratar o DS como produto vivo, que evolui a cada projeto. O primeiro projeto que usou o DS da Uhuu foi o de login, e os dois evoluíram juntos.
- Combinar quem decide o quê. Na Uhuu, montei um processo de comunicação entre Design, Marketing e Desenvolvimento para isso.

Design system é infraestrutura. Quando funciona, ninguém fala dele. Só fica tudo mais rápido.
