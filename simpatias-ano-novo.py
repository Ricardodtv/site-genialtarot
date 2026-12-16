#!/home/ricardo/.venv-astro/bin/python
# -*- coding: utf-8 -*-
"""simpatias-ano-novo.py — 09/12/2026, pedido dele («mede os 5 e começa pelos rituais da virada»), ideia tirada do
programa de uma feira esotérica de São Paulo (12–13/12), sem falar da feira.

Medido a 09/12 (autocomplete Google/YouTube, BR e PT): 133 sugestões distintas à volta da virada do ano — «simpatia de
ano novo para atrair amor / dinheiro / emprego», «simpatia da uva / da romã / com louro / com lentilha», «12 uvas passas»,
«cor da roupa ano novo 2027 / signo / numerologia», «banho de ervas ano novo», «ritual de ano novo». O site não tinha nada.

Uma página FIXA, /simpatias-de-ano-novo, com as simpatias da tradição do Brasil e de Portugal (ditas como tradição, sem
promessas), a cor da roupa ligada à /cor-do-ano-2027, o banho de ervas, e a Lua da passagem de ano CALCULADA (Swiss
Ephemeris) em Lisboa e em Brasília. Cartões em /rituais e /cor-do-ano-2027 (marcadores <!-- simpatias-ano-novo -->).
Idempotente. Corre no fim do gerar-signos.py.
    ~/.venv-astro/bin/python simpatias-ano-novo.py"""
import os, re, json, html, math, datetime
from zoneinfo import ZoneInfo
import swisseph as swe
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
if os.path.isdir("/home/ricardo/.efemerides-swisseph"): swe.set_ephe_path("/home/ricardo/.efemerides-swisseph")
E = lambda x: html.escape(str(x), quote=True)
SITE = "https://genialtarot.com"; SLUG = "simpatias-de-ano-novo"; URL = f"{SITE}/{SLUG}"
SIG = ["Carneiro (Áries)", "Touro", "Gémeos (Gêmeos)", "Caranguejo (Câncer)", "Leão", "Virgem", "Balança (Libra)", "Escorpião", "Sagitário", "Capricórnio", "Aquário", "Peixes"]
SLG = ["carneiro", "touro", "gemeos", "caranguejo", "leao", "virgem", "balanca", "escorpiao", "sagitario", "capricornio", "aquario", "peixes"]
FASE = ["Lua Nova", "Lua Crescente", "Lua Cheia", "Lua Minguante"]
# 09/12/2026 (ele: «todos os anos se renovam para os anos seguintes»): o ano-alvo é a PRÓXIMA virada. Até ao Dia de Reis
# (6 de janeiro) a página fica com a virada que acabou de passar; a partir de 7 de janeiro passa para a seguinte.
# O endereço é sempre o mesmo (/simpatias-de-ano-novo); o timer simpatias-ano-novo (7 de janeiro) refaz e publica.
_hoje = datetime.datetime.now(ZoneInfo("Europe/Lisbon")).date()
ANO = _hoje.year if (_hoje.month, _hoje.day) <= (1, 6) else _hoje.year + 1
import sys
if "--ano" in sys.argv: ANO = int(sys.argv[sys.argv.index("--ano") + 1])   # só para ensaiar
# Regente do ano: ordem caldaica, como na /cor-do-ano-2027 (2024 Saturno, 2025 Júpiter, 2026 Marte, 2027 Sol…).
# Cor só onde a página da cor do ano a dá (fontes citadas lá); nos outros anos diz-se o regente, sem inventar cor.
_ORD = ["Saturno", "Júpiter", "Marte", "Sol", "Vénus", "Mercúrio", "Lua"]
REG = _ORD[(ANO - 2024) % 7]
COR_REG = {"Marte": "vermelho", "Sol": "dourado ou amarelo", "Lua": "prata"}.get(REG)
def _equinocio(ano):
    """instante em que o Sol passa 0° (entra em Carneiro), por bissecção entre 18 e 23 de março"""
    f = lambda t: (swe.calc_ut(swe.julday(t.year, t.month, t.day, t.hour + t.minute / 60 + t.second / 3600), swe.SUN)[0][0] + 180) % 360 - 180
    a, b = datetime.datetime(ano, 3, 18, tzinfo=datetime.timezone.utc), datetime.datetime(ano, 3, 23, tzinfo=datetime.timezone.utc)
    for _ in range(40):
        m = a + (b - a) / 2
        if f(m) < 0: a = m
        else: b = m
    return b
EQ = _equinocio(ANO)
DE_REG = {"Sol": "do Sol", "Lua": "da Lua"}.get(REG, f"de {REG}"); O_REG = {"Sol": "o Sol", "Lua": "a Lua"}.get(REG, REG)   # 16/12: «o ano do Sol», não «de Sol»
COR_PAG = f"cor-do-ano-{ANO}" if os.path.exists(f"cor-do-ano-{ANO}.html") else "cor-do-ano-2027"
def _lig(base, txt):   # liga à página do ano se existir; senão à mais recente que houver
    for a in (ANO, ANO - 1, 2027):
        if os.path.exists(f"{base}-{a}.html"): return f'<a href="/{base}-{a}">{txt} {a}</a>'
    return txt

def lua(tz):
    t = datetime.datetime(ANO, 1, 1, 0, 0, tzinfo=ZoneInfo(tz)).astimezone(datetime.timezone.utc)
    jd = swe.julday(t.year, t.month, t.day, t.hour + t.minute / 60)
    m = swe.calc_ut(jd, swe.MOON)[0][0] % 360; s = swe.calc_ut(jd, swe.SUN)[0][0] % 360; e = (m - s) % 360
    return int(m // 30), int(e // 90), round((1 - math.cos(math.radians(e))) / 2 * 100)
LX, BR = lua("Europe/Lisbon"), lua("America/Sao_Paulo")
mesma = LX[:2] == BR[:2]
TRAD_FASE = {0: "um começo em silêncio: boa altura para escrever as intenções e guardá-las",
             1: "o que se planta agora cresce: boa altura para pedir e começar",
             2: "a Lua mais forte do mês: boa altura para agradecer e celebrar",
             3: "a altura de deixar ir: largar o que pesa, limpar a casa e fazer as pazes com o ano que acaba"}
TRAD_SIG = {  # o signo da Lua na virada: o pedido que combina com ele (tradição astrológica dos signos)
 0: "Carneiro é o signo da coragem e dos começos. Um bom pedido para esta virada é força para arrancar com o que ficou adiado.",
 1: "Touro é o signo da estabilidade e do conforto. Um bom pedido para esta virada é segurança no dinheiro e paz em casa.",
 2: "Gémeos é o signo da palavra e dos contactos. Um bom pedido para esta virada é boas notícias, estudos e conversas que se resolvem.",
 3: "Caranguejo é o signo da casa e da família. Um bom pedido para esta virada é união na família e um lar tranquilo.",
 4: "Leão é o signo do coração e da alegria. Um bom pedido para esta virada é confiança em si e reconhecimento pelo que faz.",
 5: "Virgem é o signo do cuidado e da ordem. Um bom pedido para esta virada é organização, rotina saudável e trabalho bem feito.",
 6: "Balança é o signo das relações e do equilíbrio. Um bom pedido para esta virada é paz em casa, entendimento a dois e justiça nos assuntos pendentes.",
 7: "Escorpião é o signo da transformação. Um bom pedido para esta virada é largar mágoas antigas e renascer por dentro.",
 8: "Sagitário é o signo da fé e dos horizontes. Um bom pedido para esta virada é viagens, estudos e esperança no futuro.",
 9: "Capricórnio é o signo do esforço e das metas. Um bom pedido para esta virada é trabalho estável e objetivos cumpridos.",
 10: "Aquário é o signo das amizades e das ideias novas. Um bom pedido para esta virada é bons amigos e liberdade para mudar.",
 11: "Peixes é o signo da fé e da intuição. Um bom pedido para esta virada é proteção espiritual e paz de espírito."}
lua_txt = (f"Na meia-noite de 31 de dezembro de {ANO - 1} para 1 de janeiro de {ANO}, a Lua está em <b>{FASE[LX[1]]}</b>, no signo de "
           f"<a href=\"/lua-em-{SLG[LX[0]]}\">{E(SIG[LX[0]])}</a>, com {LX[2]} % do disco iluminado"
           + (", tanto em Portugal como no Brasil." if mesma else f" em Portugal; no Brasil, à meia-noite de Brasília, está em {FASE[BR[1]]} em {E(SIG[BR[0]])}.")
           + f" Na tradição lunar, é {TRAD_FASE[LX[1]]}. " + E(TRAD_SIG.get(LX[0], "")))

tit = f"Simpatias de Ano Novo e cor do réveillon {ANO}: qual usar"   # 16/12/2026 (ele): os brasileiros pesquisam «cor do réveillon»
desc = f"Simpatias de Ano Novo do Brasil e de Portugal para o dinheiro, o amor e o trabalho, a cor do réveillon {ANO} para cada desejo, uvas, romã, lentilha, louro e banho de ervas."
SIMP = [
 ("🍇 As 12 uvas (ou passas)", "dinheiro e um ano inteiro de sorte",
  "À meia-noite, come-se uma uva por cada badalada, doze ao todo, uma por cada mês do ano. Em Portugal são as passas; no Brasil, as uvas frescas. Por cada uma, pense num desejo para o mês. Há quem guarde as sementes num papel, dentro da carteira, até ao fim do ano."),
 ("🍎 A romã", "dinheiro e fartura",
  "Na virada, ou no Dia de Reis (6 de janeiro), come-se uma romã e guardam-se três sementes. Embrulhe-as num papel e ponha-as na carteira, a pedir que o dinheiro não falte. No ano seguinte, as sementes velhas vão para a terra de um vaso ou do jardim."),
 ("🍲 A lentilha", "fartura na mesa",
  "Comer lentilhas no primeiro jantar ou almoço do ano é uma tradição que veio da Itália: o grão, redondo como uma moeda, lembra dinheiro e fartura. Basta uma colher, com a intenção de não faltar comida nem trabalho em casa."),
 ("🌿 A folha de louro", "dinheiro e vitória",
  "Na noite da passagem de ano, guarde uma folha de louro seca na carteira, junto de uma nota. Na tradição, o louro é a planta da vitória e da prosperidade. Troque a folha no ano seguinte."),
 ("💶 A nota no sapato", "dinheiro (tradição portuguesa)",
  "Em Portugal há quem entre no ano com uma nota ou uma moeda dentro do sapato ou no bolso, para o dinheiro nunca faltar. A mesma intenção está na moeda guardada na mão à meia-noite."),
 ("🪑 Subir à cadeira e o pé direito", "começar bem (tradição portuguesa)",
  "À meia-noite, sobe-se a uma cadeira e desce-se com o pé direito, para entrar no ano «com o pé direito». Há quem suba com uma nota na mão, a pedir subida na vida."),
 ("🌊 As sete ondas", "pedidos a Iemanjá (tradição brasileira)",
  "Quem passa a virada na praia salta sete ondas, uma por cada pedido, de costas para o mar não se virar. A tradição vem da devoção a Iemanjá, rainha do mar, a quem também se levam flores brancas."),
 ("❤️ Para o amor", "atrair ou fortalecer o amor",
  "Na véspera, escreva num papel as qualidades do amor que quer viver, ou o que quer fortalecer na relação. Dobre-o, guarde-o com uma rosa ou pétalas de rosa vermelha e leia-o de novo no Dia de Reis. Com amor não se força ninguém: o pedido é para si e para o que pode viver."),
 ("💼 Para o trabalho", "emprego e boas portas",
  "Ponha uma chave nova num prato com grãos de arroz e uma folha de louro, na noite da passagem de ano, a pedir que se abram portas. No primeiro dia útil do ano, leve a chave consigo."),
]
CORES = [("Branco", "paz, limpeza e um recomeço tranquilo"), ("Amarelo e dourado", "dinheiro e prosperidade"),
         ("Vermelho", "paixão e energia"), ("Rosa", "amor e carinho"), ("Verde", "esperança, equilíbrio e trabalho"),
         ("Azul", "calma, harmonia e proteção"), ("Lilás e roxo", "espiritualidade e intuição"), ("Laranja", "ânimo e criatividade")]
ERVAS = [("Arruda", "proteção e limpeza"), ("Alecrim", "alegria e clareza"), ("Louro", "prosperidade e vitória"),
         ("Manjericão", "harmonia em casa"), ("Pétalas de rosa branca", "paz"), ("Pétalas de rosa vermelha", "amor"), ("Canela em pau", "dinheiro e calor")]
faq = [
 ("Quais são as simpatias de Ano Novo mais feitas?", "As mais conhecidas são as 12 uvas (ou passas) à meia-noite, as sementes de romã na carteira, a lentilha na primeira refeição do ano, a folha de louro na carteira, a roupa da cor do desejo e, no Brasil, saltar sete ondas. Em Portugal, sobe-se a uma cadeira e desce-se com o pé direito."),
 ("Quantas uvas se comem na passagem de ano?", "Doze, uma por cada badalada da meia-noite e por cada mês do ano. Por cada uva pensa-se num desejo para esse mês."),
 (f"Que cor de roupa usar no Ano Novo de {ANO}?", "O branco é o clássico da paz. Para o dinheiro, amarelo ou dourado; para o amor, rosa ou vermelho. "
  + (f"Na astrologia, o regente de {ANO} é {O_REG}, e a cor {DE_REG} é {COR_REG}." if COR_REG else f"Na astrologia, o regente de {ANO} é {O_REG}.")),
 (f"Qual é a cor do réveillon {ANO}?", "Não há uma cor única: cada pessoa veste a do seu desejo. " + (f"Quem segue a astrologia escolhe {COR_REG}, a cor {DE_REG}, regente de {ANO}. " if COR_REG else f"Na astrologia, o regente de {ANO} é {O_REG}. ") + "Na dúvida, o branco serve a todos, com um pormenor da cor do que quer atrair."),
 ("As simpatias de Ano Novo funcionam?", "São tradições antigas, passadas de família em família. A força está na intenção e no gesto de começar o ano a cuidar do que deseja. Não substituem o trabalho de cada dia nem ajuda médica, jurídica ou financeira."),
 (f"Em que fase está a Lua na passagem de ano de {ANO}?", (f"Em {FASE[LX[1]]}, no signo de {SIG[LX[0]]}, em Portugal e no Brasil." if mesma else
  f"Em Portugal, em {FASE[LX[1]]} no signo de {SIG[LX[0]]}; no Brasil, em {FASE[BR[1]]} no signo de {SIG[BR[0]]}.") + f" Na tradição lunar, é {TRAD_FASE[LX[1]]}."),
]
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "Article", "headline": tit, "description": desc, "image": f"{SITE}/og-image.jpg", "inLanguage": "pt",
     "author": {"@type": "Person", "name": "Mestre Alberto", "url": SITE + "/sobre"},
     "publisher": {"@type": "Organization", "name": "Genial Tarot", "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + "/og-image.jpg"}},
     "mainEntityOfPage": URL},
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Rituais", "item": SITE + "/rituais"},
        {"@type": "ListItem", "position": 3, "name": "Simpatias de Ano Novo", "item": URL}]},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]}]}

modelo = open("cuspide-dos-signos.html", encoding="utf-8").read()
cab = modelo[:modelo.index("</header>") + len("</header>")]
rod = modelo[modelo.index("<footer"):]
cab = re.sub(r"<title>.*?</title>", f"<title>{E(tit)}</title>", cab, count=1, flags=re.S)
for attr, val in (('name="description"', desc), ('property="og:title"', tit), ('property="og:description"', desc),
                  ('name="twitter:title"', tit), ('name="twitter:description"', desc), ('property="og:url"', URL), ('property="og:image"', f"{SITE}/og-image.jpg")):
    cab = re.sub(r'(<meta\s+' + attr + r'\s+content=")[^"]*(")', lambda mm: mm.group(1) + E(val) + mm.group(2), cab, count=1)
cab = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda mm: mm.group(1) + URL + mm.group(2), cab, count=1)
cab = re.sub(r'<meta property="og:image:(?:alt|width|height)"[^>]*>\n?', "", cab)
cab = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>\n?', "", cab, flags=re.S)
EST = """<style>
.simp{display:grid;grid-template-columns:repeat(auto-fit,minmax(16rem,1fr));gap:.8rem}
.simp div{border:1px solid var(--borda);border-radius:1rem;padding:.8rem 1rem;background:oklch(0.22 0.07 290 / .55)}
.simp h3{margin:.1rem 0 .2rem} .simp .para{color:var(--ouro);font-size:.9rem;margin:0 0 .4rem}
.lua-virada{border:1px solid var(--ouro);border-radius:1.2rem;padding:1rem 1.2rem;background:oklch(0.24 0.08 280 / .6)}
</style>"""
cab = cab.replace("</head>", '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False) + "\n</script>\n" + EST + "\n</head>", 1)
corpo = f"""
  <section class="heroi">
    <h1><span class="az">Simpatias de Ano Novo para {ANO}</span></h1>
    <p class="sub">As simpatias da passagem de ano mais feitas no Brasil e em Portugal, para o dinheiro, o amor e o trabalho, a cor da roupa e o banho de ervas.</p>
  </section>
  <section class="cartao texto"><h2>🌙 A Lua da passagem de ano</h2><div class="lua-virada"><p>{lua_txt}</p></div>
    <p>A meia-noite chega primeiro a Portugal: quando em Lisboa já é 1 de janeiro, no Brasil (hora de Brasília) ainda são 21 horas de 31 de dezembro. Faça as simpatias à sua meia-noite, onde estiver.</p></section>
  <section class="cartao texto"><h2>As simpatias, uma a uma</h2><div class="simp">{"".join(f'<div><h3>{E(a)}</h3><p class="para">Para: {E(b)}</p><p>{E(c)}</p></div>' for a, b, c in SIMP)}</div></section>
  <section class="cartao texto"><h2 id="cor-do-reveillon">Cor do réveillon {ANO}: que cor de roupa usar no Ano Novo</h2><p><b>Branco para a paz, amarelo ou dourado para o dinheiro, rosa ou vermelho para o amor e verde para o trabalho.</b> É esta a tradição da cor do réveillon, como se diz no Brasil, ou da passagem de ano, como se diz em Portugal. É a simpatia mais simples de todas: veste-se a cor do desejo para o ano que chega.</p>
    <ul>{"".join(f"<li><b>{E(c)}</b>: {E(s)}.</li>" for c, s in CORES)}</ul>
    <h3>Como juntar duas cores no réveillon</h3><p>Se tem mais do que um desejo, não precisa de escolher. Vista de branco e leve a segunda cor num pormenor: uma fita, um lenço, um colar ou a roupa interior. Branco com dourado pede um ano calmo e com dinheiro. Branco com rosa pede paz no amor. Se a roupa for toda de uma cor, como o verde, um toque de branco mantém o pedido de paz.</p>
    <h3>E a cor da roupa interior?</h3><p>No Brasil e em Portugal, muita gente guarda a cor do desejo para a calcinha, a cueca ou as meias. Vermelho ou rosa para o amor, amarelo para o dinheiro, branco para a paz. Em Portugal, a tradição mais conhecida é a da roupa interior azul, para dar sorte. Há quem só a use se for nova.</p>
    <p>Na astrologia, {ANO} é o ano {DE_REG}{f", e a cor {DE_REG} é o <b>{COR_REG}</b>" if COR_REG else ""}. O regente só muda no equinócio de março ({EQ.astimezone(ZoneInfo("Europe/Lisbon")).day} de março de {ANO}), como se explica na página da <a href="/{COR_PAG}">cor do ano</a>{", mas muita gente já entra no ano vestida dessa cor" if COR_REG else ""}.</p></section>
  <section class="cartao texto"><h2>O banho de ervas da virada</h2><p>No fim da tarde de 31 de dezembro, ferva dois litros de água, desligue o lume e junte as ervas da sua intenção. Tape e deixe amornar. Depois do banho normal, deite a água do pescoço para baixo, a pensar no que quer deixar no ano velho e no que quer levar para o novo. Não se bebe, e quem tiver a pele sensível ou alergias deve escolher só pétalas de rosa.</p>
    <ul>{"".join(f"<li><b>{E(e)}</b>: {E(s)}.</li>" for e, s in ERVAS)}</ul>
    <p>Três ou sete ervas chegam. O que sobrar vai para a terra de um vaso ou de um jardim, não para o lixo.</p></section>
  <section class="cartao texto"><h2>Para entrar em {ANO} com o pé direito</h2><p>Depois da virada, veja o que o céu prepara para o seu signo no {_lig("horoscopo", "Horóscopo")} e o seu número pessoal na {_lig("numerologia", "Numerologia")}. Se quiser um ritual feito com intenção, os <a href="/rituais">rituais do Mestre Alberto</a> estão no site.</p>
    <p>As simpatias são tradições populares e práticas simbólicas: não garantem resultados nem substituem ajuda médica, jurídica ou financeira.</p></section>
  <section class="cartao texto"><h2>Perguntas frequentes</h2>{"".join(f"<h3>{E(q)}</h3><p>{E(r)}</p>" for q, r in faq)}</section>
  <section class="cartao" style="text-align:center"><h2>Para continuar</h2><div class="ligas">{_lig("horoscopo", "🔮 Horóscopo")}<a href="/{COR_PAG}">🎨 A cor do ano</a>{_lig("numerologia", "🔢 Numerologia")}<a href="/rituais">🕯️ Rituais</a><a href="/lua-para-cortar-o-cabelo">🌙 A Lua de hoje</a></div></section>
"""
open(f"{SLUG}.html", "w", encoding="utf-8").write(cab + corpo + rod)

CART = (f'<!-- simpatias-ano-novo -->\n<section class="cartao" style="text-align:center;max-width:760px;margin:1.5rem auto"><h2>🎆 Simpatias de Ano Novo para {ANO}</h2>'
        '<div class="ligas"><a href="/simpatias-de-ano-novo">Uvas, romã, lentilha, louro, a cor da roupa e o banho de ervas da virada</a></div></section>\n<!-- /simpatias-ano-novo -->\n')
for f in ("rituais.html", "cor-do-ano-2027.html"):
    t = open(f, encoding="utf-8").read(); a = t
    t = re.sub(r"<!-- simpatias-ano-novo -->.*?<!-- /simpatias-ano-novo -->\n?", "", t, flags=re.S)
    i = t.find('<section class="faq-genial"')
    if i < 0: i = t.rfind("<footer")
    if i > 0: t = t[:i] + CART + t[i:]
    if t != a: open(f, "w", encoding="utf-8").write(t)
print("simpatias-ano-novo:", ANO, REG, COR_REG, "· Lua", FASE[LX[1]], SIG[LX[0]], LX[2], "%", "(igual no Brasil)" if mesma else "(diferente no Brasil)")

# --publicar (timer simpatias-ano-novo, 7 de janeiro): grava e envia, como o respostas-do-dia.py
if "--publicar" in sys.argv and "--ano" not in sys.argv:
    import subprocess
    g = lambda *x: subprocess.run(["git", *x], capture_output=True, text=True, timeout=300)
    g("add", f"{SLUG}.html", "rituais.html", "cor-do-ano-2027.html")
    if g("diff", "--cached", "--quiet").returncode:
        g("commit", "-q", "-m", f"Simpatias de Ano Novo: a página passa para {ANO} (automático)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>")
        for _ in range(3):
            if g("push", "-q").returncode == 0: break
            r = g("pull", "--rebase", "-q")
            if r.returncode: g("rebase", "--abort")
        else:
            subprocess.run(["bash", "/home/ricardo/.claude/telegram-service/notify.sh", "⚠️ simpatias-ano-novo: o push falhou"])
