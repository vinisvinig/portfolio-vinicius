---
titulo: Como automatizar protótipo com o design system
tag: Design System
categorias: Design System, Processo
leitura: 3 min de leitura
data: 2026-12-17
capa: AfNgiggrym4kZa9VXiGREuqkc.jpg
capa_alt: Como automatizar protótipo com o design system
resumo: Como uma tela de referência e um bom design system fizeram a IA gerar 90% das variações da confirmação de compra da Uhuu.
---

Um design system bem feito não serve só para manter consistência. Ele vira o material que a IA usa para montar telas. Quanto melhor o DS, menos você corrige depois.

## O exemplo real: confirmação de compra da Uhuu

O QA me mandou prints de todas as variações da página de confirmação de compra. Eram muitas: tipos de ingresso, formas de pagamento, estados diferentes.

O que eu fiz:

1. **Uma tela de referência.** Gerei a primeira tela com a IA do Figma usando o DS e corrigi à mão até ficar certa.
2. **Protegi o que não podia mudar.** O bloco do parceiro (Compra e Volta) ficou fixo, sem a IA redesenhar.
3. **A IA gerou o resto.** A partir da referência, as outras variações saíram automáticas.
4. **Mobile igual.** Ajustei header, navbar e alguns componentes, e a IA fez o resto.

No fim, fiz cerca de 10% das telas. Os outros 90% foram gerados pela IA e revisados por mim.

![Confirmação de compra antes e depois, com o design system](/assets/img/AfNgiggrym4kZa9VXiGREuqkc.jpg)

## O que o DS precisa ter para isso funcionar

- **Tokens com nome claro.** "primary-500" a IA entende. "rosa novo 2" não.
- **Componentes com variantes completas.** Se o estado de erro não existe no DS, a IA inventa um.
- **Regra documentada.** Tokens e regras precisam estar escritos de um jeito que a IA consiga seguir.
- **O mesmo nome no Figma e no código.** Na Uhuu, os tokens estão em React e Tailwind, no repositório. Uma ferramenta de IA no código usa os mesmos tokens e as mesmas telas.

![Tokens de cor do design system da Uhuu](/assets/img/ARd8blS24hs2ftrHRXxgKVJ4a8k.jpg)

## Do protótipo navegável ao protótipo funcional

Para o teste da Nova Experiência, fui além do Figma. Usei o Kiro com Claude para montar um protótipo em código que calculava preço, taxa, cupom e cortesia de verdade, com login simulado, cartão recusado e PIX. Dava para testar regra de negócio, não só tela. Foram 4 rodadas em 9 dias, ajustando entre uma e outra.

![Protótipo funcional: checkout com cortesia](/assets/img/F75TVLnpF0iZEd09389KuKBC9TI.jpg)

## O custo

Automatizar não tira o trabalho de revisar. No teste, alguns problemas vieram do protótipo gerado, não do design. Por isso marquei cada achado como problema de UX ou bug do protótipo. Se você não separa, acaba corrigindo o design por causa de um bug.

## Resumindo

1. Monte o fluxo.
2. Faça uma tela de referência bem feita com o DS.
3. Deixe a IA gerar as variações.
4. Revise tudo.

O DS é o que faz o passo 3 dar certo.
