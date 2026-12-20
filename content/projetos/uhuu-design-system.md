---
titulo: Uhuu Design System
descricao: Design system da Uhuu: base do produto e de telas geradas com IA.
rotulo: Design System
destaque: nao
ordem: 4
imagem1: G6JQwSHsFZMnIJ625rFqJfLOTNw.jpg
imagem2: ARd8blS24hs2ftrHRXxgKVJ4a8k.jpg
imagem3: RLrA19hFc9Uf8O00Ak11RgWoM.jpg
imagem4: nKN1KjFInAns7MJnubZ0zIY0DY.jpg
imagem5: AfNgiggrym4kZa9VXiGREuqkc.jpg
---

## O Desafio: Caos Visual e Débito Técnico

O cenário inicial apresentava desafios significativos:

- **Inconsistência Visual:** Múltiplas identidades visuais ativas, algumas com mais de 9 anos de defasagem. <span class="lgap"></span>

- **Débito Técnico:** O time de desenvolvimento acumulava problemas ao tentar manter componentes não padronizados. <span class="lgap"></span>

- **Desconexão:** Falta de alinhamento entre a nova identidade da marca definida pelo Marketing e a interface do produto.

O objetivo não era apenas criar uma biblioteca de componentes bonita, mas estabelecer uma infraestrutura escalável para os times de engenharia.

<!-- secao -->

## Estratégia e Abordagem

Adotei uma abordagem focada em **eficiência, adoção e impacto de negócio.** A Uhuu não tinha design system, então criei o dela do zero. Para acelerar, reaproveitei componentes com variantes prontas e fui adaptando tudo à identidade visual e às necessidades de interface da marca: criar componente por componente levaria muito mais tempo, do mesmo jeito que um desenvolvedor não reescreve um código que já existe. Essa adaptação continua, porque o design system é vivo e evolui a cada projeto.

### 1. Auditoria e Engenharia de Cores

A primeira etapa foi decodificar a identidade visual da Uhuu para o ambiente digital, partindo do **"Rosa Uhuu" (#EE3680)** definido pelo Marketing.

- **Matemática das Cores:** Gerei escalas tonais completas (11 steps, de 50 a 950) para as cores Brand (Primária, Secundária e Neutro), garantindo contraste acessível (WCAG AA). <span class="lgap"></span>

- **Arquitetura Semântica:** Separei a paleta em três categorias lógicas: Principais (Identidade da marca), Suporte (Paleta ampla para contextos específicos) e Semântica (Cores funcionais mapeadas universalmente). <span class="lgap"></span>

- **Gradientes Baseados em Dados:** Analisei o comportamento visual da marca no Instagram e padronizei os gradientes em tokens reutilizáveis, garantindo consistência entre marketing e produto.

### 2. Conectando Design e Código

O maior valor de um Design System está na sua adoção pela engenharia.

- **Tokens e Componentes em React:** Atuei diretamente no repositório (GitHub) atualizando a biblioteca em React/Tailwind. Corrigi lógicas de renderização e refinei a escala tipográfica (Barlow Semi Condensed, 52 estilos: 13 tamanhos em 4 pesos). Só os botões somam mais de 400 variações, entre cores, estilos, estados e tamanhos. <span class="lgap"></span>

- **Agnosticismo de Ferramenta:** Defendi uma visão estratégica onde a biblioteca é uma ferramenta, não um padrão. A engenharia tem liberdade para usar o framework mais produtivo, desde que ele seja adaptado para refletir a identidade visual da Uhuu.

### 3. Design system como base para a IA

O objetivo de um design system é acelerar o time, e a IA deixou isso ainda mais claro. Tokens, componentes e regras documentadas viram instruções que a IA consegue seguir. Assim, até quem não domina regras de design consegue gerar uma tela com hierarquia visual, alinhamento e padrão corretos. Telas geradas só com IA, sem um sistema por trás, costumam sair bonitas, mas sem padrão.

- **Redesign da confirmação de compra:** eu não tinha acesso às telas originais, então o QA me enviou prints de todas as variações da página. Fiz uma tela com a IA do Figma usando o design system e ajustei à mão o que ela não acertou. Mantive as regras que não dependiam do design, como o bloco do programa Compra e Volta, que é um conteúdo embutido de parceiro e precisa ficar como está. A partir dessa referência, a IA gerou as outras variações. <span class="lgap"></span>

- **Mobile:** o mesmo processo. Ajustei uma tela (cabeçalho, navbar e alguns componentes) e a IA fez as demais. Fiz cerca de 10% do trabalho de tela; os outros 90% foram gerados pela IA e revisados por mim.

Como tudo segue o mesmo padrão, o desenvolvimento também pode levar as telas e os tokens para a própria IA de código e chegar ao mesmo resultado.

<!-- secao -->

## O Impacto

Não medi o tempo de forma controlada. Os números abaixo são minha estimativa, comparando com projetos anteriores.

- **Escala:** cerca de 1.000 componentes e variantes no primeiro mês, feitos à mão, e mais de 2.600 hoje, já com apoio de IA. <span class="lgap"></span>

- **Protótipos novos:** de 50% a 60% mais rápidos. Projetos que levavam meses passaram a levar semanas. <span class="lgap"></span>

- **Redesigns:** ainda mais rápidos, porque a estrutura e os dados já existem. Na confirmação de compra, a IA gerou cerca de 90% das telas a partir de uma referência por plataforma. <span class="lgap"></span>

- **Projeto Contas:** foi o primeiro projeto a usar o design system, e os dois evoluíram juntos. As primeiras telas demoraram, porque os componentes ainda estavam sendo criados; as seguintes saíram bem mais rápido, reaproveitando o que já existia. <span class="lgap"></span>

- **Consistência de marca:** marketing, design e desenvolvimento usam os mesmos tokens, documentados e prontos para uso em código. <span class="lgap"></span>

- **Liderança e alinhamento:** estabeleci um processo claro de comunicação entre Design, Marketing e Engenharia, para que o design system seja tratado como um produto vivo e colaborativo.

Isso já muda como o time trabalha. Numa reunião recente sobre um novo app, em vez de prototipar tela a tela, combinamos definir primeiro o fluxo ideal e depois gerar o protótipo com IA a partir do design system.

## Conclusão

O Uhuu Design System provou que maturidade em design não é sobre desenhar botões bonitos no Figma, mas sobre **orquestrar sistemas.** É sobre entender a matemática por trás das cores, a dor do código, a dor do desenvolvedor e o objetivo do negócio, unindo tudo isso em uma infraestrutura escalável. Com a IA, esse sistema virou também o que garante que o que é gerado rápido saia consistente.
