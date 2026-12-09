#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cartas-ciganas-gerar.py — 09/12/2026, pedido dele («segue para o 6 e o 9», oportunidade n.º 9 do relatório
«🔎 Pesquisas reais e oportunidades — site + canal (09-12-2026)»).

Medido: autocomplete BR/PT «baralho cigano significado das cartas», «36 cartas significado», «para iniciantes»;
/tarot-cigano na posição 23 e nenhuma página por carta, apesar de o Baralho Cigano GT (o baralho dele) estar no site.

Faz 36 páginas FIXAS, /baralho-cigano-NN-<nome>, com a imagem da carta do Baralho Cigano GT (cartas-ciganas/), e os
textos de cartas-ciganas-textos.json (essência, amor, trabalho e dinheiro, sim ou não, 4 combinações, conselho, FAQ),
coerentes com o significado curto que o /tarot-cigano já tem. Põe um cartão com as 36 no /tarot-cigano
(marcadores <!-- cartas-ciganas -->). Idempotente. Corre no fim do gerar-signos.py.
    python3 cartas-ciganas-gerar.py"""
import os, re, json, html, unicodedata
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
E = lambda x: html.escape(str(x), quote=True)
SITE = "https://genialtarot.com"
T = {c["n"]: c for c in json.load(open("cartas-ciganas-textos.json", encoding="utf-8"))}
IMG = {int(f[:2]): f for f in os.listdir("cartas-ciganas") if re.match(r"\d\d-.+\.webp$", f)}
def base(n): return IMG[n][:-5]                       # 07-serpente
def slug(n): return f"baralho-cigano-{base(n)}"
def nome(n): c = T[n]; return c["nome"] + (f" ({c['nome_br']})" if c.get("nome_br") else "")
assert sorted(T) == list(range(1, 37)) and sorted(IMG) == list(range(1, 37)), "faltam cartas ou textos"

modelo = open("cuspide-dos-signos.html", encoding="utf-8").read()
CAB = modelo[:modelo.index("</header>") + len("</header>")]
ROD = modelo[modelo.index("<footer"):]
EST = """<style>
.carta-cig{display:flex;flex-wrap:wrap;gap:1.2rem;align-items:flex-start;justify-content:center}
.carta-cig img{width:min(15rem,60vw);height:auto;border-radius:1rem;box-shadow:0 10px 30px rgba(0,0,0,.45)}
.carta-cig .lado{flex:1 1 18rem}
.simnao{display:inline-block;padding:.2rem .8rem;border-radius:999px;border:1px solid var(--ouro);color:var(--ouro);font-weight:700}
.combos a{display:flex;gap:.8rem;align-items:center;text-decoration:none;color:var(--texto);border:1px solid var(--borda);border-radius:1rem;padding:.5rem .8rem;margin:.5rem 0;background:oklch(0.22 0.07 290 / .55)}
.combos img{width:3.2rem;height:auto;border-radius:.4rem} .combos a:hover{border-color:var(--ouro)}
.nav-cig{display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap}
</style>"""

def pagina(n):
    c = T[n]; url = f"{SITE}/{slug(n)}"; img = f"{SITE}/cartas-ciganas/{IMG[n]}"
    tit = f"Carta {n} {nome(n)} no Baralho Cigano: significado e amor"
    if len(tit) > 65: tit = f"Carta {n} {nome(n)} no Baralho Cigano: significado"
    if len(tit) > 65: tit = f"{nome(n)}, carta {n} do Baralho Cigano: significado"
    p1 = re.split(r"(?<=[.!?])\s", c["essencia"].strip())[0]
    desc = f"O significado da carta {n}, {nome(n)}, no Baralho Cigano: {p1} Amor, trabalho, sim ou não e combinações."
    if len(desc) > 160: desc = f"O significado da carta {n}, {nome(n)}, no Baralho Cigano: no amor, no trabalho e no dinheiro, sim ou não e as combinações."
    paras = [p for p in re.split(r"\n\s*\n|\n", c["essencia"].strip()) if p.strip()]
    combos = "".join(f'<a href="/{slug(k["com"])}"><img src="/cartas-ciganas/{IMG[k["com"]]}" alt="{E(nome(k["com"]))}" width="969" height="1624" loading="lazy" />'
                     f'<span><b>{E(c["nome"])} + {E(nome(k["com"]))}</b><br>{E(k["texto"])}</span></a>' for k in c["combinacoes"])
    faq = [(f["q"], f["r"]) for f in c["faq"]]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": tit, "description": desc, "image": img, "inLanguage": "pt",
         "author": {"@type": "Person", "name": "Mestre Alberto", "url": SITE + "/sobre"},
         "publisher": {"@type": "Organization", "name": "Genial Tarot", "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + "/og-image.jpg"}},
         "mainEntityOfPage": url},
        {"@type": "ImageObject", "contentUrl": img, "name": f"{nome(n)}, carta {n} do Baralho Cigano Genial Tarot", "creditText": "Genial Tarot · Mestre Alberto", "copyrightNotice": "© Genial Tarot"},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Tarot Cigano", "item": SITE + "/tarot-cigano"},
            {"@type": "ListItem", "position": 3, "name": f"Carta {n} {nome(n)}", "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]}]}
    cab = re.sub(r"<title>.*?</title>", f"<title>{E(tit)}</title>", CAB, count=1, flags=re.S)
    for attr, val in (('name="description"', desc), ('property="og:title"', tit), ('property="og:description"', desc),
                      ('name="twitter:title"', tit), ('name="twitter:description"', desc), ('property="og:url"', url), ('property="og:image"', img)):
        cab = re.sub(r'(<meta\s+' + attr + r'\s+content=")[^"]*(")', lambda mm: mm.group(1) + E(val) + mm.group(2), cab, count=1)
    cab = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda mm: mm.group(1) + url + mm.group(2), cab, count=1)
    cab = re.sub(r'<meta property="og:image:(?:alt|width|height)"[^>]*>\n?', "", cab)
    cab = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>\n?', "", cab, flags=re.S)
    cab = cab.replace("</head>", '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False) + "\n</script>\n" + EST + "\n</head>", 1)
    ant, seg = (n - 2) % 36 + 1, n % 36 + 1
    corpo = f"""
  <section class="heroi">
    <h1><span class="az">Carta {n}: {E(nome(n))}</span></h1>
    <p class="sub">O significado da carta {n} do Baralho Cigano, no amor, no trabalho e no dinheiro.</p>
  </section>
  <section class="cartao"><div class="carta-cig"><img src="/cartas-ciganas/{IMG[n]}" alt="{E(nome(n))}, carta {n} do Baralho Cigano Genial Tarot" width="969" height="1624" fetchpriority="high" />
    <div class="lado texto"><h2>O que significa {E(c['nome'])}</h2>{"".join(f"<p>{E(p)}</p>" for p in paras)}
    <p><b>Sim ou não?</b> <span class="simnao">{E(c['sim_nao']['resposta'])}</span> {E(c['sim_nao']['texto'])}</p></div></div></section>
  <section class="cartao texto"><h2>{E(c['nome'])} no amor</h2><p>{E(c['amor'])}</p></section>
  <section class="cartao texto"><h2>{E(c['nome'])} no trabalho e no dinheiro</h2><p>{E(c['trabalho'])}</p></section>
  <section class="cartao texto"><h2>Combinações de {E(c['nome'])} com outras cartas</h2><div class="combos">{combos}</div></section>
  <section class="cartao texto"><h2>O conselho de {E(c['nome'])}</h2><p>{E(c['conselho'])}</p></section>
  <section class="cartao texto"><h2>Perguntas frequentes</h2>{"".join(f"<h3>{E(q)}</h3><p>{E(r)}</p>" for q, r in faq)}</section>
  <section class="cartao"><div class="nav-cig"><a href="/{slug(ant)}">← Carta {ant}: {E(nome(ant))}</a><a href="/{slug(seg)}">Carta {seg}: {E(nome(seg))} →</a></div></section>
  <section class="cartao" style="text-align:center"><h2>Para continuar</h2><div class="ligas"><a href="/tarot-cigano">🃏 As 36 cartas e a tiragem grátis</a><a href="/tarot-gratis">🔮 Tarot grátis</a><a href="/loja">🛍️ Baralho Cigano GT na loja</a></div>
    <p class="fonte">As imagens são do Baralho Cigano Genial Tarot, o baralho próprio do Mestre Alberto.</p></section>
"""
    open(f"{slug(n)}.html", "w", encoding="utf-8").write(cab + corpo + ROD)

for n in range(1, 37): pagina(n)

CART = ('<!-- cartas-ciganas -->\n<section class="cartao" style="text-align:center;max-width:760px;margin:1.5rem auto"><h2>Cada carta do Baralho Cigano em pormenor</h2><div class="ligas">'
        + "".join(f'<a href="/{slug(n)}">{n} · {E(nome(n))}</a>' for n in range(1, 37)) + "</div></section>\n<!-- /cartas-ciganas -->\n")
f = "tarot-cigano.html"; t = open(f, encoding="utf-8").read(); a = t
t = re.sub(r"<!-- cartas-ciganas -->.*?<!-- /cartas-ciganas -->\n?", "", t, flags=re.S)
i = t.find('<section class="faq-genial"')
if i < 0: i = t.rfind("<footer")
if i > 0: t = t[:i] + CART + t[i:]
if t != a: open(f, "w", encoding="utf-8").write(t)
print("cartas-ciganas: 36 páginas")
