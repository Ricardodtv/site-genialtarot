#!/home/ricardo/.venv-astro/bin/python
# -*- coding: utf-8 -*-
"""lua-cabelo.py — 09/12/2026, pedido dele («segue para o 6», oportunidade n.º 6 do relatório
«🔎 Pesquisas reais e oportunidades — site + canal (09-12-2026)»).

Medido: «lua de hoje cortar cabelo / é boa para cortar cabelo / dá para cortar o cabelo» = 15 sugestões nas 4 fontes do
autocomplete (Google e YouTube, BR e PT); «calendário lunar». O site tem /lua (calendário) e /lua-em-<signo>, mas nada
sobre o cabelo.

Faz UMA página fixa, /lua-para-cortar-o-cabelo (travão ao SEO: não nasce uma por dia):
  - «Hoje»: o JavaScript escolhe o dia de hoje numa tabela embutida (fase e signo da Lua ao meio-dia de Lisboa,
    calculados aqui) e diz se é bom dia para cortar e qual o próximo dia de Lua Crescente;
  - o calendário de dez/2026 a dez/2027: as quatro fases com o dia e a hora em Portugal e em Brasília;
  - a tradição de cada fase (dita como tradição popular, sem promessas).
Fases como nos calendários de Portugal e do Brasil: cada fase começa no instante da Lua Nova, Quarto Crescente, Cheia,
Quarto Minguante (elongação Lua−Sol 0°, 90°, 180°, 270°). Swiss Ephemeris, zodíaco tropical.
Põe um cartão em /lua e /ceu-de-hoje (marcadores <!-- lua-cabelo -->). Idempotente.
    ~/.venv-astro/bin/python lua-cabelo.py"""
import os, re, json, html, datetime
from zoneinfo import ZoneInfo
import swisseph as swe
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
if os.path.isdir("/home/ricardo/.efemerides-swisseph"): swe.set_ephe_path("/home/ricardo/.efemerides-swisseph")
E = lambda x: html.escape(str(x), quote=True)
SITE = "https://genialtarot.com"; SLUG = "lua-para-cortar-o-cabelo"; URL = f"{SITE}/{SLUG}"
UTC = datetime.timezone.utc; LX, BR = ZoneInfo("Europe/Lisbon"), ZoneInfo("America/Sao_Paulo")
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
SIGNOS = ["Carneiro", "Touro", "Gémeos", "Caranguejo", "Leão", "Virgem", "Balança", "Escorpião", "Sagitário", "Capricórnio", "Aquário", "Peixes"]
SLUGS = ["carneiro", "touro", "gemeos", "caranguejo", "leao", "virgem", "balanca", "escorpiao", "sagitario", "capricornio", "aquario", "peixes"]
FASES = [("Lua Nova", "🌑"), ("Lua Crescente", "🌓"), ("Lua Cheia", "🌕"), ("Lua Minguante", "🌗")]
TRAD = [  # o que a tradição popular diz de cada fase para o cabelo
    ("deixar o cabelo descansar", "Na tradição, a Lua Nova é tempo de recolhimento: em vez de cortar, é altura de hidratar, fazer máscaras e cuidar do couro cabeludo."),
    ("cortar para crescer mais depressa", "É a fase preferida de quem quer o cabelo comprido: a tradição diz que o corte feito com a Lua a crescer faz o cabelo crescer mais depressa."),
    ("cortar para ganhar volume e força", "Na Lua Cheia, diz a tradição, o corte dá volume e brilho e deixa os fios mais fortes. Boa altura também para tratamentos de nutrição."),
    ("cortar para o corte durar mais", "Com a Lua a minguar, a tradição diz que o cabelo cresce mais devagar: é a fase para quem quer manter o corte por mais tempo, e para tratar a queda e as pontas espigadas."),
]

def jd(t):
    u = t.astimezone(UTC); return swe.julday(u.year, u.month, u.day, u.hour + u.minute / 60 + u.second / 3600)
def lon(t, corpo): return swe.calc_ut(jd(t), corpo)[0][0] % 360
def elong(t): return (lon(t, swe.MOON) - lon(t, swe.SUN)) % 360

def instantes(ini, fim):
    """[(fase 0..3, datetime UTC)] — o momento exato em que a elongação passa 0/90/180/270."""
    out, t, passo = [], ini, datetime.timedelta(hours=6)
    while t < fim:
        u = t + passo; a, b = elong(t), elong(u)
        q = int(a // 90); alvo = ((q + 1) % 4) * 90
        dif = lambda x: (elong(x) - alvo + 180) % 360 - 180
        if (int(b // 90)) != q:
            lo, hi = t, u
            for _ in range(40):
                m = lo + (hi - lo) / 2
                if dif(m) < 0: lo = m
                else: hi = m
            out.append(((q + 1) % 4, hi))
        t = u
    return out

INI = datetime.datetime(2026, 11, 20, tzinfo=UTC); FIM = datetime.datetime(2028, 1, 10, tzinfo=UTC)
INST = instantes(INI, FIM)
def fase_em(t):
    f = None
    for k, x in INST:
        if x <= t: f = k
        else: break
    return f
# a tabela por dia (meio-dia de Lisboa) para o «hoje» do navegador: "AAAA-MM-DD": [fase, signo]
DIAS = {}
d = datetime.date(2026, 12, 1)
while d <= datetime.date(2027, 12, 31):
    t = datetime.datetime(d.year, d.month, d.day, 12, tzinfo=LX)
    DIAS[d.isoformat()] = [fase_em(t), int(lon(t, swe.MOON) // 30)]
    d += datetime.timedelta(days=1)

def hora(t, tz):
    x = (t + datetime.timedelta(seconds=30)).astimezone(tz); return f"{x.day} de {MESES[x.month - 1]} às {x.hour}h{x.minute:02d}"
def curto(t, tz):
    x = (t + datetime.timedelta(seconds=30)).astimezone(tz); return f"{x.day}/{x.month:02d} {x.hour}h{x.minute:02d}"

# calendário por mês
meses = []
for ano, mes in [(2026, 12)] + [(2027, m) for m in range(1, 13)]:
    linhas = []
    for k, t in INST:
        tl = t.astimezone(LX)
        if (tl.year, tl.month) == (ano, mes):
            linhas.append(f'<tr><td>{FASES[k][1]} {FASES[k][0]}</td><td>{curto(t, LX)}</td><td>{curto(t, BR)}</td><td>{TRAD[k][0].capitalize()}</td></tr>')
    meses.append((ano, mes, "".join(linhas)))
CAL = "".join(
    f'<h3>{MESES[m - 1].capitalize()} de {a}</h3><div style="overflow-x:auto"><table class="q-tab"><thead><tr><th>Fase</th><th>Portugal</th><th>Brasil (Brasília)</th><th>Para o cabelo</th></tr></thead><tbody>{l}</tbody></table></div>'
    for a, m, l in meses)

# próximas Luas Crescentes de 2027 (para o texto e para as perguntas)
cres27 = [t for k, t in INST if k == 1 and t.astimezone(LX).year == 2027]
tit = "Lua de hoje: é bom dia para cortar o cabelo? Calendário 2027"
desc = "Veja a fase e o signo da Lua de hoje e se é bom dia para cortar o cabelo. Calendário lunar do cabelo até dezembro de 2027, com as horas de Portugal e do Brasil."
faq = [
    ("Qual é a melhor Lua para cortar o cabelo?",
     "Depende do que quer. Para crescer mais depressa, a tradição aconselha a Lua Crescente; para ganhar volume e força, a Lua Cheia; para o corte durar mais tempo, a Lua Minguante. Na Lua Nova, o costume é deixar o cabelo descansar e tratar dele."),
    ("Hoje é bom dia para cortar o cabelo?",
     "O quadro no topo desta página mostra a fase e o signo da Lua de hoje e o que a tradição diz para o cabelo. Muda sozinho todos os dias."),
    ("Quando é a próxima Lua Crescente em 2027?",
     "Em 2027 a Lua Crescente começa nestes dias (hora de Portugal): " + ", ".join(f"{x.astimezone(LX).day} de {MESES[x.astimezone(LX).month - 1]}" for x in cres27) + "."),
    ("A fase da Lua é a mesma em Portugal e no Brasil?",
     "Sim, a Lua muda de fase no mesmo instante para todo o mundo. O que muda é a hora do relógio: no Brasil (Brasília) é três horas mais cedo do que em Portugal no inverno, e quatro no verão português. Por isso, perto da meia-noite, a mudança pode cair num dia diferente."),
    ("Cortar o cabelo na Lua certa funciona mesmo?",
     "É uma tradição muito antiga, passada de geração em geração, e não um facto comprovado pela ciência. Muitas pessoas gostam de a seguir como um ritual de cuidado consigo próprias. O mais importante continua a ser um bom corte e um cabelo bem tratado."),
]
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "Article", "headline": tit, "description": desc, "image": f"{SITE}/lua-cheia.webp", "inLanguage": "pt",
     "author": {"@type": "Person", "name": "Mestre Alberto", "url": SITE + "/sobre"},
     "publisher": {"@type": "Organization", "name": "Genial Tarot", "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + "/og-image.jpg"}},
     "mainEntityOfPage": URL},
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Calendário Lunar", "item": SITE + "/lua"},
        {"@type": "ListItem", "position": 3, "name": "Lua para cortar o cabelo", "item": URL}]},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]}]}

modelo = open("cuspide-dos-signos.html", encoding="utf-8").read()
cab = modelo[:modelo.index("</header>") + len("</header>")]
rod = modelo[modelo.index("<footer"):]
cab = re.sub(r"<title>.*?</title>", f"<title>{E(tit)}</title>", cab, count=1, flags=re.S)
for attr, val in (('name="description"', desc), ('property="og:title"', tit), ('property="og:description"', desc),
                  ('name="twitter:title"', tit), ('name="twitter:description"', desc), ('property="og:url"', URL),
                  ('property="og:image"', f"{SITE}/lua-cheia-og.jpg")):
    cab = re.sub(r'(<meta\s+' + attr + r'\s+content=")[^"]*(")', lambda mm: mm.group(1) + E(val) + mm.group(2), cab, count=1)
cab = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda mm: mm.group(1) + URL + mm.group(2), cab, count=1)
cab = re.sub(r'<meta property="og:image:(?:alt|width|height)"[^>]*>\n?', "", cab)
cab = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>\n?', "", cab, flags=re.S)
EST = """<style>
.hoje-lua{text-align:center;max-width:40rem;margin:.8rem auto 0;padding:1rem 1.2rem;border-radius:1.2rem;border:1px solid var(--ouro);background:oklch(0.24 0.08 280 / .6)}
.hoje-lua .ico{font-size:3rem;line-height:1} .hoje-lua b{color:var(--ouro)} .hoje-lua .veredito{font-size:1.2rem;margin:.4rem 0}
.fases4{display:grid;grid-template-columns:repeat(auto-fit,minmax(14rem,1fr));gap:.8rem}
.fases4 div{border:1px solid var(--borda);border-radius:1rem;padding:.8rem 1rem;background:oklch(0.22 0.07 290 / .55)}
.fases4 h3{margin:.1rem 0 .3rem}
</style>"""
cab = cab.replace("</head>", '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False) + "\n</script>\n" + EST + "\n</head>", 1)

JS = """<script id="lua-cabelo-js">(function(){
var D=%s,F=%s,T=%s,S=%s,SL=%s,M=%s;
var n=new Date(),iso=n.getFullYear()+'-'+('0'+(n.getMonth()+1)).slice(-2)+'-'+('0'+n.getDate()).slice(-2),x=D[iso],e=document.getElementById('hoje-lua');
if(!x||!e)return;var f=x[0],s=x[1],prox='';
if(f!==1&&f!==2){var d=new Date(n);for(var i=1;i<40;i++){d.setDate(d.getDate()+1);var k=d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2);if(D[k]&&D[k][0]===1){prox='<p>Para o cabelo crescer mais depressa, a próxima Lua Crescente começa a <b>'+d.getDate()+' de '+M[d.getMonth()]+'</b>.</p>';break}}}
e.innerHTML='<div class="ico">'+F[f][1]+'</div><p>Hoje, '+n.getDate()+' de '+M[n.getMonth()]+': <b>'+F[f][0]+'</b>, com a Lua em <a href="/lua-em-'+SL[s]+'">'+S[s]+'</a>.</p><p class="veredito">'+(f===0?'Na tradição, hoje é dia de <b>deixar o cabelo descansar</b> e tratar dele.':'Na tradição, hoje é bom dia para <b>'+T[f]+'</b>.')+'</p>'+prox;
})();</script>""" % (json.dumps(DIAS, separators=(",", ":")), json.dumps(FASES, ensure_ascii=False), json.dumps([t[0] for t in TRAD], ensure_ascii=False),
       json.dumps(SIGNOS, ensure_ascii=False), json.dumps(SLUGS), json.dumps(MESES, ensure_ascii=False))

hoje = datetime.datetime.now(LX); fh = fase_em(hoje.astimezone(UTC)) if datetime.date(2026, 12, 1) <= hoje.date() <= datetime.date(2027, 12, 31) else None
reserva = "Veja no calendário em baixo a fase da Lua de cada dia e o que a tradição diz para o cabelo."
corpo = f"""
  <section class="heroi">
    <h1><span class="az">Lua de hoje: é bom dia para cortar o cabelo?</span></h1>
    <p class="sub">A fase e o signo da Lua de hoje, o que a tradição diz para o cabelo e o calendário lunar até dezembro de 2027.</p>
    <div class="hoje-lua" id="hoje-lua"><p>{E(reserva)}</p></div>
  </section>
  <section class="cartao texto"><h2>O que cada fase da Lua faz ao cabelo, segundo a tradição</h2><div class="fases4">{"".join(f'<div><h3>{FASES[k][1]} {FASES[k][0]}</h3><p><b>{E(TRAD[k][0].capitalize())}.</b> {E(TRAD[k][1])}</p></div>' for k in (1, 2, 3, 0))}</div>
    <p>Cada fase começa no momento exato da Lua Nova, do Quarto Crescente, da Lua Cheia e do Quarto Minguante, e dura cerca de uma semana. É assim que contam os calendários de Portugal e do Brasil.</p></section>
  <section class="cartao texto"><h2>Calendário lunar do cabelo: dezembro de 2026 a dezembro de 2027</h2><p>O dia e a hora em que começa cada fase, em Portugal e no Brasil (hora de Brasília). Calculado com a Swiss Ephemeris.</p>{CAL}</section>
  <section class="cartao texto"><h2>E o signo da Lua?</h2><p>A Lua muda de signo a cada dois ou três dias. Há quem também olhe para isso ao marcar o cabeleireiro: o quadro do topo diz em que signo está a Lua hoje, e cada signo tem a sua página com o que essa Lua traz ao dia. O calendário completo, com a Lua em cada signo, está no <a href="/lua">Calendário Lunar</a>.</p></section>
  <section class="cartao texto"><h2>Perguntas frequentes</h2>{"".join(f"<h3>{E(q)}</h3><p>{E(r)}</p>" for q, r in faq)}</section>
  <section class="cartao" style="text-align:center"><h2>Para continuar</h2><div class="ligas"><a href="/lua">🌙 Calendário Lunar</a><a href="/lua-cheia">🌕 Próximas Luas Cheias</a><a href="/lua-nova">🌑 Lua Nova</a><a href="/ceu-de-hoje">✨ O Céu de Hoje</a><a href="/horoscopo">🔮 Horóscopo de hoje</a></div></section>
"""
rod = rod.replace("</body>", JS + "\n</body>", 1)
open(f"{SLUG}.html", "w", encoding="utf-8").write(cab + corpo + rod)

CART = ('<!-- lua-cabelo -->\n<section class="cartao" style="text-align:center;max-width:760px;margin:1.5rem auto"><h2>✂️ Lua para cortar o cabelo</h2>'
        '<div class="ligas"><a href="/lua-para-cortar-o-cabelo">Hoje é bom dia para cortar o cabelo? E o calendário de 2027</a></div></section>\n<!-- /lua-cabelo -->\n')
for f in ("lua.html", "ceu-de-hoje.html"):
    t = open(f, encoding="utf-8").read(); a = t
    t = re.sub(r"<!-- lua-cabelo -->.*?<!-- /lua-cabelo -->\n?", "", t, flags=re.S)
    i = t.find('<section class="faq-genial"')
    if i < 0: i = t.rfind("<footer")
    if i > 0: t = t[:i] + CART + t[i:]
    if t != a: open(f, "w", encoding="utf-8").write(t)
print("lua-cabelo:", len(INST), "fases,", len(DIAS), "dias")
