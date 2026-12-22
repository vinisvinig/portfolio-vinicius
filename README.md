# Portfólio Vinícius Souza Girardi

Cópia do portfólio que estava no Framer, agora como site estático no GitHub Pages.
Sem mensalidade, sem limite de CMS e com domínio próprio quando quiser.

Endereço atual: https://vinisvinig.github.io/portfolio-vinicius/

## Como funciona

- Os textos ficam em `content/`, um arquivo `.md` por item.
- O `build.py` transforma tudo em páginas HTML na raiz do repositório (`index.html`, `conteudos/`, `sobre/` etc.). Não edite essas pastas à mão: elas são refeitas a cada build.
- A cada push na `main` que mexa em `content/` ou `assets/` (e todo dia às 9h, horário de Brasília), o GitHub roda o build, faz commit das páginas e o Pages publica.
- GitHub Pages: Settings > Pages > "Deploy from a branch", branch `main`, pasta `/ (root)`.

```
content/
  artigos/   um .md por artigo
  livros/    um .md por livro
  figma/     um .md por arquivo do Figma Community
  projetos/  um .md por estudo de caso
  sobre.json textos da página Sobre
assets/      imagens, fontes, animações (Lottie), CSS e JS
site.json    endereço do site, e-mail, link do currículo, Google Analytics
```

## Publicar um artigo novo

1. Coloque a imagem de capa em `assets/img/` (ex.: `minha-capa.jpg`).
2. Crie `content/artigos/meu-artigo.md` (o nome do arquivo vira o endereço `/conteudos/meu-artigo`):

```
---
titulo: Título do artigo
tag: Pesquisa
categorias: Pesquisa, Processo
leitura: 3 min de leitura
data: 2026-12-30
capa: minha-capa.jpg
capa_alt: Descrição da imagem
resumo: Uma ou duas frases que aparecem no card.
---

Texto em Markdown. ## para subtítulo, **negrito**, - lista,
![descrição](/assets/img/outra-imagem.jpg) para imagem no meio do texto.
```

3. Faça commit e push. Pronto.

Dica: se a `data` for no futuro, o artigo fica agendado e aparece sozinho nesse dia às 9h.
Para esconder um item sem apagar, use `rascunho: sim`.

Categorias: as pílulas fixas são Pesquisa, Usabilidade, Processo, Produto, Dados, Design System e IA.
Uma categoria nova escrita no campo `categorias` vira pílula automaticamente.

## Publicar um livro

`content/livros/nome-do-livro.md`:

```
---
titulo: Nome do livro
autor: Nome do autor
categorias: UX e Design, Negócios e estratégia
ordem: 20
capa: capa-do-livro.jpg
link_amazon: https://link.amazon/XXXXXXX   (link curto de associado que o Vinícius copia na SiteStripe da Amazon; não usar link com tag no fim)
video_linkedin: (opcional) link do post no LinkedIn
video_embed: (opcional) https://www.linkedin.com/embed/feed/update/urn:li:activity:ID
sobre_o_autor: Um parágrafo sobre quem escreveu.
---

Por que eu recomendo (esse texto aparece no card e na página do livro).
```

Campo vazio some da página (sem vídeo, sem botão da Amazon etc.).

## Arquivo do Figma

`content/figma/nome.md` com `titulo`, `data`, `capa`, `link_figma` e o texto curto embaixo.

## Testar no computador

```
pip install markdown
BASE= python3 build.py --pasta --serve
```

O `--pasta` gera numa pasta separada (`_site/`) só pra teste. Não faça commit de um build feito com `BASE=` vazio na raiz.

Abra http://localhost:8000

## Domínio próprio (.com.br)

1. Registre o domínio (Registro.br).
2. No `site.json`, preencha só `"dominio": "seudominio.com.br"`. O build troca sozinho o endereço de todas as páginas, canonical, Open Graph, sitemap, robots.txt, llms.txt e gera o arquivo CNAME.
3. No Registro.br, aponte o DNS para o GitHub Pages (4 registros A: 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153, e CNAME `www` para `vinisvinig.github.io`).
4. Em Settings > Pages do repositório, preencha o domínio e marque "Enforce HTTPS".

## Formulário de contato

Usa o FormSubmit (grátis, sem cadastro). Na primeira mensagem enviada pelo site, chega um e-mail
de confirmação para vini.girardi14@gmail.com: é só clicar em "Activate" uma vez.

## SEO, IAs e ícones (gerados sozinhos pelo build)

- Cada página: title, description, canonical, Open Graph e Twitter (imagem de compartilhamento), dados estruturados (schema.org: Person, WebSite, BlogPosting, CreativeWork, BreadcrumbList).
- `sitemap.xml` (com data dos artigos), `robots.txt`, `llms.txt` (resumo do site para IAs) e `llms-full.txt` (texto completo de projetos e artigos).
- Ícones: favicon claro/escuro, `apple-touch-icon` (iPhone) e `site.webmanifest` com ícones 192/512 (Android).
- robots.txt e llms.txt só valem na raiz de um domínio: funcionam de verdade depois do domínio próprio.

## Cases em rascunho

Os 10 cases que estavam em rascunho no Framer (o Ortiz já foi publicado) estão em `content/projetos/` com `rascunho: sim`.
Com isso o build não gera página, não lista em Projetos nem na home e não põe no sitemap.
Para publicar um, troque para `rascunho: nao` (e ajuste `ordem` e `destaque` se quiser).
Atenção: o repositório é público, então esses textos e imagens podem ser lidos por quem abrir o repositório no GitHub.
