#!/usr/bin/env python3
"""Horas iguais (14/12/2026, pedido dele depois da análise ao Astrocentro/Astrocenter: «avança com as horas iguais»).

/horas-iguais (página principal, com a ferramenta «Que hora viu?» e o anjo que rege agora) e /horas-iguais/HH-MM
(24 horas iguais, 13 invertidas, 10 em sequência). Cada hora liga ao anjo regente (tradição dos 72 anjos: cada um rege
20 minutos do dia a partir das 00:00), ao arcano (soma dos algarismos, até 21) e ao número (soma reduzida, 11 e 22 ficam).
Os factos saem de ~/horas-iguais/factos.py; os textos de ~/horas-iguais/textos.json (claude -p, ver textos.py).
Aparência copiada de profeccao-astrologia.html. Imagens do ChatGPT do Fold: horas-iguais-N.webp e hora-HH-MM.webp.
Correr: python3 gerar-horas-iguais.py
"""
import datetime, html, json, os, re, urllib.parse
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
D = os.path.expanduser("~/horas-iguais")
F = json.load(open(f"{D}/factos.json", encoding="utf-8"))
T = json.load(open(f"{D}/textos.json", encoding="utf-8"))
def _dois(m):
    """A mensagem vem às vezes num só bloco: parte-se em dois parágrafos pela frase do meio."""
    if isinstance(m, list) and len(m) == 2: return m
    t = " ".join(m) if isinstance(m, list) else m
    fr = re.split(r"(?<=[.!?])\s+", t.strip()); k = max(1, len(fr) // 2)
    return [" ".join(fr[:k]), " ".join(fr[k:])]
for _x in T.values(): _x["mensagem"] = _dois(_x["mensagem"])
SITE = "https://genialtarot.com"
BASE = open("profeccao-astrologia.html", encoding="utf-8").read()
HEAD = BASE.split("</head>")[0]
FONTES = re.search(r'<link rel="preconnect".*?rel="stylesheet" />', HEAD, re.S).group(0)
ESTILOS = "\n".join(re.findall(r"(?s)<style>.*?</style>", HEAD))
TOPO = re.search(r'(?s)<body>.*?</header>', BASE).group(0)
FIM = re.search(r"(?s)<!-- gt-casa:inicio -->.*", BASE).group(0)
FIM = re.sub(r'<script async src="https://www.googletagmanager.*?</script>\s*', "", FIM, flags=re.S)  # o por-beacon.sh põe o que falta
HOJE = datetime.date.today().isoformat()
e = lambda s: html.escape(str(s), quote=True)
TIPO = {"igual": ("Horas iguais", "hora igual"), "invertida": ("Horas invertidas", "hora invertida"), "sequencia": ("Horas em sequência", "hora em sequência")}
WA = "https://wa.me/351914920427?text="

EXTRA = """<style>
.hi-rel{display:block;margin:0 auto 1.2rem;max-width:520px;width:100%;height:auto}
.hi-rel .dig{font-family:Cinzel,Georgia,serif;font-size:74px;fill:#ffe2a0;text-anchor:middle;dominant-baseline:middle;filter:drop-shadow(0 0 10px #f2c96b)}
.hi-rel .dois{animation:hi-pisca 1s steps(1) infinite}
.hi-rel .tick{stroke:oklch(0.82 0.12 85 / .35);stroke-width:2}
.hi-rel .tick.on{stroke:#ffe2a0;stroke-width:5;animation:hi-luz 2.4s ease-in-out infinite alternate}
.hi-rel .anel{fill:none;stroke:oklch(0.82 0.12 85 / .25);stroke-width:1}
.hi-rel .ponto{fill:#ffe2a0;filter:drop-shadow(0 0 6px #f2c96b)}
.hi-rel .leg{font-size:15px;fill:var(--lavanda);text-anchor:middle}
@keyframes hi-pisca{50%{opacity:.15}}
@keyframes hi-luz{from{stroke-opacity:.55}to{stroke-opacity:1}}
@keyframes hi-roda{to{transform:rotate(360deg)}}
.hi-roda{transform-origin:200px 200px;animation:hi-roda 24s linear infinite}
@media(prefers-reduced-motion:reduce){.hi-rel *{animation:none!important}}
.hi-ficha{display:grid;grid-template-columns:repeat(auto-fit,minmax(11rem,1fr));gap:.7rem;margin:1rem 0 0}
.hi-ficha a,.hi-ficha div{display:block;text-decoration:none;color:var(--texto);padding:.8rem;border-radius:1rem;background:var(--vidro);border:1px solid oklch(0.82 0.12 85 / .5);text-align:center}
.hi-ficha a:hover{border-color:var(--ouro)}
.hi-ficha small{display:block;font-size:.75rem;letter-spacing:.1em;text-transform:uppercase;color:var(--suave)}
.hi-ficha b{display:block;font-family:var(--titulo);color:var(--ouro);font-size:1.15rem;margin-top:.2rem}
.hi-grade{display:grid;grid-template-columns:repeat(auto-fill,minmax(8.5rem,1fr));gap:.6rem;margin-top:1rem}
.hi-grade a{display:block;text-decoration:none;color:var(--texto);text-align:center;padding:.7rem .4rem;border-radius:1rem;background:var(--vidro);border:1px solid oklch(0.82 0.12 85 / .45);transition:transform .2s,border-color .2s}
.hi-grade a:hover,.hi-grade a:focus-visible{transform:translateY(-3px);border-color:var(--ouro)}
.hi-grade a.esta{border-color:var(--ouro);box-shadow:0 0 0 2px var(--ouro)}
.hi-grade b{display:block;font-family:var(--titulo);font-size:1.35rem;color:var(--ouro)}
.hi-grade small{display:block;color:var(--suave);font-size:.8rem}
.hi-gestos{list-style:none;padding:0;margin:1rem 0 0;display:grid;gap:.6rem}
.hi-gestos li{padding:.7rem 1rem .7rem 2.6rem;border-radius:1rem;background:var(--vidro);border:1px solid var(--borda);position:relative}
.hi-gestos li::before{content:"✦";position:absolute;left:1rem;top:.65rem;color:var(--ouro)}
.hi-oracao{font-family:var(--serifa);font-style:italic;font-size:1.3rem;color:var(--ouro);text-align:center;margin:1rem auto;max-width:34rem}
.hi-tool{display:flex;flex-wrap:wrap;gap:.8rem;justify-content:center;align-items:flex-end;margin-top:1rem}
.hi-tool label{display:flex;flex-direction:column;gap:.3rem;color:var(--suave);font-size:.92rem}
.hi-tool input{font:inherit;font-size:1.3rem;padding:.55rem .8rem;border-radius:.8rem;border:1px solid oklch(0.82 0.12 85 / .6);background:oklch(0.18 0.05 270);color:var(--lavanda)}
.hi-tool button{border:0;cursor:pointer;font:inherit;font-weight:800;color:oklch(0.22 0.06 270);background:var(--grad-ouro);border-radius:999px;padding:.75rem 1.4rem}
.hi-res{margin:1.1rem auto 0;max-width:40rem;padding:1rem 1.2rem;border-radius:1rem;background:oklch(0.22 0.07 285 / .85);border:1px solid var(--ouro);display:none}
.hi-res.on{display:block;animation:pfin .5s ease}
.hi-res .grande{font-family:var(--titulo);font-size:1.35rem;color:var(--ouro);margin:.2rem 0 .5rem}
.hi-agora{text-align:center;font-family:var(--serifa);font-size:1.2rem;color:var(--lavanda)}
.hi-agora b{color:var(--ouro)}
</style>"""


def relogio(hora, anjo_n, legenda):
    """Gráfico animado: a hora em letras grandes (os dois pontos piscam) e o anel dos 72 anjos com o anjo regente aceso."""
    import math
    t = []
    for i in range(72):
        a = math.radians(i * 5 - 90); r1, r2 = 168, (182 if i % 3 == 0 else 176)
        x1, y1, x2, y2 = 200 + r1 * math.cos(a), 200 + r1 * math.sin(a), 200 + r2 * math.cos(a), 200 + r2 * math.sin(a)
        t.append(f'<line class="tick{" on" if i == anjo_n - 1 else ""}" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
    h, m = hora.split(":")
    return (f'<svg class="hi-rel" viewBox="0 0 400 400" role="img" aria-label="{e(legenda)}"><circle class="anel" cx="200" cy="200" r="160"/>'
            + "".join(t) + '<g class="hi-roda"><circle class="ponto" cx="200" cy="22" r="5"/></g>'
            f'<text class="dig" x="200" y="196"><tspan>{h}</tspan><tspan class="dois">:</tspan><tspan>{m}</tspan></text>'
            f'<text class="leg" x="200" y="262">{e(legenda)}</text></svg>')


def pagina(cam, tit, des, og, corpo, ld):
    url = SITE + cam; t = e(tit); d = e(des)
    return f"""<!doctype html>
<html lang="pt">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{t}</title>
<meta name="description" content="{d}" />
<meta name="theme-color" content="#1d2350" />
<link rel="icon" href="/favicon.ico" />
<link rel="canonical" href="{url}" />
<meta property="og:title" content="{t}" />
<meta property="og:description" content="{d}" />
<meta property="og:type" content="article" />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="{SITE}/{og}" />
<meta name="twitter:card" content="summary_large_image" />
{FONTES}
{ESTILOS}
{EXTRA}
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False)}
</script>
</head>
{TOPO}
{corpo}
{FIM}"""


def ld_de(cam, tit, des, img, faq, migalha):
    url = SITE + cam
    g = [{"@type": "Article", "headline": tit, "description": des, "inLanguage": "pt-PT", "mainEntityOfPage": url, "image": f"{SITE}/{img}",
          "author": {"@type": "Person", "name": "Mestre Alberto", "url": SITE + "/"}, "publisher": {"@type": "Organization", "name": "Genial Tarot", "url": SITE},
          "datePublished": "2026-12-14", "dateModified": HOJE},
         {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + c} for i, (n, c) in enumerate(migalha)]}]
    if faq:
        g.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    return {"@context": "https://schema.org", "@graph": g}


def fig(src, alt, cap="", eager=False):
    c = f"<figcaption>{e(cap)}</figcaption>" if cap else ""
    return (f'<figure class="ov-fig"><img src="/{src}" alt="{e(alt)}" width="1200" height="800" loading="{"eager" if eager else "lazy"}" '
            f'decoding="async"{" fetchpriority=\"high\"" if eager else ""}>{c}</figure>')


def grade(lista, atual=None):
    return '<div class="hi-grade">' + "".join(
        f'<a href="/horas-iguais/{f["slug"]}"{" class=\"esta\"" if f["hora"] == atual else ""}><b>{f["hora"]}</b><small>{e(f["anjo"])}</small></a>' for f in lista) + "</div>"


def grupos(atual=None):
    s = ""
    for k, (nome, _) in TIPO.items():
        s += f'<h3 style="text-align:center;margin-top:1.4rem">{nome}</h3>' + grade([f for f in F if f["tipo"] == k], atual)
    return s


def wa(txt): return WA + urllib.parse.quote(txt)


def hora_pagina(f):
    x = T[f["hora"]]; nome, tn = TIPO[f["tipo"]]; h = f["hora"]; cam = f"/horas-iguais/{f['slug']}"
    tit = f"{h} {nome.lower()}: significado, anjo {f['anjo']} e amor"
    if len(tit) > 62: tit = f"{h}: significado, anjo {f['anjo']} e amor"
    des = x["sub"]
    img = f"hora-{f['slug']}.webp"; tem_img = os.path.exists(img)
    faq = [tuple(p) for p in x["faq"]]
    corpo = f"""  <section class="heroi">
    <h1><span class="az">{h}: o significado da {tn}</span></h1>
    <p class="sub">{e(x['sub'])}</p>
  </section>
  {relogio(h, f['anjo_n'], f"Anjo {f['anjo']} · {f['anjo_ini']} a {f['anjo_fim']}")}
  {fig(img, f"Imagem simbólica da {tn} {h}, com o tema do anjo {f['anjo']}", eager=True) if tem_img else ""}
  <section class="cartao texto"><h2>O que significa ver {h}</h2>
    <div class="hi-ficha"><a href="/anjo/{f['anjo_slug']}"><small>Anjo regente</small><b>{e(f['anjo'])}</b><small>{f['anjo_ini']} a {f['anjo_fim']}</small></a>
    <a href="/{f['arcano_slug']}"><small>Carta do tarot</small><b>{e(f['arcano'])}</b><small>arcano {f['arcano_n']}</small></a>
    <a href="/numerologia"><small>Número</small><b>{f['numero']}</b><small>soma de {h}</small></a>
    <a href="/horas-iguais"><small>Tipo</small><b>{nome}</b><small>ver todas</small></a></div>
    <p>{e(x['mensagem'][0])}</p><p>{e(x['mensagem'][1])}</p></section>
  <section class="cartao texto"><h2>O anjo {e(f['anjo'])} e a hora {h}</h2>
    <p>Na tradição dos 72 anjos da Cabala, cada anjo rege 20 minutos do dia. Das {f['anjo_ini']} às {f['anjo_fim']} rege <a href="/anjo/{f['anjo_slug']}">{e(f['anjo'])}</a>, o {f['anjo_n']}.º anjo, ligado a <b>{e(f['anjo_tema'].lower())}</b>. {e(f['anjo_texto'])}</p>
    <p class="hi-oracao">«{e(f['anjo_oracao'])}»</p>
    <div class="v-passos"><a href="/anjo/{f['anjo_slug']}">Conhecer o anjo {e(f['anjo'])}</a><a class="sec" href="/anjo-da-guarda">Descobrir o meu anjo da guarda</a></div></section>
  <section class="cartao texto"><h2>{h} no amor</h2><p>{e(x['amor'])}</p>
    <h2>{h} no trabalho e nas decisões</h2><p>{e(x['caminho'])}</p></section>
  <section class="cartao texto"><h2>O número {f['numero']} e a carta {e(f['arcano'])}</h2>
    <p>{e(x['numero'])} <a href="/numerologia">Saiba mais sobre numerologia</a>.</p>
    <p>{e(x['carta'])} <a href="/{f['arcano_slug']}">Ler tudo sobre {e(f['arcano'])}</a>.</p>
    <div class="v-passos"><a href="/tarot-gratis">Tirar uma carta grátis</a><a class="sec" href="/tiragem-sim-ou-nao">Tarot sim ou não</a></div></section>
  <section class="cartao texto"><h2>3 gestos depois de ver {h}</h2>
    <ul class="hi-gestos">{"".join(f"<li>{e(g)}</li>" for g in x['gestos'])}</ul>
    <p style="text-align:center;margin-top:1.2rem">Quer saber o que esta hora diz sobre a sua vida, em concreto?</p>
    <div class="v-passos"><a href="/consulta-de-tarot">Marcar uma consulta</a><a class="sec" href="{e(wa(f'Olá Mestre Alberto, tenho visto a hora {h} e gostava de falar consigo.'))}">Falar com o Mestre no WhatsApp</a></div></section>
  <section class="cartao texto"><h2>Perguntas frequentes sobre {h}</h2>{"".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in faq)}</section>
  <section class="cartao texto"><h2>Todas as horas iguais</h2><p style="text-align:center">Toque na hora que viu.</p>{grupos(h)}</section>
  <section class="cartao" style="text-align:center"><h2>Para continuar</h2><div class="ligas"><a href="/horas-iguais">🕰️ Horas iguais</a><a href="/anjo-da-guarda">👼 Anjo da guarda</a><a href="/numerologia">🔢 Numerologia</a><a href="/tarot-gratis">🃏 Tarot grátis</a><a href="/horoscopo-do-dia">✨ Horóscopo do dia</a></div></section>
"""
    ld = ld_de(cam, tit, des, img if tem_img else "horas-iguais-1.webp", faq, [("Início", "/"), ("Horas iguais", "/horas-iguais"), (h, cam)])
    return cam, pagina(cam, tit, des, img if tem_img else "horas-iguais-1.webp", corpo, ld)


HUB_FAQ = [
    ("O que significa ver horas iguais?", "Na tradição dos anjos, ver a mesma hora repetida (11:11, 22:22) é lido como um sinal para parar e prestar atenção. Cada hora tem um anjo regente, uma carta do tarot e um número, e a mensagem sai dos três."),
    ("Qual é a diferença entre horas iguais, horas espelho e horas invertidas?", "Horas iguais e horas espelho são o mesmo: os dois números repetem-se (14:14). Nas horas invertidas os minutos são a hora ao contrário (12:21). Há ainda as horas em sequência, como 12:34."),
    ("Como sei qual é o anjo de uma hora?", "Os 72 anjos da Cabala dividem o dia em partes de 20 minutos, a começar à meia-noite. Das 00:00 às 00:19 rege Vehuiah, das 00:20 às 00:39 Jeliel, e assim por diante até Mumiah, às 23:40."),
    ("Ver horas iguais é bom ou mau sinal?", "Não há horas más. Lemos estes sinais como convites à reflexão. A hora repetida pede-lhe que olhe para o momento que está a viver e para a mensagem do anjo que o rege."),
    ("Como se calcula a carta e o número de uma hora?", "Somam-se os algarismos da hora. Para a carta, a soma dá o arcano maior (de 0 a 21). Para o número, reduz-se a soma a um só algarismo, guardando o 11 e o 22. Às 12:34 a soma é 10: A Roda da Fortuna e o número 1."),
]


def hub():
    cam = "/horas-iguais"; tit = "Horas iguais e horas espelho: o significado de cada hora"
    des = "Viu 11:11, 12:34 ou 21:12? Descubra o significado das horas iguais, invertidas e em sequência: o anjo regente, a carta do tarot e o número de cada hora."
    J = json.dumps([[f["hora"], f["slug"]] for f in F])
    from importlib import util
    s = util.spec_from_file_location("t", "anjos-textos.py"); m = util.module_from_spec(s); s.loader.exec_module(m)
    ANJ = json.dumps([[a[0], a[0].lower(), a[1]] for a in m.ANJOS], ensure_ascii=False)
    ARC = json.dumps(sorted(f[:-5] for f in os.listdir(".") if f.startswith("arcano-") and f.endswith(".html")))
    NOMES = json.dumps(["O Louco","O Mago","A Sacerdotisa","A Imperatriz","O Imperador","O Hierofante","Os Enamorados","O Carro","A Força","O Eremita","A Roda da Fortuna","A Justiça","O Enforcado","A Morte","A Temperança","O Diabo","A Torre","A Estrela","A Lua","O Sol","O Julgamento","O Mundo"], ensure_ascii=False)
    corpo = f"""  <section class="heroi">
    <h1><span class="az">Horas iguais: o significado de cada hora espelho</span></h1>
    <p class="sub">Olhou para o relógio e viu 11:11, 21:12 ou 12:34? Cada hora tem um anjo que a rege, uma carta do tarot e um número. Descubra a mensagem da sua.</p>
  </section>
  {fig("horas-iguais-1.webp", "Relógio de bolso antigo, dourado e aberto, sobre veludo roxo, ao lado de uma pena branca e de uma vela acesa", eager=True)}
  <section class="cartao texto" id="que-hora"><h2>Que hora viu?</h2>
    <p style="text-align:center">Escreva a hora e veja logo o anjo, a carta e o número.</p>
    <div class="hi-tool"><label>A hora que viu<input type="time" id="hi-h" value="11:11"></label><button type="button" id="hi-b">Ver o significado</button></div>
    <div class="hi-res" id="hi-res" aria-live="polite"></div>
    <p class="hi-agora" id="hi-agora"></p></section>
  <section class="cartao texto"><h2>O que são as horas iguais</h2>
    <p>Chamam-se horas iguais, ou horas espelho, quando os minutos repetem a hora: 11:11, 14:14, 22:22. Nas horas invertidas os minutos são a hora lida ao contrário, como 12:21 ou 21:12. E há as horas em sequência, como 12:34 ou 23:45.</p>
    <p>Quem as vê muitas vezes costuma perguntar se é coincidência ou sinal. Aqui lemo-las como um convite para parar um momento e olhar para o que está a viver, com a ajuda de três chaves antigas: os anjos, o tarot e os números.</p>
    {fig("horas-iguais-2.webp", "Ilustração de um grande mostrador dourado rodeado por um anel de pequenos anjos de costas, num céu roxo com estrelas")}
  </section>
  <section class="cartao texto"><h2>Como lemos cada hora</h2>
    <p><b>O anjo regente.</b> Na tradição dos <a href="/anjo-da-guarda">72 anjos da Cabala</a>, o dia divide-se em 72 partes de 20 minutos, a começar à meia-noite. Cada anjo rege a sua parte, e a mensagem da hora é a mensagem desse anjo.</p>
    <p><b>A carta do tarot.</b> Somam-se os algarismos da hora e a soma dá um dos 22 <a href="/arcanos">arcanos maiores</a>. Às 12:34 a soma é 10, que é A Roda da Fortuna.</p>
    <p><b>O número.</b> A mesma soma, reduzida a um só algarismo (o 11 e o 22 ficam como estão), dá a vibração da hora na <a href="/numerologia">numerologia</a>.</p></section>
  <section class="cartao texto"><h2>Todas as horas, uma a uma</h2><p style="text-align:center">Toque na hora que viu para ler a mensagem completa.</p>{grupos()}</section>
  <section class="cartao texto"><h2>Quando a mesma hora não o larga</h2>
    {fig("horas-iguais-3.webp", "Mesa de cabeceira à noite com um despertador antigo de latão, um copo de água e uma ametista, à luz da Lua")}
    <p>Há pessoas que veem a mesma hora todos os dias durante semanas. Muitas vezes isso acontece num momento de mudança: uma relação, um trabalho, uma decisão adiada. Anote o que estava a pensar quando a viu. Com o tempo, o padrão costuma falar sozinho.</p>
    <p>Se quiser olhar para isso com mais calma, o Mestre Alberto pode ajudar numa consulta de tarot.</p>
    <div class="v-passos"><a href="/consulta-de-tarot">Marcar uma consulta</a><a class="sec" href="{e(wa('Olá Mestre Alberto, tenho visto horas iguais e gostava de falar consigo.'))}">Falar com o Mestre no WhatsApp</a></div></section>
  <section class="cartao texto"><h2>Perguntas frequentes sobre as horas iguais</h2>{"".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in HUB_FAQ)}</section>
  <section class="cartao" style="text-align:center"><h2>Para continuar</h2><div class="ligas"><a href="/anjo-da-guarda">👼 Anjo da guarda</a><a href="/numerologia">🔢 Numerologia</a><a href="/arcanos">🃏 Arcanos maiores</a><a href="/tarot-gratis">✨ Tarot grátis</a><a href="/tiragem-sim-ou-nao">❓ Sim ou não</a></div></section>
<script>
(function(){{var P={J},A={ANJ},AR={ARC},N={NOMES},PG={{}};P.forEach(function(p){{PG[p[0]]=p[1]}});
function soma(s){{return s.replace(/\\D/g,"").split("").reduce(function(a,b){{return a+Number(b)}},0)}}
function red(n,keep){{while(n>(keep?9:21)&&!(keep&&(n==11||n==22)))n=String(n).split("").reduce(function(a,b){{return a+Number(b)}},0);return n}}
function ler(hm){{var h=Number(hm.slice(0,2)),m=Number(hm.slice(3,5)),i=Math.floor((h*60+m)/20),a=A[i],s=soma(hm),k=red(s,false),n=red(s,true);
var ini=i*20,fim=ini+19,z=function(x){{return String(x).padStart(2,"0")}};return {{i:i,a:a,k:k,n:n,ini:z(Math.floor(ini/60))+":"+z(ini%60),fim:z(Math.floor(fim/60))+":"+z(fim%60)}}}}
var inp=document.getElementById("hi-h"),r=document.getElementById("hi-res");
function go(){{var hm=inp.value;if(!/^\\d\\d:\\d\\d$/.test(hm))return;var x=ler(hm);
var t="<p class=\\"grande\\">"+hm+"</p><p>Anjo regente: <a href=\\"/anjo/"+x.a[1]+"\\"><b>"+x.a[0]+"</b></a> ("+x.ini+" a "+x.fim+"), o anjo de <b>"+x.a[2].toLowerCase()+"</b>.</p><p>Carta: <a href=\\"/"+AR[x.k]+"\\"><b>"+N[x.k]+"</b></a> · Número: <a href=\\"/numerologia\\"><b>"+x.n+"</b></a></p>";
t+=PG[hm]?"<p><a href=\\"/horas-iguais/"+PG[hm]+"\\"><b>Ler a mensagem completa de "+hm+" →</b></a></p>":"<p>Esta hora não é igual nem invertida, mas o anjo e a carta valem na mesma. <a href=\\"/anjo/"+x.a[1]+"\\">Ler a mensagem de "+x.a[0]+" →</a></p>";
r.innerHTML=t;r.classList.add("on");try{{(window.dataLayer=window.dataLayer||[]).push({{event:"horas_iguais_ver"}})}}catch(e){{}}}}
document.getElementById("hi-b").addEventListener("click",go);inp.addEventListener("change",go);
function agora(){{var d=new Date(),hm=String(d.getHours()).padStart(2,"0")+":"+String(d.getMinutes()).padStart(2,"0"),x=ler(hm);
document.getElementById("hi-agora").innerHTML="Agora são "+hm+": rege o anjo <a href=\\"/anjo/"+x.a[1]+"\\"><b>"+x.a[0]+"</b></a> até às "+x.fim+".";}}
agora();setInterval(agora,30000);}})();
</script>
"""
    return cam, pagina(cam, tit, des, "horas-iguais-1.webp", corpo, ld_de(cam, tit, des, "horas-iguais-1.webp", HUB_FAQ, [("Início", "/"), ("Horas iguais", "/horas-iguais")]))


def main():
    os.makedirs("horas-iguais", exist_ok=True)
    feitas = []
    cam, h = hub(); open("horas-iguais.html", "w", encoding="utf-8").write(h); feitas.append(cam)
    for f in F:
        if f["hora"] not in T: print("sem texto:", f["hora"]); continue
        cam, h = hora_pagina(f); open(cam[1:] + ".html", "w", encoding="utf-8").write(h); feitas.append(cam)
    print(len(feitas), "páginas")


if __name__ == "__main__":
    main()
