#!/usr/bin/env python3
"""montra-rezas.py — 29/11/2026, pedido dele (GT·0705): os cartões de /rezas-e-oracoes com a IMAGEM de cada reza
no topo e arrumados por TEMAS com um título dourado.

Lê os cartões que já lá estão (a grelha .doze do gerar-signos.py, ou a montra já feita por este guião) e
reescreve só essa secção. Imagem = /retratos/<página>.webp (a do topo da reza); sem imagem → fundo dourado com o
ícone do tema, até haver imagem. Idempotente; corre no fim do gerar-signos.py."""
import re, os, html

F = "rezas-e-oracoes.html"
GRUPOS = [  # (chave, título, ícone, páginas por ordem)
    ("olhado", "Mau Olhado, Inveja e Quebranto", "👁️",
     ["reza-mau-olhado", "reza-tirar-o-quebranto", "reza-mal-de-inveja", "reza-afastar-as-bruxas", "reza-assombramento"]),
    ("coser", "Coser e Talhar: o Corpo", "🪡",
     ["reza-coser-a-carne-quebrada", "reza-coser-o-pe-aberto", "reza-espinhela-caida", "reza-dor-ciatica", "reza-dor-de-cabeca",
      "talhar-o-ar", "reza-talhar-o-sol", "reza-erisipela-e-coxo", "reza-herpes-e-peconha", "reza-cortar-o-cobrao",
      "reza-talhar-aftas", "reza-talhar-as-espinhas", "reza-talhar-a-triz"]),
    ("criancas", "Para as Crianças", "👶",
     ["anjo-da-guarda", "reza-ventre-caido", "reza-talhar-as-bichas", "reza-tirar-a-lua-as-criancas", "reza-tirar-o-entrepaco",
      "talhar-o-medo", "reza-para-a-crianca-falar"]),
    ("protecao", "Proteção e Casa", "🛡️",
     ["oracao-protecao-energias", "responso-limpar-a-casa", "oracao-boa-energia", "oracao-cruz-boa-energia",
      "oracao-folha-de-louro", "reza-santa-barbara-trovoadas", "oracao-consulta-espiritual"]),
    ("prosperidade", "Prosperidade e Negócios", "💰",
     ["oracao-vida-financeira", "oracao-prosperidade-negocios", "oracao-prosperidade-equilibrio", "oracao-das-melhorias"]),
    ("amor", "Amor, Coragem e Paz", "❤️",
     ["oracao-decisao-e-atitude", "oracao-coragem-e-forca", "oracao-para-o-mar"]),
    ("tradicao", "Tradição e Santos", "⛪",
     ["responso-santo-antonio", "reza-credo-da-quaresma", "reza-ar-de-defunto"]),
]
IMG_EXTRA = {"anjo-da-guarda": "/retratos/anjo-da-guarda-topo.webp"}

CSS = """<style>
.rz-montra{display:grid;gap:2.2rem}
.rz-grupo{font-family:var(--titulo);color:var(--ouro);font-size:clamp(1.25rem,3.5vw,1.6rem);text-align:center;margin:0 0 1rem;letter-spacing:.03em;display:flex;align-items:center;gap:.8rem}
.rz-grupo::before,.rz-grupo::after{content:"";flex:1;height:1px;background:linear-gradient(90deg,transparent,oklch(0.85 0.13 88 / .6),transparent)}
.rz-grelha{display:grid;gap:1rem;grid-template-columns:repeat(auto-fill,minmax(15rem,1fr))}
.rz-c{display:flex;flex-direction:column;text-decoration:none;color:var(--texto);background:oklch(0.20 0.06 272 / .9);border:1px solid var(--borda);border-radius:1.1rem;overflow:hidden;transition:transform .25s,border-color .25s,box-shadow .25s}
.rz-c:hover,.rz-c:focus-visible{transform:translateY(-4px);border-color:var(--ouro);box-shadow:0 10px 28px oklch(0.85 0.13 88 / .18)}
.rz-img{display:block;aspect-ratio:16/10;overflow:hidden;background:radial-gradient(circle at 50% 40%,oklch(0.55 0.12 80),oklch(0.28 0.08 60) 70%,oklch(0.20 0.06 272));position:relative}
.rz-img img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .6s}
.rz-c:hover .rz-img img{transform:scale(1.06)}
.rz-img i{position:absolute;inset:0;display:grid;place-items:center;font-style:normal;font-size:3rem;filter:drop-shadow(0 2px 8px #0008)}
.rz-txt{padding:.85rem 1rem 1rem;display:block}
.rz-txt b{display:block;font-size:1.02rem;line-height:1.3}
.rz-txt small{display:block;color:var(--suave);margin-top:.35rem;font-size:.88rem;line-height:1.4}
.rz-et{position:absolute;left:.5rem;top:.5rem;display:flex;flex-wrap:wrap;gap:.3rem;z-index:1}
.rz-et span{font:700 .72rem/1 Inter,system-ui,sans-serif;letter-spacing:.02em;padding:.32rem .55rem;border-radius:999px;box-shadow:0 2px 8px #0007;white-space:nowrap}
.rz-et .e-gratis{background:#1f7a4d;color:#fff}.rz-et .e-mestre{background:linear-gradient(135deg,#ffe9a6,#e2a93a);color:#2a0c18}
.rz-et .e-membros{background:#6b2fb3;color:#fff}.rz-et .e-venda{background:#c0392b;color:#fff}
.rz-legenda{text-align:center;color:var(--suave);font-size:.9rem;margin:0 0 1.4rem;display:flex;flex-wrap:wrap;justify-content:center;gap:.4rem 1.1rem}
.rz-legenda span{display:inline-flex;align-items:center;gap:.35rem}.rz-legenda i{font-style:normal;width:.7rem;height:.7rem;border-radius:50%;display:inline-block}
</style>"""

# 30/11/2026 (ponto 7 da análise imacursos, «faz todos os pontos»): ETIQUETAS DE ACESSO nos cartões, para a pessoa saber
# antes de clicar o que encontra lá dentro. Lidas da própria página da reza, nunca supostas:
#   📖 Grátis (excerto)  → a página mostra «Um excerto da reza»          · 📖 Grátis → lê-se tudo na página
#   🙏 O Mestre faz      → a página tem «O Mestre Alberto faz esta …»   (por marcação, consultório ou à distância)
# 👑 Membros / 🛒 À venda só quando existirem de facto (plano de assinatura e venda de rezas a 5 € esperam pelo OK dele):
# basta acrescentar aqui, ex. ACESSO["reza-mau-olhado"] = ["venda"].
ACESSO = {}
NOME_ET = {"gratis": "📖 Grátis", "gratis-excerto": "📖 Grátis · excerto", "mestre": "🙏 O Mestre faz",
           "membros": "👑 Membros", "venda": "🛒 À venda"}
CLASSE_ET = {"gratis": "e-gratis", "gratis-excerto": "e-gratis", "mestre": "e-mestre", "membros": "e-membros", "venda": "e-venda"}

def etiquetas(slug):
    if slug in ACESSO: return ACESSO[slug]
    try: t = open(slug + ".html", encoding="utf-8").read()
    except OSError: return []
    et = ["gratis-excerto" if "Um excerto da reza" in t else "gratis"]
    if re.search(r"O Mestre Alberto faz est[ae] (reza|oração|oracao|responso|benzedura)", t): et.append("mestre")
    return et


def cartoes(s):
    """{slug: (titulo, sub)} de todos os cartões que estão na página (grelha antiga ou montra nova)."""
    m = re.search(r'<section class="rz-montra-sec">.*?</section><!--/rz-->', s, re.S) or \
        re.search(r'<section><div class="doze">.*?</div></section>', s, re.S)
    if not m: raise SystemExit("montra-rezas: não achei a grelha")
    d = {}
    for a in re.finditer(r'<a (?:class="rz-c" )?href="/([^"]+)"[^>]*>(.*?)</a>', m.group(0), re.S):
        b = re.search(r'<b>(.*?)</b>', a.group(2), re.S); sm = re.search(r'<small>(.*?)</small>', a.group(2), re.S)
        t = html.unescape(re.sub(r'^[^\wÀ-ÿ«]+', '', re.sub('<[^>]+>', '', b.group(1))).strip()) if b else a.group(1)
        d[a.group(1)] = (t, html.unescape(sm.group(1)).strip() if sm else "")
    return m, d


def imagem(slug):
    if slug in IMG_EXTRA and os.path.exists(IMG_EXTRA[slug].lstrip("/")): return IMG_EXTRA[slug]
    return f"/retratos/{slug}.webp" if os.path.exists(f"retratos/{slug}.webp") else None


s = open(F, encoding="utf-8").read()
m, d = cartoes(s)
vistos, blocos, n_img = set(), [], 0
for chave, tit, ico, slugs in GRUPOS:
    resto = [x for x in slugs if x in d]
    if chave == "tradicao": resto += [x for x in d if x not in vistos and x not in resto and all(x not in g[3] for g in GRUPOS)]
    cs = []
    for x in resto:
        vistos.add(x); t, sub = d[x]; im = imagem(x)
        n_img += bool(im)
        fig = f'<img src="{im}" alt="{html.escape(t)}" loading="lazy" width="640" height="400">' if im else f'<i aria-hidden="true">{ico}</i>'
        et = "".join(f'<span class="{CLASSE_ET[e]}">{NOME_ET[e]}</span>' for e in etiquetas(x))
        cs.append(f'<a class="rz-c" href="/{x}"><span class="rz-img">{f'<span class="rz-et">{et}</span>' if et else ''}{fig}</span><span class="rz-txt"><b>{html.escape(t)}</b>'
                  + (f'<small>{html.escape(sub)}</small>' if sub else '') + '</span></a>')
    if cs: blocos.append(f'<div id="{chave}"><h2 class="rz-grupo">{ico} {tit}</h2><div class="rz-grelha">{"".join(cs)}</div></div>')
LEGENDA = ('<p class="rz-legenda"><span><i style="background:#1f7a4d"></i>📖 Grátis: lê aqui a tradição e a reza (ou um excerto)</span>'
           '<span><i style="background:#e2a93a"></i>🙏 O Mestre faz: no consultório em Fafe ou à distância, por marcação</span></p>')
novo = f'<section class="rz-montra-sec">{CSS}{LEGENDA}<div class="rz-montra">{"".join(blocos)}</div></section><!--/rz-->'
s = s[:m.start()] + novo + s[m.end():]
open(F, "w", encoding="utf-8").write(s)
print(f"montra-rezas: {len(vistos)} cartões em {len(blocos)} temas, {n_img} com imagem")
