---
titulo: Dashboard Bruning
descricao: Painel de saúde e perfil dos trabalhadores de uma indústria, em três abas.
rotulo: Dashboard
destaque: nao
rascunho: nao
ordem: 9
imagem1: ZULDwP6CwSBLdykenLK0gEOL0GE.png
imagem1_alt: Capa do projeto com o logo da Bruning Tecnometal e o botão Acessar
imagem2: bruning-dashboard-pessoal.jpg
imagem2_alt: Aba Pessoal do dashboard com distribuição por idade, média e moda de idade, sexo e gênero
imagem3: bruning-dashboard-profissional.jpg
imagem3_alt: Aba Profissional com anos de casa, satisfação com o trabalho e principais motivos
imagem4: bruning-dashboard-saude.jpg
imagem4_alt: Aba Saúde com IMC médio, gestantes, dispersão de IMC e peso e evolução de dor de dente
imagem5: B52sSJUW98q8taJi2N8yGbcdgc.png
imagem5_alt: Tela de entrada com acesso separado para a empresa e para o SESI-RS
imagem5_pos: 0% 50%
---

## Resumo

**Problema:** o SESI-RS coletava dados de saúde e de perfil dos trabalhadores da Bruning Tecnometal, uma indústria metalmecânica de Panambi, mas esses dados chegavam em planilhas. A empresa e o SESI precisavam de uma forma rápida de enxergar o todo e decidir onde agir.

**O que fiz:** desenhei o dashboard em três abas (Pessoal, Profissional e Saúde), com filtros por métrica e período, a tela de entrada com acesso separado para a empresa e para o SESI-RS e os estilos de cor e gráficos para o Power BI.

<p class="sp0"></p>

| Visão geral | Informação |
| --- | --- |
| Cliente | Bruning Tecnometal, atendida pelo SESI-RS |
| Escopo | Tela de entrada, três abas de dashboard, filtros e guia de cores e gráficos |
| Dados nas imagens | Números alterados para valores fictícios |

<!-- secao -->

## Como o projeto começou

As necessidades foram levantadas num PBB (Product Backlog Building). Dali saíram pontos que guiaram o design: acesso restrito com login, três perfis de usuário com visões diferentes, envio de dados por planilha padrão e a opção de gerar um PDF do painel.

<p class="sp"></p>

## O que eu fiz

1. **Três abas por assunto:** separei os dados em Pessoal (idade, sexo, gênero), Profissional (anos de casa e satisfação com o trabalho) e Saúde (IMC, gestantes, peso, tabagismo e saúde bucal), para cada pessoa ir direto ao que precisa. <span class="lsp"></span>
2. **Números grandes no topo:** os indicadores que respondem perguntas rápidas, como a média de idade ou o IMC médio, ficam em cards grandes. Os gráficos de distribuição ficam ao lado, para quem quer o detalhe. <span class="lsp"></span>
3. **Filtros iguais em todas as abas:** métrica e período ficam sempre no mesmo lugar, então trocar de aba não muda a forma de filtrar. <span class="lsp"></span>
4. **Entrada por perfil:** a tela inicial separa o acesso da empresa e do SESI-RS, porque cada um vê os dados com um objetivo diferente. <span class="lsp"></span>
5. **Guia para o Power BI:** defini as cores e os modelos de gráfico para o painel ser montado no Power BI mantendo o layout.

<!-- secao -->

## Aprendizados

Num dashboard, o mais difícil é escolher o que fica de fora. Organizar por pergunta, e não por planilha, deixou o painel mais curto e mais útil para quem decide.
