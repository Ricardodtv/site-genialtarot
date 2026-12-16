#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""qual-signo-combina.py — 09/12/2026, pedido dele («faz os 10 um de cada vez», oportunidade n.º 4 do relatório
«🔎 Pesquisas reais e oportunidades — site + canal (09-12-2026)»).

Medido: o autocomplete do Google e do YouTube (BR e PT) dá 70 sugestões distintas do tipo «signos que combinam»,
«<signo> combina com qual signo», «qual signo combina com <signo>». O site tem as 78 páginas de pares, mas nenhuma
porta de entrada com essas palavras (/compatibilidade pos. 66, /signos-que-combinam 1 impressão).

Faz 12 páginas FIXAS, /qual-signo-combina-com-<signo>: a resposta no topo (os 3 pares com a nota mais alta), os 12
pares desse signo por ordem da nota que JÁ EXISTE (compat-textos-a.py/b.py), com a primeira frase do resumo e a ligação
à página do par; os 2 mais difíceis com o desafio; perguntas frequentes. Nada de compatibilidade nova é escrito aqui.
Põe um cartão «Com quem combina cada signo» em /signos-que-combinam, /compatibilidade e em cada /signo/<s>
(marcadores <!-- qual-signo-combina -->). Idempotente. Corre no fim do gerar-signos.py."""
import os, re, json, html
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
E = lambda x: html.escape(str(x), quote=True)
SITE = "https://genialtarot.com"
S = json.load(open("signos-textos.json", encoding="utf-8"))
GLIFO = "♈♉♊♋♌♍♎♏♐♑♒♓"
CA = {}; exec(open("compat-textos-a.py", encoding="utf-8").read(), CA)
CB = {}; exec(open("compat-textos-b.py", encoding="utf-8").read(), CB)
COMP = {(int(c["i"]), int(c["j"])): c for c in CA["COMPAT_A"] + CB["COMPAT_B"]}
def par(i, j): return COMP[(min(i, j), max(i, j))]
def slug_par(i, j): return f"compatibilidade-{S[min(i, j)]['slug']}-e-{S[max(i, j)]['slug']}"
def nome(i): s = S[i]; return s["pt"] if s["pt"] == s["br"] else f"{s['pt']} ({s['br']})"
def frase1(t):
    m = re.match(r"(.+?[.!?])(\s|$)", t.strip()); return m.group(1) if m else t
def coracoes(n): n = int(n); return "♥" * n + "♡" * (5 - n)

modelo = open("cuspide-dos-signos.html", encoding="utf-8").read()
CAB = modelo[:modelo.index("</header>") + len("</header>")]
ROD = modelo[modelo.index("<footer"):]
ROD = ROD.replace('document.getElementById("bt").addEventListener("click",', 'document.getElementById("bt")&&document.getElementById("bt").addEventListener("click",')  # a calculadora da cúspide não existe aqui
EST = """<style>
.pares{display:grid;gap:.7rem}
.pares a.par{display:block;text-decoration:none;color:var(--texto);border:1px solid var(--borda);border-radius:1rem;padding:.7rem 1rem;background:oklch(0.22 0.07 290 / .55)}
.pares a.par:hover{border-color:var(--ouro)} .pares .cab-par{display:flex;justify-content:space-between;gap:.6rem;align-items:baseline}
.pares .nota{color:var(--ouro);white-space:nowrap} .pares p{margin:.3rem 0 0;color:var(--suave);font-size:.95rem}
.resp-par{font-size:1.15rem;text-align:center;max-width:42rem;margin:.6rem auto 0} .resp-par b{color:var(--ouro)}
</style>"""

def pagina(i):
    s = S[i]; slug = f"qual-signo-combina-com-{s['slug']}"; url = f"{SITE}/{slug}"
    ordem = sorted(range(12), key=lambda j: (-int(par(i, j)["nota"]), j))
    top = [j for j in ordem if j != i][:3]
    dificeis = [j for j in sorted(range(12), key=lambda j: (int(par(i, j)["nota"]), j)) if j != i][:2]
    nomes_top = ", ".join(S[j]["pt"] for j in top[:-1]) + " e " + S[top[-1]]["pt"]
    tit = f"Qual signo combina com {nome(i)}? Os melhores pares no amor"
    if len(tit) > 66: tit = f"Qual signo combina com {nome(i)}? Os melhores pares"   # «(Câncer)» fica: é como o Brasil pesquisa
    desc = (f"{nome(i)} combina mais com {nomes_top}. Veja os 12 signos por ordem de afinidade com {s['pt']}, "
            f"no amor e na amizade, e os pares mais difíceis.")
    if len(desc) > 160: desc = f"{s['pt']} combina mais com {nomes_top}. Os 12 signos por ordem de afinidade, no amor e na amizade."
    lista = "".join(
        f'<a class="par" href="/{slug_par(i, j)}"><div class="cab-par"><b>{GLIFO[j]}︎ {E(nome(i)) if j == i else E(s["pt"]) + " e " + E(nome(j))}'
        f'{" (o mesmo signo)" if j == i else ""}</b><span class="nota" aria-label="afinidade {par(i, j)["nota"]} de 5">{coracoes(par(i, j)["nota"])}</span></div>'
        f'<p>{E(frase1(par(i, j)["resumo"]))}</p></a>' for j in ordem)
    dif = "".join(f'<h3><a href="/{slug_par(i, j)}">{E(s["pt"])} e {E(nome(j))}</a></h3><p>{E(par(i, j)["desafios"])} <i>{E(par(i, j)["conselho"])}</i></p>' for j in dificeis)
    faq = [
        (f"Qual é o signo que mais combina com {s['pt']}?",
         f"Pelas afinidades de elemento e de feitio, {nome(i)} combina sobretudo com {nomes_top}. Cada par tem a sua página com o amor, a amizade, os desafios e um conselho."),
        (f"Qual é o signo que menos combina com {s['pt']}?",
         f"Os pares mais difíceis para {s['pt']} são com {S[dificeis[0]]['pt']} e com {S[dificeis[1]]['pt']}. Difícil não quer dizer impossível: pede mais conversa e paciência dos dois lados."),
        (f"{s['pt']} combina com {s['pt']}?",
         f"{frase1(par(i, i)['resumo'])} A afinidade entre dois {s['pt']} é de {par(i, i)['nota']} em 5."),
        ("O signo solar chega para saber se um casal combina?",
         "Não. O signo solar dá o tom, mas a Lua, Vénus, Marte e o Ascendente de cada um contam muito. A sinastria, que compara os dois mapas completos, é a leitura que responde de verdade."),
    ]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": tit, "description": desc, "image": f"{SITE}/signos/signo-{s['slug']}.webp", "inLanguage": "pt",
         "author": {"@type": "Person", "name": "Mestre Alberto", "url": SITE + "/sobre"},
         "publisher": {"@type": "Organization", "name": "Genial Tarot", "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + "/og-image.jpg"}},
         "mainEntityOfPage": url},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Signos que combinam", "item": SITE + "/signos-que-combinam"},
            {"@type": "ListItem", "position": 3, "name": f"Qual signo combina com {s['pt']}", "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]}]}
    cab = re.sub(r"<title>.*?</title>", f"<title>{E(tit)}</title>", CAB, count=1, flags=re.S)
    for attr, val in (('name="description"', desc), ('property="og:title"', tit), ('property="og:description"', desc),
                      ('name="twitter:title"', tit), ('name="twitter:description"', desc), ('property="og:url"', url),
                      ('property="og:image"', f"{SITE}/signos/signo-{s['slug']}.webp")):
        cab = re.sub(r'(<meta\s+' + attr + r'\s+content=")[^"]*(")', lambda mm: mm.group(1) + E(val) + mm.group(2), cab, count=1)
    cab = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda mm: mm.group(1) + url.replace("/qual-signo-combina-com-", "/signos-compativeis-com-") + mm.group(2), cab, count=1)   # 16/12/2026: textos repetidos; a oficial é a signos-compativeis
    cab = re.sub(r'<meta property="og:image:(?:alt|width|height)"[^>]*>\n?', "", cab)
    cab = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>\n?', "", cab, flags=re.S)
    cab = cab.replace("</head>", '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False) + "\n</script>\n" + EST + "\n</head>", 1)
    outros = "".join(f'<a href="/qual-signo-combina-com-{S[k]["slug"]}">{GLIFO[k]}︎ {E(S[k]["pt"])}</a>' for k in range(12) if k != i)
    corpo = f"""
  <section class="heroi">
    <img class="foto-mestre" src="/signos/signo-{s['slug']}.webp" alt="{E(s['pt'])}" width="100" height="100" />
    <h1><span class="az">Qual signo combina com {E(nome(i))}?</span></h1>
    <p class="resp-par">{E(s['pt'])} combina mais com <b>{" · ".join(f"{GLIFO[j]}︎ {E(nome(j))}" for j in top)}</b>.</p>
  </section>
  <section class="cartao"><h2>Os 12 signos com {E(s['pt'])}, do que mais combina ao mais difícil</h2><p>A afinidade de 1 a 5 corações. Toque num par para ler o amor, a amizade, os desafios e o conselho.</p><div class="pares">{lista}</div></section>
  <section class="cartao texto"><h2>Os pares mais difíceis para {E(s['pt'])}</h2>{dif}</section>
  <section class="cartao texto"><h2>Perguntas frequentes</h2>{"".join(f"<h3>{E(q)}</h3><p>{E(r)}</p>" for q, r in faq)}</section>
  <section class="cartao" style="text-align:center"><h2>Com quem combina cada signo</h2><div class="ligas">{outros}</div></section>
  <section class="cartao" style="text-align:center"><h2>Para continuar</h2><div class="ligas"><a href="/signo/{s['slug']}">{GLIFO[i]}︎ {E(s['pt'])}: personalidade e horóscopo de hoje</a><a href="/signos-que-combinam">💞 Signos que combinam</a><a href="/compatibilidade">💑 Compatibilidade dos signos</a><a href="/mapa-amor">🌌 Mapa do Amor do casal</a><a href="/tarot-do-amor">❤️ Tarot do Amor</a></div></section>
"""
    open(f"{slug}.html", "w", encoding="utf-8").write(cab + corpo + ROD)
    return slug

feitas = [pagina(i) for i in range(12)]

CART = ('<!-- qual-signo-combina -->\n<section class="cartao" style="text-align:center;max-width:760px;margin:1.5rem auto"><h2>Com quem combina cada signo</h2><div class="ligas">'
        + "".join(f'<a href="/qual-signo-combina-com-{S[k]["slug"]}">{GLIFO[k]}︎ {E(S[k]["pt"])}</a>' for k in range(12)) + "</div></section>\n<!-- /qual-signo-combina -->\n")
alvos = ["signos-que-combinam.html", "compatibilidade.html"] + [f"signo/{x['slug']}.html" for x in S]
for f in alvos:
    if not os.path.exists(f): continue
    t = open(f, encoding="utf-8").read(); a = t
    t = re.sub(r"<!-- qual-signo-combina -->.*?<!-- /qual-signo-combina -->\n?", "", t, flags=re.S)
    if f.startswith("signo/"):
        k = next(x for x in range(12) if S[x]["slug"] in f)
        bloco = (f'<!-- qual-signo-combina -->\n<section class="cartao" style="text-align:center"><h2>Com quem combina {E(S[k]["pt"])}?</h2>'
                 f'<div class="ligas"><a href="/qual-signo-combina-com-{S[k]["slug"]}">💞 Os 12 signos por ordem de afinidade com {E(S[k]["pt"])}</a></div></section>\n<!-- /qual-signo-combina -->\n')
    else:
        bloco = CART
    i = t.find('<section class="faq-genial"')
    if i < 0: i = t.rfind("<footer")
    if i > 0: t = t[:i] + bloco + t[i:]
    if t != a: open(f, "w", encoding="utf-8").write(t)
print("qual-signo-combina:", len(feitas), "páginas")
