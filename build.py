#!/usr/bin/env python3
"""Gera o site estático do portfólio a partir da pasta content/.

Uso:
    pip install markdown
    python3 build.py            # gera a pasta _site/
    python3 build.py --serve    # gera e abre um servidor local em http://localhost:8000

Configuração: veja site.json (endereço do site e caminho base).
"""
import datetime as dt
import hashlib
import html
import json
import os
import re
import unicodedata
import shutil
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).parent
CONTENT = ROOT / "content"
CFG = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))
# Domínio: basta preencher "dominio" no site.json (ex.: "viniciusgirardi.com.br").
# Com ele, o endereço vira https://dominio e o caminho base some sozinho.
if CFG.get("dominio"):
    CFG["url"], CFG["base"] = "https://" + CFG["dominio"].strip().strip("/"), ""
BASE = CFG["base"].rstrip("/")          # "" quando estiver num domínio próprio
SITE_URL = CFG["url"].rstrip("/")
# "raiz": as páginas são geradas na raiz do repositório (GitHub Pages "Deploy from a branch").
# "_site": gera numa pasta separada (útil para testar ou para Pages via GitHub Actions).
NA_RAIZ = "--pasta" not in sys.argv and CFG.get("saida", "raiz") == "raiz"
OUT = ROOT if NA_RAIZ else ROOT / "_site"
MANIFEST = ROOT / ".gerado.txt"
GERADOS = set()
TZ = dt.timezone(dt.timedelta(hours=-3))  # horário de Brasília
TODAY = dt.date.fromisoformat(os.environ["HOJE"]) if os.environ.get("HOJE") else dt.datetime.now(TZ).date()

MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto",
         "setembro", "outubro", "novembro", "dezembro"]
MESES_C = ["jan.", "fev.", "mar.", "abr.", "mai.", "jun.", "jul.", "ago.", "set.", "out.", "nov.", "dez."]

ART_CATS = ["Pesquisa", "Usabilidade", "Processo", "Produto", "Dados", "Design System", "IA"]
BOOK_CATS = ["UX e UI", "Negócios e estratégia", "Comportamento e comunicação",
             "Criatividade e carreira", "Reflexão e vida"]

# ------------------------------------------------------------------ utilidades
def esc(s):
    return html.escape(str(s or ""), quote=True)


def parse(path):
    """Lê um .md com cabeçalho '--- chave: valor ---' e devolve (meta, corpo)."""
    raw = path.read_text(encoding="utf-8")
    meta, body = {}, raw
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", raw, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line and not line.startswith("#"):
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
        body = m.group(2)
    meta["slug"] = path.stem
    return meta, body.strip()


def md(text):
    return markdown.markdown(text, extensions=["tables", "sane_lists"])


def date_of(s):
    try:
        return dt.date.fromisoformat(s)
    except Exception:
        return None


def data_curta(d):
    return f"{d.day} de {MESES_C[d.month-1]} de {d.year}" if d else ""


def data_longa(d):
    return f"{d.day} de {MESES[d.month-1]} de {d.year}" if d else ""


def cats(s):
    return [c.strip() for c in (s or "").split(",") if c.strip()]


def yes(v):
    return str(v).lower() in ("sim", "true", "1", "yes")


def img(name):
    if not name:
        return ""
    return name if name.startswith(("http", "/")) else f"/assets/img/{name}"


def icon(name):
    svg = (ROOT / "assets" / "icons" / f"{name}.svg").read_text()
    return svg.replace("<svg ", '<svg aria-hidden="true" ', 1)


def asset_ver(rel):
    """Versão curta do arquivo (muda quando o conteúdo muda), pra o navegador não usar CSS/JS velho."""
    return hashlib.md5((Path(__file__).parent / rel).read_bytes()).hexdigest()[:8]


def lottie(name, cls="", attrs=""):
    return f'<span class="lt {cls}" data-lottie="{name}" {attrs}></span>'


# Traços desenhados à mão (copiados do site no Framer)
LINE_A = '<svg viewBox="-2 -2 87 5" aria-hidden="true"><path d="M0 1C28.3716 0.0219165 55.3311 -0.240563 83 0.220849" stroke="#474747" stroke-linecap="round" stroke-width="3" fill="none"/></svg>'
LINE_B = '<svg viewBox="-2 -2 87 5" aria-hidden="true"><path d="M0 0.900695C27.6667 1.17653 55.3401 0.878178 83 0" stroke="#474747" stroke-linecap="round" stroke-width="3" fill="none"/></svg>'
FRAME_M = ('<span class="frame-m" aria-hidden="true">'
  '<svg class="fa" viewBox="-2 -2 291 344" fill="none"><path d="M285.51 0.680054C285.88 84.1501 285.73 246.05 286.11 329.52C286.11 331.17 285.79 333.28 284.19 333.67C202.9 329.67 98.3798 331.98 17.3498 339.6C11.7498 340.13 6.09977 339.68 0.509766 339.01" stroke="#474747" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
  '<svg class="fb" viewBox="-2 -2 270 352" fill="none"><path d="M3.40982 347.45C-4.10018 258.92 6.05982 90.19 3.47982 0.840024C81.2098 -1.15998 187.89 6.26002 265.64 6.46002" stroke="#474747" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></span>')
FRAME = '<svg viewBox="-2 -2 691 294" preserveAspectRatio="none" aria-hidden="true"><path d="M4.40977 289.45C-3.10023 200.92 12.0598 90.19 9.47976 0.840024C87.2098 -1.15998 588.89 6.26002 666.64 6.46002C672.98 6.48002 679.42 6.43002 685.51 4.68002C685.88 88.15 685.73 192.05 686.11 275.52C686.11 277.17 685.79 279.28 684.19 279.67C602.9 275.67 98.3798 278.98 17.3498 286.6C11.7498 287.13 6.09977 287.68 0.509766 287.01" stroke="#474747" stroke-linecap="round" stroke-linejoin="round" stroke-width="3" fill="none" vector-effect="non-scaling-stroke"/></svg>'
PIN = '<svg class="pin" viewBox="-2 -2 25 38" width="25" height="38" aria-hidden="true"><path d="M11.2499 33.5C11.2499 33.5 -12.0101 0.5 9.89994 0.5C31.8099 0.5 11.2499 33.5 11.2499 33.5Z" stroke="#474747" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="10.3" cy="10.6" r="3.6" stroke="#474747" stroke-width="2.5" fill="none"/></svg>'


def sec_title(text, tag="h2"):
    return f'<div class="sec-title rv">{LINE_A}<{tag}>{esc(text)}</{tag}>{LINE_B}</div>'


def txt_link(text, href, ext=False):
    t = ' target="_blank" rel="noopener"' if ext else ""
    return (f'<a class="txt-link" href="{esc(href)}"{t}><span>{esc(text)}</span>'
            f'{lottie("lines", "fx", "data-play=loop")}{lottie("underline", "ul", "data-play=hover-once data-speed=2")}</a>')


# ------------------------------------------------------------------ conteúdo
def load(folder):
    items = []
    for p in sorted((CONTENT / folder).glob("*.md")):
        meta, body = parse(p)
        meta["body"] = body
        items.append(meta)
    return items


projetos = sorted(load("projetos"), key=lambda m: int(m.get("ordem", 99)))
projetos = [p for p in projetos if not yes(p.get("rascunho", "nao"))]

artigos_todos = load("artigos")
for a in artigos_todos:
    a["_d"] = date_of(a.get("data", ""))
artigos = [a for a in artigos_todos
           if not yes(a.get("rascunho", "nao")) and (a["_d"] is None or a["_d"] <= TODAY)]
artigos.sort(key=lambda a: a["slug"])
artigos.sort(key=lambda a: a["_d"] or dt.date.min, reverse=True)

livros = sorted([b for b in load("livros") if not yes(b.get("rascunho", "nao"))],
                key=lambda b: int(b.get("ordem", 999)))
figma = [f for f in load("figma") if not yes(f.get("rascunho", "nao"))]
for f in figma:
    f["_d"] = date_of(f.get("data", ""))
figma.sort(key=lambda f: f["slug"])
figma.sort(key=lambda f: f["_d"] or dt.date.min, reverse=True)

# ------------------------------------------------------------------ layout
NAV = [("Início", "house", "/"), ("Projetos", "pen-nib", "/projetos"), ("Conteúdos", "article", "/#conteudos"),
       ("Sobre", "user", "/sobre"), ("Contato", "envelope-simple-open", "/#contato")]
LINKEDIN = "https://www.linkedin.com/in/vinicius-souza-girardi"
SOCIAL = [("LinkedIn", "s-linkedin-logo", LINKEDIN),
          ("Figma", "s-figma-logo", "https://www.figma.com/@viniciusgirardi"),
          ("Behance", "s-behance-logo", "https://www.behance.net/vingirardi"),
          ("GitHub", "s-github-logo", "https://github.com/vinisvinig"),
          ("Currículo em PDF", "s-file-pdf", CFG["curriculo"])]


SOC_D = [0.2, 0.4, 0.3, 0.3, 0.1]  # atrasos de entrada iguais aos do Framer
HOME_CHIP_D = [0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.3, 0.3]
SOBRE_CHIP_D = [0.1, 0.15, 0.2, 0.3, 0.35, 0.35, 0.35, 0.1, 0.15, 0.2, 0.3]


def chips(items, delays):
    return "".join(f'<span class="chip rv" data-d="{delays[k % len(delays)]}">{esc(c)}</span>' for k, c in enumerate(items))


def socials(which=None):
    items = SOCIAL if which is None else [s for s in SOCIAL if s[0] in which]
    return '<div class="socials">' + "".join(
        f'<a class="soc rv" data-d="{SOC_D[k % len(SOC_D)]}" href="{esc(u)}" target="_blank" rel="noopener" aria-label="{esc(n)}" title="{esc(n)}"><span class="soc-in"><span class="ic">{icon(i)}</span><span class="arr">{icon("s-arrow-up-right")}</span></span></a>'
        for k, (n, i, u) in enumerate(items)) + "</div>"


def nav(current):
    btns = []
    for label, ic, href in NAV:
        cur = " cur" if href == current or (current == "/conteudos" and href == "/#conteudos") else ""
        btns.append(f'<a class="nb{cur}" href="{href}" aria-label="{label}">{icon(ic)}<span class="lbl">{label}</span><span class="dot"></span></a>')
    btns.append(f'<button class="nb js-search" type="button" aria-label="Busca">{icon("magnifying-glass")}<span class="lbl">Busca</span><span class="dot"></span></button>')
    btns.append(f'<button class="nb js-theme" type="button" aria-label="Trocar modo claro/escuro"><span class="i-moon">{icon("moon")}</span><span class="i-sun">{icon("sun")}</span>'
                '<span class="lbl"><span class="t-dark">Modo escuro</span><span class="t-light">Modo claro</span></span><span class="dot"></span></button>')
    btns.append('<span class="sep"></span>')
    btns.append(f'<a class="nb" href="{LINKEDIN}" target="_blank" rel="noopener" aria-label="LinkedIn">{icon("linkedin-logo")}<span class="lbl">LinkedIn</span><span class="dot"></span></a>')
    mob = "".join(f'<a href="{h}">{l}<span class="nb">{icon(i)}</span></a>' for l, i, h in NAV)
    mob += f'<a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn<span class="nb">{icon("linkedin-logo")}</span></a>'
    mob += f'<a href="#" class="js-theme" role="button" aria-label="Trocar modo claro/escuro"><span class="t-dark">Modo escuro</span><span class="t-light">Modo claro</span><span class="nb"><span class="i-moon">{icon("moon")}</span><span class="i-sun">{icon("sun")}</span></span></a>'
    return (f'<nav class="dock" aria-label="Navegação">{"".join(btns)}</nav>'
            f'<div class="mnav"><button class="mnav-btn" type="button" aria-label="Abrir menu" aria-expanded="false">'
            f'<span class="i-open">{icon("list")}</span><span class="i-close" hidden>{icon("x")}</span></button>'
            f'<div class="mnav-menu">{mob}</div></div>')


SEARCH = ('<div class="srch" role="dialog" aria-modal="true" aria-label="Busca"><div class="srch-box">'
          '<label class="srch-in">' + "{ICON}" + '<input type="search" placeholder="Buscar no site..." autocomplete="off">'
          '<button class="srch-clear" type="button" aria-label="Limpar" hidden>×</button></label>'
          '<div class="srch-res"></div></div></div>')


def resumo_txt(s, n=155):
    """Texto puro e curto para meta description (corta na palavra)."""
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)|<[^>]+>", " ", s or "")
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"[#*_>`]", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0].rstrip(",.;:") + "…"


def abs_url(u):
    return u if u.startswith("http") else SITE_URL + u


PESSOA = {"@type": "Person", "@id": SITE_URL + "/#pessoa", "name": "Vinícius Souza Girardi",
          "jobTitle": "Product Designer", "url": SITE_URL + "/",
          "sameAs": [u for n, _, u in SOCIAL if n != "Currículo em PDF"]}


def bc_ld(*parts):
    """BreadcrumbList a partir dos mesmos itens do caminho de pão."""
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, **({"item": abs_url(h if h.endswith("/") or "#" in h else h + "/")} if h else {})}
        for i, (n, h) in enumerate(parts)]}


def page(path, title, body, desc=None, current=None, image=None, og_type="website", ld=None, noindex=False,
         publicado=None, atualizado=None, img_alt=None):
    desc = resumo_txt(desc or CFG["descricao"])
    if "Vinícius" not in title and path != "/404" and len(title) <= 45:
        title = f"{title} | Vinícius Girardi"
    url = SITE_URL + (path if path.endswith("/") else path + "/")
    image = SITE_URL + (image or "/assets/img/og-home.jpg")
    site_name = "Vinícius Souza Girardi"
    meta_extra = ""
    if publicado:
        meta_extra += f'<meta property="article:published_time" content="{publicado}">'
    if atualizado or publicado:
        meta_extra += f'<meta property="article:modified_time" content="{atualizado or publicado}">'
    if noindex:
        meta_extra += '<meta name="robots" content="noindex,follow">'
    ld_html = ""
    if ld:
        graph = {"@context": "https://schema.org", "@graph": ld if isinstance(ld, list) else [ld]}
        ld_html = '<script type="application/ld+json">' + json.dumps(graph, ensure_ascii=False).replace("</", "<\\/") + "</script>"
    ga = CFG.get("google_analytics", "")
    ga_tag = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={ga}"></script>'
              f'<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{ga}");</script>') if ga else ""
    doc = f"""<!DOCTYPE html>
<html lang="pt-BR" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{esc(url)}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{esc(url)}">
<meta name="author" content="Vinícius Souza Girardi">
<meta property="og:site_name" content="{site_name}">
<meta property="og:locale" content="pt_BR">
<meta property="og:image" content="{esc(image)}">
<meta property="og:image:alt" content="{esc(img_alt or title)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{esc(image)}">
<meta name="theme-color" content="#ffffff">
<link rel="alternate" type="text/plain" title="llms.txt" href="/llms.txt">
<link rel="sitemap" type="application/xml" href="/sitemap.xml">{meta_extra}
{ld_html}
<link rel="icon" href="/assets/img/m5OH4SGAeWz7lH0QeiYY1nLUFvI.png" media="(prefers-color-scheme: light)">
<link rel="icon" href="/assets/img/b52LKfNRv7TsCEMdbVGzmG5mMb8.png" media="(prefers-color-scheme: dark)">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/gaegu-regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/gaegu-bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/solway-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/style.css?v={asset_ver('assets/css/style.css')}">
<meta name="color-scheme" content="light dark">
<script>document.documentElement.classList.remove("no-js");window.SITE_BASE="";(function(){{var t;try{{localStorage.removeItem("tema");t=sessionStorage.getItem("tema")}}catch(e){{}}if(t?t==="escuro":matchMedia("(prefers-color-scheme: dark)").matches)document.documentElement.classList.add("dark")}})();</script>
{ga_tag}
</head>
<body>
<main>
{body}
</main>
{nav(current)}
{SEARCH.replace("{ICON}", icon("magnifying-glass"))}
<script src="/assets/js/lottie.min.js" defer></script>
<script src="/assets/js/main.js?v={asset_ver('assets/js/main.js')}" defer></script>
</body>
</html>
"""
    write(path, doc)


def fix_paths(doc):
    """Coloca o caminho base em todos os links internos (href="/..." e src="/...")."""
    if BASE:
        doc = re.sub(r'(href|src|content|action)="/(?!/)', lambda m: f'{m.group(1)}="{BASE}/', doc)
        doc = re.sub(r'srcset="([^"]+)"', lambda m: 'srcset="' + re.sub(r'(^|, )/(?!/)', lambda n: f"{n.group(1)}{BASE}/", m.group(1)) + '"', doc)
        doc = doc.replace('window.SITE_BASE=""', f'window.SITE_BASE="{BASE}"')
        doc = doc.replace(f'content="{BASE}{SITE_URL}', f'content="{SITE_URL}')
    return doc


RESP_W = (1000, 1500, 2000)  # celular, celular de tela densa, computador
RESP_DIR = ROOT / "assets" / "img" / "r"


def resp_variants(name):
    """Versões WebP (q90) de 1000px e 2000px de uma imagem de assets/img. Geradas uma vez e guardadas em assets/img/r."""
    src = ROOT / "assets" / "img" / name
    stem = name.rsplit(".", 1)[0]
    out = []
    try:
        from PIL import Image
    except ImportError:
        Image = None
    for w in RESP_W:
        f = RESP_DIR / f"{stem}-{w}.webp"
        if not f.exists():
            if Image is None or not src.exists():
                continue
            im = Image.open(src)
            if w > im.width and w != RESP_W[0]:
                continue  # não amplia: só gera o tamanho que a imagem tem
            tw = min(w, im.width)
            if tw < im.width:
                im = im.resize((tw, round(im.height * tw / im.width)), Image.LANCZOS)
            im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB")
            RESP_DIR.mkdir(parents=True, exist_ok=True)
            im.save(f, "WEBP", quality=90, method=6)
        real = Image.open(f).width if Image else w
        out.append((f"/assets/img/r/{stem}-{w}.webp", real))
    return out


def responsive(doc):
    def rep(m):
        tag, name = m.group(0), m.group(1)
        if "srcset=" in tag or name.startswith(("og-", "icon-", "apple-")) or name.endswith(".svg"):
            return tag
        v = resp_variants(name)
        if not v:
            return tag
        srcset = ", ".join(f"{u} {w}w" for u, w in v)
        tag = tag.replace(f'src="/assets/img/{name}"', f'src="{v[-1][0]}" srcset="{srcset}" sizes="(max-width:809px) 100vw, 1200px"', 1)
        return tag
    return re.sub(r'<img\b[^>]*?src="/assets/img/([^"/]+\.(?:png|jpe?g|webp))"[^>]*>', rep, doc)


def write(path, doc):
    target = OUT / path.strip("/") / "index.html" if path not in ("/404",) else OUT / "404.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    doc = fix_paths(responsive(doc))
    # canonical/og com URL completa não recebem BASE duas vezes
    if BASE:
        doc = doc.replace(f'"{BASE}{SITE_URL}', f'"{SITE_URL}')
    target.write_text(doc, encoding="utf-8")
    GERADOS.add(str(target.relative_to(OUT)))


def crumbs(*parts):
    out = []
    for i, (label, href) in enumerate(parts):
        if i:
            out.append("<span>/</span>")
        out.append(f'<a href="{href}">{esc(label)}</a>' if href else f'<span class="now">{esc(label)}</span>')
    return f'<nav class="crumbs rv" aria-label="Você está em">{"".join(out)}</nav>'


# ------------------------------------------------------------------ componentes
def project_card(p):
    return f"""<a class="pcard rv" href="/{p['slug']}">
<span class="frame static">{FRAME}</span>{FRAME_M}
{lottie("card", "frame-l", "data-play=hover-loop")}

<span class="pimg"><img src="{img(p.get('imagem1'))}" alt="{esc(p.get('imagem1_alt',''))}" loading="lazy"><span class="label">{esc(p.get('rotulo',''))}</span></span>
<span class="pinfo"><h3>{esc(p['titulo'])}</h3><p>{esc(p.get('descricao',''))}</p></span>
</a>"""


def article_card(a, hidden=False):
    c = cats(a.get("categorias"))
    return f"""<a class="post rv" href="/conteudos/{a['slug']}" data-cats="{esc('|'.join(c))}"{' hidden' if hidden else ''}>
<span class="frame">{FRAME}</span>
<img class="cover" src="{img(a.get('capa'))}" alt="{esc(a.get('capa_alt',''))}" loading="lazy">
<span class="meta"><span class="tag">{esc(a.get('tag') or (c[0] if c else ''))}</span><span class="read">{icon("clock")}{esc(a.get('leitura',''))}<span class="dot">•</span></span><time datetime="{a.get('data','')}">{data_curta(a['_d'])}</time></span>
<h3>{esc(a['titulo'])}</h3>
<p class="sum">{esc(a.get('resumo',''))}</p>
<span class="go">Ler post →</span>
</a>"""


def book_card(b):
    c = cats(b.get("categorias"))
    return f"""<a class="post book rv" href="/conteudos/{b['slug']}" data-cats="{esc('|'.join(c))}">
<span class="frame">{FRAME}</span>
<img class="bcover" src="{img(b.get('capa'))}" alt="Capa do livro {esc(b['titulo'])}" loading="lazy">
<span class="binfo"><span class="cats">{esc(', '.join(c))}</span>
<h3>{esc(b['titulo'])}</h3>
<p class="author">{esc(b.get('autor',''))}</p>
<p class="sum">{esc(b['body'])}</p>
<span class="go">Ver livro →</span></span>
</a>"""


def figma_card(f):
    c = cats(f.get("categorias"))
    return f"""<a class="post fig rv" href="{esc(f.get('link_figma') or '/conteudos/' + f['slug'])}" target="_blank" rel="noopener" data-cats="{esc('|'.join(c))}">
<span class="frame">{FRAME}</span>
<img class="cover" src="{img(f.get('capa'))}" alt="{esc(f['titulo'])}" loading="lazy">
<h3>{esc(f['titulo'])}</h3>
<p class="sum">{esc(f['body'])}</p>
<span class="go">Abrir no Figma →</span>
</a>"""


def contact_form():
    return f"""<form class="form rv" action="https://formsubmit.co/{CFG['email']}" method="POST" novalidate>
<input type="hidden" name="_subject" value="Nova mensagem pelo portfólio">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_captcha" value="false">
<input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
<input type="text" name="nome" placeholder="Seu Nome" required aria-label="Seu nome">
<input type="email" name="email" placeholder="Endereço de E-mail" required aria-label="Seu e-mail">
<textarea name="mensagem" placeholder="Mensagem" required aria-label="Mensagem"></textarea>
<button type="submit">Enviar</button>
<p class="form-msg" role="status"></p>
</form>"""


# ------------------------------------------------------------------ páginas
def build_home():
    feat = [p for p in projetos if yes(p.get("destaque"))][:4]
    st = [("Mais de 1,5 mi de visitantes por mês", "green", 45, 286, 4, 298), ("500+ downloads no lançamento", "pink", 182, 323, 152, 315),
          ("R$ 1M em edital", "orange", 24, 446, -7, 468), (PIN + "Brasil, RS Remoto", "blue", 138, 504, 115, 528),
          ("+5 anos", "purple", 89, 651, 61, 682), ("300+ pessoas em pesquisa de campo", "lemon", 177, 750, 155, 778),
          ("2,5 mi de trabalha&shy;dores no SESI Viva+", "yellow", 30, 820, 10, 840)]
    stickies = "".join(f'<div class="sticky rv" data-enter="-70,70,34,1" style="--x:{x}px;--y:{y}px;--mx:{mx}px;--my:{my}px;background:var(--{c})">{t}</div>' for t, c, x, y, mx, my in st)
    body = f"""
<section class="hero">
  <div class="hero-in">
    {lottie("hero", "doodle", "data-play=load")}
    <h1>Olá, sou o Vinícius</h1>
    <p class="role">Product Designer (UX/UI)<span class="role-sub">Redesign da Uhuu: mais de 1,5 mi de visitantes por mês</span></p>
    <div class="sts">
      <div class="sticky st2 rv" data-now data-r="-6" data-enter="70,70,-34,0" data-d="1.4">👋</div>
      <div class="sticky st1 rv" data-now data-r="16" data-enter="-70,70,50,0" data-d="1.4">Disponível para contratação</div>
    </div>
  </div>
</section>

<section class="home-sec" id="sobre">
  {sec_title("Sobre")}
  <div class="about-grid">
    <div class="me">
      {lottie("lines", "rays", "data-play=loop")}
      <img class="photo rv" src="/assets/img/bxTwnywPCCUH3K2gcZp6jXOJM4.jpg" alt="Foto do Vinícius">
      {lottie("arrow", "arrow", "data-play=view")}
      <p class="me-lbl rv">Esse sou eu</p>
      {stickies}
    </div>
    <div class="about-col">
      <div class="blk"><h3 class="rv">Links</h3>{socials(["LinkedIn", "Figma", "Currículo em PDF"])}</div>
      <div class="blk"><h3 class="rv">Habilidades</h3><div class="chips">{chips(["Discovery","UX Research","Product Strategy","Usabilidade","Design Systems","Acessibilidade","Métricas de produto"], HOME_CHIP_D)}</div></div>
      <div class="blk"><h3 class="rv">Experiência</h3>
        <div class="job rv"><h4>Uhuu</h4><p class="meta"><b>Product Designer</b><span>2026 - Atualmente</span></p><p>Único Product Designer do e-commerce de ingressos: Nova Experiência, autenticação e Design System criado do zero.</p></div>
        <div class="job rv"><h4>SESI-RS</h4><p class="meta"><b>Product Designer (UX/UI)</b><span>2023 - 2026</span></p><p>Liderei o UX do Mentis360 (edital de R$ 1 mi, entregue ao SESI Nacional), app Meu SESI RS e 4 design systems, com pesquisa em campo.</p></div>
        <div class="cv rv">{txt_link("Baixar Currículo", CFG["curriculo"], True)}</div>
      </div>
    </div>
  </div>
</section>

<section class="home-sec" id="projetos">
  {sec_title("Projetos")}
  <div class="pcards">{''.join(project_card(p) for p in feat)}</div>
  <div class="center-cta rv">{txt_link("Ver todos os projetos", "/projetos")}</div>
</section>

<section class="home-sec" id="contato">
  {sec_title("Contato")}
  <div class="contact wrap">
    <a class="mail rv" href="mailto:{CFG['email']}">{CFG['email']}</a>
    <div>{socials()}</div>
    {contact_form()}
  </div>
</section>

<section class="home-sec" id="conteudos">
  {sec_title("Conteúdos")}
  <p class="wrap rv" style="text-align:center;font-size:24px;line-height:1.2;color:var(--muted);margin-top:40px">Escolha o tipo de conteúdo que você quer ver.</p>
  <div class="posts opts">{opcoes_conteudo()}</div>
</section>
"""
    page("/", CFG["titulo"], body, current="/", ld=[
        {"@type": "WebSite", "@id": SITE_URL + "/#site", "name": "Vinícius Souza Girardi", "url": SITE_URL + "/",
         "inLanguage": "pt-BR", "publisher": {"@id": SITE_URL + "/#pessoa"}},
        {**PESSOA, "description": CFG["descricao"]}])


def slug_id(t):
    t = unicodedata.normalize("NFKD", re.sub(r"<[^>]+>", "", t)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-") or "secao"


def proj_html(html, toc):
    """Tabelas com rolagem lateral e ids nos h2 (para o índice)."""
    html = html.replace("<table", '<div class="tbl" tabindex="0" role="region" aria-label="Tabela (role para o lado)"><table').replace("</table>", "</table></div>")
    def h2(m):
        base = slug_id(m.group(1)); hid = base; n = 2
        while hid in [x[0] for x in toc]:
            hid = f"{base}-{n}"; n += 1
        toc.append((hid, re.sub(r"<[^>]+>", "", m.group(1))))
        return f'<h2 id="{hid}">{m.group(1)}</h2>'
    return re.sub(r"<h2>(.*?)</h2>", h2, html)


def build_projetos():
    body = f"""<div class="wrap page-head proj-head">{crumbs(("Início", "/"), ("Projetos", None))}
<h1 class="rv">Projetos</h1><p class="sub rv">Os melhores projetos selecionados</p></div>
<div class="pcards pcards-all">{''.join(project_card(p) for p in projetos)}</div>"""
    page("/projetos", "Projetos", body, current="/projetos",
         desc="Estudos de caso de Product Design e UX/UI: pesquisa, fluxos, design system e resultados de cada projeto.",
         ld=[{"@type": "CollectionPage", "name": "Projetos", "url": SITE_URL + "/projetos/",
              "mainEntity": {"@type": "ItemList", "itemListElement": [
                  {"@type": "ListItem", "position": i + 1, "url": f"{SITE_URL}/{p['slug']}/", "name": p["titulo"]}
                  for i, p in enumerate(projetos)]}},
             bc_ld(("Início", "/"), ("Projetos", None))])

    for p in projetos:
        secs = (p["body"].split("<!-- secao -->") + ["", "", ""])[:3]
        pos = lambda k: f' style="object-position:{esc(p[f"imagem{k}_pos"])}"' if p.get(f"imagem{k}_pos") else ""
        i = lambda k: (f'<img class="proj-img rv" src="{img(p.get(f"imagem{k}"))}" alt="{esc(p.get(f"imagem{k}_alt",""))}"{pos(k)} loading="lazy">' if p.get(f"imagem{k}") else "")
        pair = ""
        if p.get("imagem3") or p.get("imagem4"):
            pair = '<div class="proj-pair">' + "".join(
                f'<img class="rv" src="{img(p.get(f"imagem{k}"))}" alt="{esc(p.get(f"imagem{k}_alt",""))}"{pos(k)} loading="lazy">'
                for k in (3, 4) if p.get(f"imagem{k}")) + "</div>"
        hero = f'<img class="proj-hero rv" src="{img(p.get("imagem1"))}" alt="{esc(p.get("imagem1_alt",""))}">' if p.get("imagem1") else ""
        toc = []
        r0, r1, r2 = (proj_html(md(x), toc) for x in secs)
        indice = ""
        if len(toc) >= 3:
            indice = ('<details class="toc rv"><summary><span>Índice</span><span class="toc-n">' + str(len(toc)) + ' seções</span>' + icon("caret-down") + '</summary><ol>'
                      + "".join(f'<li><a href="#{h}">{esc(t)}</a></li>' for h, t in toc) + "</ol></details>")
        nxt = projetos[(projetos.index(p) + 1) % len(projetos)]
        body = f"""<article class="wrap detail proj">{crumbs(("Projetos", "/projetos"), (p['titulo'], None))}
<h1 class="rv">{esc(p['titulo'])}</h1><p class="lead rv">{esc(p.get('descricao',''))}</p>
{hero}
{indice}
<div class="rich rv">{r0}</div>
{i(2)}{pair}
<div class="rich rv">{r1}</div>
{i(5)}
<div class="rich rv">{r2}</div>
</article>
<section class="next-proj"><h2 class="rv">Próximo projeto</h2><div class="pcards">{project_card(nxt)}</div></section>"""
        pimg = img(p.get("imagem1")) if p.get("imagem1", "").endswith((".jpg", ".png", ".webp")) else None
        page(f"/{p['slug']}", f"{p['titulo']} - Projeto", body, desc=p.get("descricao"), current="/projetos",
             image=pimg, img_alt=p.get("imagem1_alt"),
             ld=[{"@type": "CreativeWork", "name": p["titulo"], "description": p.get("descricao", ""),
                  "url": f"{SITE_URL}/{p['slug']}/", "inLanguage": "pt-BR", "creator": {"@id": SITE_URL + "/#pessoa"},
                  **({"image": SITE_URL + pimg} if pimg else {}), "genre": p.get("rotulo", "")},
                 PESSOA, bc_ld(("Início", "/"), ("Projetos", "/projetos"), (p["titulo"], None))])


PILLS_FIXAS = {
    "artigos": ["Pesquisa", "Usabilidade", "Processo", "Produto", "Dados", "Design System", "IA"],
    "livros": ["UX e UI", "Negócios e estratégia", "Comportamento e comunicação", "Criatividade e carreira",
               "Dinheiro e finanças", "Reflexão e vida", "Ficção"],
    "arquivos-figma": ["Fontes", "Apps", "Sites", "Motion"],
}


def pills(items, fixed):
    counts = {}
    for it in items:
        for c in cats(it.get("categorias")):
            counts[c] = counts.get(c, 0) + 1
    order = fixed + sorted(c for c in counts if c not in fixed)
    out = [f'<button class="pill on" type="button" data-cat="">Todos <span class="n">{len(items)}</span></button>']
    out += [f'<button class="pill" type="button" data-cat="{esc(c)}">{esc(c)} <span class="n">{counts.get(c,0)}</span></button>' for c in order if counts.get(c)]
    return f'<div class="pills" role="group" aria-label="Filtrar por categoria">{"".join(out)}</div>'


OPCAO_TXT = {
    "artigos": "O que eu aprendi na prática sobre UX, com exemplos dos projetos em que trabalhei.",
    "arquivos-figma": "Arquivos que eu fiz no Figma e deixo de graça na Figma Community.",
    "livros": "Livros que me ajudaram a pensar melhor como designer, e por que eu recomendo cada um.",
}

SECOES = [  # as 3 páginas de Conteúdos, cada uma com só o seu tipo
    ("artigos", "Artigos", None),
    ("livros", "Livros que recomendo", "Livros que me ajudaram a pensar melhor como designer, e por que eu recomendo cada um."),
    ("arquivos-figma", "Arquivos Figma", "Arquivos que eu fiz no Figma e deixo de graça na Figma Community. É só abrir e duplicar."),
]


def opcoes_conteudo():
    """Os 3 cards de tipo de conteúdo (página /conteudos e seção da home)."""
    qtd = {"artigos": (len(artigos), "artigo", "artigos"), "arquivos-figma": (len(figma), "arquivo", "arquivos"),
           "livros": (len(livros), "livro", "livros")}
    ico = {"artigos": "article", "arquivos-figma": "figma-logo", "livros": "book-open"}
    ver = {"artigos": "Ver artigos", "arquivos-figma": "Ver arquivos", "livros": "Ver livros"}
    return "".join(f"""<a class="post opt rv" data-d="{0.1 * i:.1f}" href="/conteudos/{slug}">
<span class="frame">{FRAME}</span>
<span class="opt-ic">{icon(ico[slug])}</span>
<span class="opt-tx"><h2>{esc(nome)}</h2>
<p class="sum">{esc(OPCAO_TXT[slug])}</p>
<span class="opt-ft"><span class="n">{qtd[slug][0]} {qtd[slug][1] if qtd[slug][0] == 1 else qtd[slug][2]}</span><span class="go">{ver[slug]} →</span></span></span>
</a>""" for i, (slug, nome, _) in enumerate(SECOES))


def build_conteudos():
    cards = {"artigos": "".join(article_card(a) for a in artigos),
             "arquivos-figma": "".join(figma_card(f) for f in figma),
             "livros": "".join(book_card(b) for b in livros)}
    for slug, nome, sub in SECOES:
        itens = {"artigos": artigos, "arquivos-figma": figma, "livros": livros}[slug]
        body = f"""<div class="wrap page-head cont-head">{crumbs(("Início", "/"), ("Conteúdos", "/#conteudos"), (nome, None))}
<h1 class="rv">{esc(nome)}</h1><p class="sub rv">{esc(sub or CFG['sub_conteudos'])}</p></div>
<div class="panel"><div class="panel-pills rv">{pills(itens, PILLS_FIXAS[slug])}</div><div class="posts">{cards[slug]}</div></div>"""
        page(f"/conteudos/{slug}", f"{nome} | Conteúdos", body, desc=sub or CFG["sub_conteudos"], current="/conteudos",
             ld=[{"@type": "CollectionPage", "name": nome, "url": f"{SITE_URL}/conteudos/{slug}/", "inLanguage": "pt-BR",
                  "mainEntity": {"@type": "ItemList", "itemListElement": [
                      {"@type": "ListItem", "position": i + 1, "name": it["titulo"],
                       "url": (it.get("link_figma") if slug == "arquivos-figma" and it.get("link_figma") else f"{SITE_URL}/conteudos/{it['slug']}/")}
                      for i, it in enumerate(itens)]}},
                 bc_ld(("Início", "/"), ("Conteúdos", "/#conteudos"), (nome, None))])

    destino = {"livros": "livros", "figma": "arquivos-figma", "artigos": "artigos"}
    # /conteudos não existe mais como página: leva para a seção Conteúdos da home
    # (links antigos ?aba=livros/figma vão direto para a página do tipo)
    body = f"""<div class="wrap page-head"><h1>Conteúdos</h1><p class="sub"><a href="/#conteudos">Ver os tipos de conteúdo</a></p></div>
<script>(function(){{var q=new URLSearchParams(location.search),m={json.dumps(destino)},d=m[q.get("aba")],B=window.SITE_BASE||"";
location.replace(B+(d?"/conteudos/"+d+"/":"/#conteudos"));}})();</script>"""
    page("/conteudos", "Conteúdos", body, desc=CFG["sub_conteudos"], current="/conteudos", noindex=True)

    for a in artigos:
        body = f"""<article class="wrap detail">{crumbs(("Início", "/"), ("Conteúdos", "/#conteudos"), ("Artigos", "/conteudos/artigos"))}
<h1 class="rv">{esc(a['titulo'])}</h1>
<img class="art-cover rv" src="{img(a.get('capa'))}" alt="{esc(a.get('capa_alt',''))}">
<div class="art-info rv"><p class="cats-line">{esc(a.get('categorias',''))}</p>
<p class="dl"><span class="rd">{icon("clock")}{esc(a.get('leitura',''))}</span><span>•</span><time datetime="{a.get('data','')}">{data_longa(a['_d'])}</time></p>
<p class="lead" style="margin-top:8px">{esc(a.get('resumo',''))}</p></div>
<div class="rich">{md(a['body'])}</div>
</article>"""
        cap = img(a.get("capa")) if a.get("capa") else None
        page(f"/conteudos/{a['slug']}", a["titulo"], body, desc=a.get("resumo"),
             current="/conteudos", image=cap, og_type="article", img_alt=a.get("capa_alt"),
             publicado=a.get("data") or None, atualizado=a.get("atualizado") or None,
             ld=[{"@type": "BlogPosting", "headline": a["titulo"], "description": a.get("resumo", ""),
                  "url": f"{SITE_URL}/conteudos/{a['slug']}/", "mainEntityOfPage": f"{SITE_URL}/conteudos/{a['slug']}/",
                  "inLanguage": "pt-BR", "author": {"@id": SITE_URL + "/#pessoa"}, "publisher": {"@id": SITE_URL + "/#pessoa"},
                  **({"datePublished": a["data"], "dateModified": a.get("atualizado") or a["data"]} if a.get("data") else {}),
                  **({"image": SITE_URL + cap} if cap else {}),
                  "keywords": ", ".join(cats(a.get("categorias"))), "timeRequired": a.get("leitura", "")},
                 PESSOA, bc_ld(("Início", "/"), ("Conteúdos", "/#conteudos"), ("Artigos", "/conteudos/artigos"), (a["titulo"], None))])

    for b in livros:
        amz = b.get("link_amazon", "")
        btn = f'<a class="btn-amz" href="{esc(amz)}" target="_blank" rel="noopener sponsored">Comprar na Amazon →</a>' if amz else ""
        video = ""
        if b.get("video_embed"):
            video = f"""<section class="bsec rv"><h2>Meu vídeo sobre o livro</h2>
<div class="video"><iframe src="{esc(b['video_embed'])}" title="Vídeo do Vinícius sobre {esc(b['titulo'])} no LinkedIn" loading="lazy" allowfullscreen></iframe></div>
{f'<a class="acc-link" href="{esc(b["video_linkedin"])}" target="_blank" rel="noopener">Abrir no LinkedIn →</a>' if b.get('video_linkedin') else ''}</section>"""
        about = f"""<section class="bsec rv"><h2>Quem escreveu</h2><p class="who">{esc(b.get('autor',''))}</p><p>{esc(b.get('sobre_o_autor',''))}</p></section>""" if b.get("sobre_o_autor") else ""
        cta = f'<section class="cta-box rv"><h2>Ficou com vontade de ler?</h2>{btn}</section>' if amz else ""
        body = f"""<article class="wrap detail">{crumbs(("Início", "/"), ("Conteúdos", "/#conteudos"), ("Livros", "/conteudos/livros"))}
<h1 class="rv">{esc(b['titulo'])}</h1><p class="lead rv">{esc(b.get('autor',''))}</p>
<div class="book-top rv"><img class="bcover" src="{img(b.get('capa'))}" alt="Capa do livro {esc(b['titulo'])}">
<div><p class="cats-line">{esc(b.get('categorias',''))}</p><h2>Por que eu recomendo</h2><div class="rich" style="margin-top:0">{md(b['body'])}</div>{btn}</div></div>
{about}{video}{cta}
</article>"""
        bcap = img(b.get("capa")) if b.get("capa") else None
        page(f"/conteudos/{b['slug']}", f"{b['titulo']} | Livro recomendado", body,
             desc=f"Por que eu recomendo {b['titulo']}" + (f", de {b['autor']}" if b.get("autor") else "") + ": " + resumo_txt(b["body"], 400),
             current="/conteudos", image=bcap, img_alt=f"Capa do livro {b['titulo']}",
             ld=[{"@type": "WebPage", "name": f"{b['titulo']} | Livros que recomendo", "url": f"{SITE_URL}/conteudos/{b['slug']}/",
                  "inLanguage": "pt-BR", "author": {"@id": SITE_URL + "/#pessoa"},
                  "about": {"@type": "Book", "name": b["titulo"], **({"author": {"@type": "Person", "name": b["autor"]}} if b.get("autor") else {}),
                            **({"image": SITE_URL + bcap} if bcap else {})}},
                 PESSOA, bc_ld(("Início", "/"), ("Conteúdos", "/#conteudos"), ("Livros", "/conteudos/livros"), (b["titulo"], None))])

    for f in figma:
        link = f.get("link_figma", "")
        body = f"""<article class="wrap detail">{crumbs(("Início", "/"), ("Conteúdos", "/#conteudos"), ("Arquivos Figma", "/conteudos/arquivos-figma"))}
<h1 class="rv">{esc(f['titulo'])}</h1>
{f'<img class="fig-cover rv" src="{img(f.get("capa"))}" alt="{esc(f["titulo"])}">' if f.get('capa') else ''}
<div class="rich rv">{md(f['body'])}</div>
{f'<a class="btn-amz rv" href="{esc(link)}" target="_blank" rel="noopener">Abrir no Figma →</a>' if link else ''}
</article>"""
        fcap = img(f.get("capa")) if f.get("capa") else None
        page(f"/conteudos/{f['slug']}", f"{f['titulo']} | Arquivo Figma", body, desc=f["body"],
             current="/conteudos", image=fcap, img_alt=f["titulo"],
             ld=[{"@type": "CreativeWork", "name": f["titulo"], "description": resumo_txt(f["body"]),
                  "url": f"{SITE_URL}/conteudos/{f['slug']}/", "inLanguage": "pt-BR", "creator": {"@id": SITE_URL + "/#pessoa"},
                  **({"sameAs": link} if link else {}), **({"image": SITE_URL + fcap} if fcap else {})},
                 PESSOA, bc_ld(("Início", "/"), ("Conteúdos", "/#conteudos"), ("Arquivos Figma", "/conteudos/arquivos-figma"), (f["titulo"], None))])


def build_sobre():
    S = json.loads((CONTENT / "sobre.json").read_text(encoding="utf-8"))
    st = "".join(f'<div class="sticky" data-r="{s.get("r",0)}" style="--x:{s["x"]}px;--y:{s["y"]}px;--mx:{s["mx"]}px;--my:{s["my"]}px;--r:{s.get("r",0)}deg;background:var(--{s["cor"]})">{s["texto"]}</div>'
                 for s in S["stickies"])
    xp = "".join(f"""<div class="xp rv"><img src="{img(j['logo'])}" alt="{esc(j['empresa'])}" loading="lazy"><div class="job"><h4>{esc(j['empresa'])}</h4>
<p class="meta"><b>{esc(j['cargo'])}</b><span>{esc(j['periodo'])}</span></p>{j['html']}</div></div>""" for j in S["experiencia"])
    comp = "".join(f'<div class="comp rv"><h3>{esc(c[0])}</h3><p>{esc(c[1])}</p></div>' for c in S["competencias"])
    edu = "".join(f"""<div class="edu rv"><img src="{img(e['logo'])}" alt="" loading="lazy"><div><h3>{esc(e['escola'])}</h3>
<p class="meta"><b>{esc(e['curso'])}</b><span>{esc(e['periodo'])}</span></p></div></div>""" for e in S["formacao"])
    cv = txt_link("Baixar Currículo", CFG["curriculo"], True)
    hab = S["habilidades"]  # mesmas 3 linhas do Framer (4, 3 e o resto)
    grupos = [hab[:4], hab[4:7], hab[7:]]
    chip_rows = "".join(f'<div class="chips">{chips(g, SOBRE_CHIP_D[i * 4:] or SOBRE_CHIP_D)}</div>' for i, g in enumerate(grupos) if g)
    fim = f'<div class="cv-end">{cv}</div>'
    body = f"""<div class="wrap sobre-wrap">{crumbs(("Início", "/"), ("Sobre", None))}
<h1 class="rv sobre-h1">{esc(S['nome'])}</h1>
<div class="sobre-img rv"><img src="{img(S['foto'])}" alt="{esc(S.get('foto_alt',''))}">{lottie("lines", "fx", "data-play=loop")}</div>
<div class="sobre-st">{st}</div>
<section class="sobre-sec"><h2 class="rv">Sobre mim</h2><div class="rich rv">{S['sobre_html']}</div>
<div class="chip-rows">{chip_rows}</div></section>
<section class="sobre-sec" style="margin-top:200px"><div class="head rv"><h2>Experiência</h2>{cv}</div>{xp}{fim}</section>
<section class="sobre-sec after-cv" style="margin-top:140px"><div class="head rv"><h2>Competências</h2>{cv}</div>{comp}{fim}</section>
<section class="sobre-sec after-cv" style="margin-top:140px"><div class="head rv"><h2>Formação selecionada</h2>{cv}</div>{edu}{fim}</section>
<section class="sobre-sec" style="margin-top:140px" id="contato"><h2 class="rv">Faça Contato</h2>
<div class="contact" style="text-align:left;margin-top:48px"><a class="mail rv" href="mailto:{CFG['email']}">{CFG['email']}</a>
<div style="margin-top:24px">{socials()}</div>{contact_form()}</div></section>
</div>"""
    page("/sobre", "Sobre", body, desc=S["descricao"], current="/sobre",
         image=img(S["foto"]), img_alt=S.get("foto_alt"),
         ld=[{"@type": "ProfilePage", "url": SITE_URL + "/sobre/", "inLanguage": "pt-BR", "mainEntity": {"@id": SITE_URL + "/#pessoa"}},
             {**PESSOA, "description": S["descricao"], "address": {"@type": "PostalAddress", "addressRegion": "RS", "addressCountry": "BR"},
              "knowsAbout": S.get("habilidades", [])},
             bc_ld(("Início", "/"), ("Sobre", None))])


def build_404():
    body = f"""<div class="nf"><h1>404</h1><p>Essa página não existe.</p>{txt_link("Voltar para o início", "/")}</div>"""
    page("/404", "404", body, desc="Página não encontrada.", noindex=True)


def build_search_and_sitemap():
    def plain(s):
        s = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", s)
        s = re.sub(r"<[^>]+>|[#*_>|`\[\]()-]", " ", s)
        return re.sub(r"\s+", " ", s).strip()[:1500]
    idx = [{"t": "Início", "u": "/", "x": "Product Designer UX UI Vinícius"},
           {"t": "Projetos", "u": "/projetos", "x": ""},
           {"t": "Conteúdos", "u": "/#conteudos", "x": "artigos arquivos figma livros"},
           {"t": "Artigos", "u": "/conteudos/artigos", "x": "conteúdos artigos posts blog"},
           {"t": "Livros que recomendo", "u": "/conteudos/livros", "x": "conteúdos livros leitura"},
           {"t": "Arquivos Figma", "u": "/conteudos/arquivos-figma", "x": "conteúdos figma community"},
           {"t": "Sobre", "u": "/sobre", "x": "experiência formação currículo"}]
    idx += [{"t": p["titulo"], "u": f"/{p['slug']}", "x": plain(p.get("descricao", "") + " " + p["body"])} for p in projetos]
    idx += [{"t": a["titulo"], "u": f"/conteudos/{a['slug']}", "x": plain(a.get("resumo", "") + " " + a.get("categorias", "") + " " + a["body"])} for a in artigos]
    idx += [{"t": b["titulo"], "u": f"/conteudos/{b['slug']}", "x": plain(b.get("autor", "") + " " + b["body"])} for b in livros]
    idx += [{"t": f["titulo"], "u": f.get("link_figma") or f"/conteudos/{f['slug']}", "x": plain(f["body"])} for f in figma]
    (OUT / "assets").mkdir(parents=True, exist_ok=True)
    (OUT / "assets" / "search.json").write_text(json.dumps(idx, ensure_ascii=False), encoding="utf-8")

    urls = [i["u"] for i in idx if "#" not in i["u"] and not i["u"].startswith("http")]
    datas = {f"/conteudos/{a['slug']}": (a.get("atualizado") or a.get("data")) for a in artigos}
    datas["/conteudos/artigos"] = datas["/"] = max((d for d in datas.values() if d), default=None)
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    xml += [f"<url><loc>{SITE_URL}{u if u.endswith('/') else u + '/'}</loc>"
            + (f"<lastmod>{datas[u]}</lastmod>" if datas.get(u) else "") + "</url>" for u in urls]
    xml.append("</urlset>")
    (OUT / "sitemap.xml").write_text("\n".join(xml), encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")

    # ícone de app (Android / "adicionar à tela inicial")
    (OUT / "site.webmanifest").write_text(json.dumps({
        "name": "Vinícius Souza Girardi | Product Designer", "short_name": "Vinícius",
        "start_url": (BASE or "") + "/", "scope": (BASE or "") + "/", "display": "standalone",
        "background_color": "#ffffff", "theme_color": "#ffffff", "lang": "pt-BR",
        "icons": [{"src": f"{BASE}/assets/img/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": f"{BASE}/assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"}]},
        ensure_ascii=False, indent=1), encoding="utf-8")

    build_llms()


def build_llms():
    """llms.txt (resumo do site para IAs, padrão llmstxt.org) e llms-full.txt (texto completo)."""
    u = lambda path: SITE_URL + (path if path.endswith("/") else path + "/")
    S = json.loads((CONTENT / "sobre.json").read_text(encoding="utf-8"))
    L = [f"# Vinícius Souza Girardi", "",
         f"> {S['descricao']} Portfólio com estudos de caso, artigos sobre UX, arquivos gratuitos no Figma Community e livros que ele recomenda.", "",
         "Site pessoal em português (pt-BR). Brasil, RS, trabalho remoto. Contato pelo formulário em " + u("/sobre") + ".", "",
         "## Páginas", "",
         f"- [Início]({u('/')}): apresentação, projetos em destaque e os 3 tipos de conteúdo",
         f"- [Sobre]({u('/sobre')}): experiência, competências e formação",
         f"- [Projetos]({u('/projetos')}): todos os estudos de caso", "",
         "## Projetos (estudos de caso)", ""]
    L += [f"- [{p['titulo']}]({u('/' + p['slug'])}): {resumo_txt(p.get('descricao', ''), 300)}" for p in projetos]
    L += ["", "## Artigos", ""]
    L += [f"- [{a['titulo']}]({u('/conteudos/' + a['slug'])}): {resumo_txt(a.get('resumo', ''), 300)}" for a in artigos]
    L += ["", "## Livros que recomenda", ""]
    L += [f"- [{b['titulo']}]({u('/conteudos/' + b['slug'])})" + (f", de {b['autor']}" if b.get("autor") else "") + f": {resumo_txt(b['body'], 200)}" for b in livros]
    L += ["", "## Arquivos Figma (gratuitos)", ""]
    L += [f"- [{f['titulo']}]({f.get('link_figma') or u('/conteudos/' + f['slug'])}): {resumo_txt(f['body'], 200)}" for f in figma]
    L += ["", "## Opcional", "",
          f"- [Texto completo de projetos e artigos]({SITE_URL}/llms-full.txt)",
          f"- [Currículo em PDF]({CFG['curriculo']})",
          f"- [LinkedIn]({LINKEDIN})", ""]
    (OUT / "llms.txt").write_text("\n".join(L), encoding="utf-8")

    def limpo(t):
        t = re.sub(r"<p class=\"sp0?\"></p>|<span class=\"l(sp|gap)\"></span>|<!-- secao -->", "", t)
        t = re.sub(r"<[^>]+>", "", t)
        t = re.sub(r"\]\(/", "](" + SITE_URL + "/", t)
        return re.sub(r"\n{3,}", "\n\n", t).strip()
    F = [f"# Vinícius Souza Girardi: projetos e artigos (texto completo)", "", f"> {S['descricao']}", ""]
    for p in projetos:
        F += [f"## Projeto: {p['titulo']}", "", f"URL: {u('/' + p['slug'])}", "", resumo_txt(p.get("descricao", ""), 400), "", limpo(p["body"]), ""]
    for a in artigos:
        F += [f"## Artigo: {a['titulo']}", "", f"URL: {u('/conteudos/' + a['slug'])}", f"Data: {a.get('data', '')}", "", limpo(a["body"]), ""]
    (OUT / "llms-full.txt").write_text("\n".join(F), encoding="utf-8")


def main():
    reservados = {"assets", "content", "_site", ".github"}
    choque = [p["slug"] for p in projetos if p["slug"] in reservados]
    if choque:
        sys.exit(f"Slug de projeto reservado: {choque}")
    choque = [i["slug"] for i in artigos + livros + figma if i["slug"] in {s for s, _, _ in SECOES}]
    if choque:
        sys.exit(f"Esse nome de arquivo é o de uma página de Conteúdos, troque: {choque}")
    if NA_RAIZ:
        # apaga só o que o build gerou da última vez
        if MANIFEST.exists():
            for rel in MANIFEST.read_text().split():
                f = ROOT / rel
                if f.is_file():
                    f.unlink()
                    d = f.parent
                    while d != ROOT and d.exists() and not any(d.iterdir()):
                        d.rmdir(); d = d.parent
    else:
        if OUT.exists():
            shutil.rmtree(OUT)
        OUT.mkdir()
        shutil.copytree(ROOT / "assets", OUT / "assets", ignore=shutil.ignore_patterns("icons"))
    (OUT / ".nojekyll").write_text("")
    if CFG.get("dominio"):
        (OUT / "CNAME").write_text(CFG["dominio"] + "\n")
    build_home(); build_projetos(); build_conteudos(); build_sobre(); build_404(); build_search_and_sitemap()
    if NA_RAIZ:
        GERADOS.update(["sitemap.xml", "robots.txt", "assets/search.json", "site.webmanifest", "llms.txt", "llms-full.txt"])
        MANIFEST.write_text("\n".join(sorted(GERADOS)) + "\n")
    agendados = [a for a in artigos_todos if a["_d"] and a["_d"] > TODAY]
    print(f"Site gerado em {OUT}: {len(projetos)} projetos, {len(artigos)} artigos, {len(livros)} livros, {len(figma)} arquivos Figma.")
    if agendados:
        print("Agendados (aparecem sozinhos na data):", ", ".join(f"{a['slug']} ({a['data']})" for a in agendados))
    if "--serve" in sys.argv:
        import functools, http.server
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(OUT))
        print("Abra http://localhost:8000" + (BASE or "") + "/")
        if BASE:
            print("Dica: para testar localmente, rode com base vazia: BASE= python3 build.py --serve")
        http.server.ThreadingHTTPServer(("", 8000), handler).serve_forever()


if __name__ == "__main__":
    if os.environ.get("BASE") is not None:
        BASE = os.environ["BASE"].rstrip("/")
    main()
