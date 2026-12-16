#!/home/ricardo/.venv-astro/bin/python
# -*- coding: utf-8 -*-
"""signo-por-mes.py — 09/12/2026, pedido dele («faz os 10 um de cada vez», oportunidade n.º 2 do relatório
«🔎 Pesquisas reais e oportunidades — site + canal (09-12-2026)»).

Medido: o autocomplete do Google e do YouTube (BR e PT) dá 62 sugestões distintas do tipo «signo de quem nasce em
<mês>» / «qual signo de dezembro» / «signo de quem nasce no final de setembro», e o site não tinha página nenhuma por mês
(/datas-dos-signos na posição 49, 0 cliques).

Faz 12 páginas FIXAS (travão ao SEO: nada nasce por dia), /signo-de-quem-nasce-em-<mês>:
  - a resposta logo no topo (os dois signos do mês e o dia da mudança);
  - o mês dia a dia, com o signo de cada dia;
  - a mudança CALCULADA: as entradas do Sol em 2026 e 2027 (Swiss Ephemeris, Lisboa e Brasília) e a faixa de dias
    1940–2030 que a página /cuspide-dos-signos já calculou;
  - um texto próprio de cada mês (não se repete o texto das páginas dos signos);
  - ligações aos dois signos, à cúspide, às datas, aos aniversários e aos outros 11 meses.
Usa o cabeçalho, o estilo e o rodapé da /cuspide-dos-signos (o mesmo molde do gerar-signos.py).
Põe também um cartão «Signo por mês» em /datas-dos-signos e em /aniversarios (marcadores <!-- signo-por-mes -->).
Idempotente. Corre no fim do gerar-signos.py.
    ~/.venv-astro/bin/python signo-por-mes.py"""
import os, re, json, html, datetime, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
E = lambda x: html.escape(str(x), quote=True)
SITE = "https://genialtarot.com"
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
SLUGM = ["janeiro", "fevereiro", "marco", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
NDIAS = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
S = json.load(open("signos-textos.json", encoding="utf-8"))          # Carneiro … Peixes
IDX = {s["slug"]: i for i, s in enumerate(S)}
GLIFO = "♈♉♊♋♌♍♎♏♐♑♒♓"
ELEM = ["Fogo", "Terra", "Ar", "Água"]
NOMEPT = ["Carneiro", "Touro", "Gémeos", "Caranguejo", "Leão", "Virgem", "Balança", "Escorpião", "Sagitário", "Capricórnio", "Aquário", "Peixes"]
def nome(i): s = S[i]; return s["pt"] if s["pt"] == s["br"] else f"{s['pt']} ({s['br']})"
def nome_curto(i): return S[i]["pt"]
# início de cada signo (mês, dia) — as datas da própria página /datas-dos-signos
INI = {}
for i, s in enumerate(S):
    d, m = re.match(r"(\d+) de (\w+)", s["datas"]).groups(); INI[i] = (MESES.index(m) + 1, int(d))
def signo_do_dia(m, d):
    r = max(INI, key=lambda i: INI[i] if INI[i] <= (m, d) else (0, 0))
    return r if INI[r] <= (m, d) else IDX["capricornio"]

# a mudança calculada (o mesmo guião que fez a /datas-dos-signos)
spec = importlib.util.spec_from_file_location("ddc", os.path.join(AQUI, "datas-dos-signos-calc.py")); ddc = importlib.util.module_from_spec(spec)
import sys; _argv = sys.argv; sys.argv = [sys.argv[0]]
try:
    spec.loader.exec_module(ddc)
finally:
    sys.argv = _argv
def ingressos(ano):
    """{índice do signo: datetime UTC da entrada do Sol} para um ano — pela função do datas-dos-signos-calc.py"""
    return {sb: x for sb, x in ddc.ingressos(ano)}   # sb: 0 = Carneiro … 11 = Peixes, a mesma ordem do signos-textos.json

# a faixa 1940–2030 que a /cuspide-dos-signos já calculou (Portugal e Brasil)
CUSP = {}
_c = open("cuspide-dos-signos.html", encoding="utf-8").read()
for slug, pt, br in re.findall(r'<tr><th><a href="/signo/(\w+)">[^<]*(?:<small>[^<]*</small>)?</a></th><td>([^<]+)</td><td>([^<]+)</td></tr>', _c):
    CUSP[IDX[slug]] = (pt, br)

# Um texto próprio por mês (o que muda na passagem de um signo para o outro). Tratar por você.
TEXTO = {
 1: ["Janeiro é um mês de duas metades bem diferentes. Até perto do dia 20, o Sol ainda está em Capricórnio, o signo da terra que constrói devagar e não larga o que começou. Quem nasce nessas semanas tem fama de responsável, de quem cumpre a palavra e pensa a longo prazo.",
     "A partir do dia 20, o Sol entra em Aquário e o tom muda: o ar traz ideias novas, amizades e uma vontade grande de ser livre. Os aquarianos de janeiro são os que olham para o futuro e não gostam de regras que não percebem."],
 2: ["Fevereiro começa no ar de Aquário e acaba na água de Peixes. Quem nasce na primeira metade do mês tem o lado independente e original de Aquário: pensa pela própria cabeça e precisa de espaço.",
     "Perto do dia 19, o Sol passa para Peixes, o último signo do zodíaco. Os piscianos de fevereiro são sensíveis, intuitivos e muito ligados às emoções dos outros. Quem nasce a 29 de fevereiro, nos anos bissextos, é sempre de Peixes."],
 3: ["Março junta o fim e o princípio do zodíaco. Até ao dia 20 o Sol está em Peixes, o signo da imaginação e da compaixão, e quem nasce nesses dias costuma ser sonhador e generoso.",
     "Com o equinócio da primavera, perto de 20 ou 21 de março, o Sol entra em Carneiro (Áries) e começa uma roda nova. Os arianos de março têm a energia de quem arranca: coragem, pressa e vontade de ser o primeiro."],
 4: ["Abril começa no fogo de Carneiro (Áries). Quem nasce até perto do dia 19 tem iniciativa, franqueza e pouco jeito para esperar.",
     "Por volta de 20 de abril o Sol entra em Touro e o ritmo abranda. Os taurinos de abril gostam de segurança, de conforto e das coisas bem feitas. São leais e teimosos, e quando decidem, não mudam com facilidade."],
 5: ["Maio é quase todo de Touro: até perto do dia 20, o Sol está no signo da terra que cuida, guarda e aprecia os prazeres simples da vida.",
     "Perto de 21 de maio, o Sol passa para Gémeos (Gêmeos), signo de ar. Quem nasce no fim do mês é curioso, conversador e rápido a aprender, e precisa de variedade para não se aborrecer."],
 6: ["Junho divide-se entre o ar de Gémeos (Gêmeos) e a água de Caranguejo (Câncer). Até perto do dia 20, quem nasce é comunicativo, versátil e cheio de ideias.",
     "Com o solstício, perto de 21 de junho, o Sol entra em Caranguejo (Câncer). Os nativos do fim de junho são protetores, ligados à casa e à família, e guardam as memórias com muito carinho."],
 7: ["Julho começa na água de Caranguejo (Câncer): quem nasce até perto do dia 22 é afetuoso, intuitivo e muito ligado às pessoas de quem gosta.",
     "Por volta de 23 de julho o Sol entra em Leão, o signo do fogo e do coração. Os leoninos de julho gostam de brilhar, são generosos e não escondem o que sentem."],
 8: ["Agosto é sobretudo de Leão. Até perto do dia 22, quem nasce tem o calor, a confiança e o orgulho do signo regido pelo Sol.",
     "A partir de 23 de agosto o Sol passa para Virgem, signo de terra. Os virginianos do fim de agosto são atentos aos detalhes, práticos e gostam de ser úteis aos outros."],
 9: ["Setembro começa em Virgem: até perto do dia 22, quem nasce é organizado, prestável e exigente consigo próprio.",
     "Com o equinócio de outono, perto de 23 de setembro, o Sol entra em Balança (Libra). Quem nasce no fim do mês procura harmonia, beleza e justiça, e dá muito valor às relações."],
 10: ["Outubro é dividido entre o ar de Balança (Libra) e a água de Escorpião. Até perto do dia 22, os nativos são diplomáticos, charmosos e não gostam de conflitos.",
      "Perto de 23 de outubro, o Sol entra em Escorpião. Os escorpianos de outubro são intensos, reservados e muito leais, e sentem tudo com profundidade."],
 11: ["Novembro é quase todo de Escorpião: até perto do dia 21, quem nasce tem uma força interior grande, intuição apurada e pouca paciência para meias verdades.",
      "Por volta de 22 de novembro, o Sol passa para Sagitário, signo de fogo. Os sagitarianos do fim do mês são otimistas, gostam de viajar e de aprender, e dizem o que pensam."],
 12: ["Dezembro começa no fogo de Sagitário. Até perto do dia 21, quem nasce é alegre, aventureiro e cheio de fé no futuro.",
      "Com o solstício, perto de 21 ou 22 de dezembro, o Sol entra em Capricórnio. Os capricornianos de dezembro, nascidos perto do Natal, são sérios, persistentes e têm um sentido de responsabilidade muito cedo."],
}

def hora(dt, tz):
    t = (dt + datetime.timedelta(seconds=30)).astimezone(tz); return f"{t.day} de {MESES[t.month - 1]} às {t.hour}h{t.minute:02d}"

modelo = open("cuspide-dos-signos.html", encoding="utf-8").read()
CAB = modelo[:modelo.index("</header>") + len("</header>")]
ROD = modelo[modelo.index("<footer"):]
ROD = ROD.replace('document.getElementById("bt").addEventListener("click",', 'document.getElementById("bt")&&document.getElementById("bt").addEventListener("click",')  # a calculadora da cúspide não existe aqui
EST_EXTRA = """<style>
.mes-dias{display:grid;grid-template-columns:repeat(auto-fill,minmax(9.5rem,1fr));gap:.35rem;margin-top:.8rem}
.mes-dias a{display:block;padding:.35rem .6rem;border-radius:.6rem;text-decoration:none;border:1px solid var(--borda);font-size:.95rem}
.mes-dias a.s1{background:oklch(0.30 0.09 300 / .55)} .mes-dias a.s2{background:oklch(0.32 0.08 80 / .35)}
.resp-mes{font-size:1.2rem;text-align:center;max-width:42rem;margin:.6rem auto 0}
.resp-mes b{color:var(--ouro)}
</style>"""

def pagina(m):
    mes = MESES[m - 1]; slug = f"signo-de-quem-nasce-em-{SLUGM[m - 1]}"; url = f"{SITE}/{slug}"
    a = signo_do_dia(m, 1); b = signo_do_dia(m, NDIAS[m - 1])
    da, db = INI[b][1] - 1, INI[b][1]           # último dia de a, primeiro de b (tabela habitual)
    tit = f"Signo de quem nasce em {mes}: {nome_curto(a)} ou {nome_curto(b)}?"
    desc = (f"Quem nasce em {mes} é de {nome(a)} até {da} de {mes} e de {nome(b)} a partir de {db} de {mes}. "
            f"Veja o signo de cada dia de {mes} e a hora exata da mudança em 2026 e 2027.")
    # entradas calculadas
    from zoneinfo import ZoneInfo
    LX, BR = ZoneInfo("Europe/Lisbon"), ZoneInfo("America/Sao_Paulo")
    lin = []
    for ano in (2026, 2027):
        dt = ingressos(ano)[b]
        lin.append(f"<li>Em <b>{ano}</b>: {hora(dt, LX)} em Portugal, {hora(dt, BR)} em Brasília.</li>")
    cpt, cbr = CUSP.get(b, ("", ""))
    dias = "".join(f'<a class="{"s1" if signo_do_dia(m, d) == a else "s2"}" href="/signo/{S[signo_do_dia(m, d)]["slug"]}">{d} de {mes} · {GLIFO[signo_do_dia(m, d)]}︎ {E(nome_curto(signo_do_dia(m, d)))}</a>'
                   for d in range(1, NDIAS[m - 1] + 1))
    def cartao_signo(i, quando):
        s = S[i]
        return (f'<div style="flex:1 1 16rem"><h3><a href="/signo/{s["slug"]}">{GLIFO[i]}︎ {E(nome(i))}</a></h3>'
                f'<p style="margin:.2rem 0"><small>{E(quando)} · {ELEM[i % 4]} · regente: {E(s["regente"])}</small></p>'
                f'<p style="margin:.4rem 0"><a href="/signo/{s["slug"]}">Personalidade e horóscopo de hoje →</a><br>'
                f'<a href="/horoscopo-2027-{s["slug"]}">Horóscopo 2027 de {E(nome_curto(i))} →</a></p></div>')
    outros = "".join(f'<a href="/signo-de-quem-nasce-em-{SLUGM[k]}">{MESES[k].capitalize()}</a>' for k in range(12) if k != m - 1)
    faq = [
        (f"Quem nasce em {mes} é de que signo?",
         f"Quem nasce de 1 a {da} de {mes} é de {nome(a)}; quem nasce de {db} a {NDIAS[m - 1] if m != 2 else '28 (ou 29)'} de {mes} é de {nome(b)}."),
        (f"Qual é o signo de quem nasce no final de {mes}?",
         f"No final de {mes} o signo é {nome(b)}. O Sol entra neste signo por volta de {db} de {mes}; a hora muda de ano para ano."),
        (f"Quem nasce a {da} ou {db} de {mes} é de que signo?",
         f"Depende do ano e da hora. Nesses dias o Sol muda de {nome_curto(a)} para {nome_curto(b)}"
         + (f" (entre 1940 e 2030 a mudança caiu de {cpt} em Portugal e de {cbr} no Brasil)" if cpt else "")
         + ". A calculadora da cúspide dos signos diz-lhe com a hora de nascimento."),
    ]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": tit, "description": desc, "image": f"{SITE}/signos/signo-{S[a]['slug']}.webp", "inLanguage": "pt",
         "author": {"@type": "Person", "name": "Mestre Alberto", "url": SITE + "/sobre"},
         "publisher": {"@type": "Organization", "name": "Genial Tarot", "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + "/og-image.jpg"}},
         "mainEntityOfPage": url},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Datas dos signos", "item": SITE + "/datas-dos-signos"},
            {"@type": "ListItem", "position": 3, "name": f"Signo de quem nasce em {mes}", "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]}]}
    cab = CAB
    cab = re.sub(r"<title>.*?</title>", f"<title>{E(tit)}</title>", cab, count=1, flags=re.S)
    for attr, val in (('name="description"', desc), ('property="og:title"', tit), ('property="og:description"', desc),
                      ('name="twitter:title"', tit), ('name="twitter:description"', desc), ('property="og:url"', url),
                      ('property="og:image"', f"{SITE}/signos/signo-{S[a]['slug']}.webp")):
        cab = re.sub(r'(<meta\s+' + attr + r'\s+content=")[^"]*(")', lambda mm: mm.group(1) + E(val) + mm.group(2), cab, count=1)
    cab = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda mm: mm.group(1) + url + mm.group(2), cab, count=1)
    cab = re.sub(r'<meta property="og:image:(?:alt|width|height)"[^>]*>\n?', "", cab)
    cab = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>\n?', "", cab, flags=re.S)
    cab = cab.replace("</head>", '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False) + "\n</script>\n" + EST_EXTRA + "\n</head>", 1)
    t1, t2 = TEXTO[m]
    corpo = f"""
  <section class="heroi">
    <h1><span class="az">Signo de quem nasce em {mes}</span></h1>
    <p class="resp-mes">Quem nasce em {mes} é de <b>{GLIFO[a]}︎ {E(nome(a))}</b> até {da} de {mes}, e de <b>{GLIFO[b]}︎ {E(nome(b))}</b> a partir de {db} de {mes}.</p>
  </section>
  <section class="cartao"><h2>Os dois signos de {mes}</h2><div style="display:flex;flex-wrap:wrap;gap:1rem">{cartao_signo(a, f"1 a {da} de {mes}")}{cartao_signo(b, f"{db} a {NDIAS[m - 1] if m != 2 else 29} de {mes}")}</div></section>
  <section class="cartao texto"><h2>Como é quem nasce em {mes}</h2><p>{E(t1)}</p><p>{E(t2)}</p></section>
  <section class="cartao"><h2>O signo de cada dia de {mes}</h2><p>Toque no dia para ver o signo.</p><div class="mes-dias">{dias}</div></section>
  <section class="cartao texto"><h2>Nasceu a {da} ou {db} de {mes}?</h2><p>A data de mudança não é fixa: o Sol entra em {E(nome_curto(b))} num momento diferente todos os anos. Calculado com a Swiss Ephemeris:</p><ul>{"".join(lin)}</ul>"""
    if cpt:
        corpo += f"<p>Entre 1940 e 2030, a entrada em {E(nome_curto(b))} caiu de {E(cpt)} em Portugal e de {E(cbr)} no Brasil. Se nasceu num desses dias, a <a href=\"/cuspide-dos-signos\">calculadora da cúspide</a> diz-lhe o signo com a hora de nascimento.</p>"
    corpo += f"""</section>
  <section class="cartao texto"><h2>Perguntas frequentes</h2>{"".join(f"<h3>{E(q)}</h3><p>{E(r)}</p>" for q, r in faq)}</section>
  <section class="cartao" style="text-align:center"><h2>Os outros meses</h2><div class="ligas">{outros}</div></section>
  <section class="cartao" style="text-align:center"><h2>Para continuar</h2><div class="ligas"><a href="/datas-dos-signos">📅 Datas dos signos</a><a href="/aniversarios">🎂 Aniversário hoje: qual é o signo?</a><a href="/cuspide-dos-signos">⚖️ Nasci na cúspide</a><a href="/ascendente">⬆️ Calculadora de Ascendente</a><a href="/mapa-astral">🌌 Mapa Astral grátis</a></div></section>
"""
    open(f"{slug}.html", "w", encoding="utf-8").write(cab + corpo + ROD)
    return slug

feitas = [pagina(m) for m in range(1, 13)]

# cartão «Signo por mês» nas duas páginas onde as pessoas já chegam
CART = ('<!-- signo-por-mes -->\n<section class="cartao" style="text-align:center;max-width:760px;margin:1.5rem auto"><h2>Signo de quem nasce em cada mês</h2><div class="ligas" style="display:flex;flex-wrap:wrap;justify-content:center;gap:.5rem .9rem">'
        + "".join(f'<a href="/signo-de-quem-nasce-em-{SLUGM[k]}">{MESES[k].capitalize()}</a>' for k in range(12)) + "</div></section>\n<!-- /signo-por-mes -->\n")
for f in ("datas-dos-signos.html", "aniversarios.html"):
    s = open(f, encoding="utf-8").read(); a = s
    s = re.sub(r"<!-- signo-por-mes -->.*?<!-- /signo-por-mes -->\n?", "", s, flags=re.S)
    i = s.find('<section class="faq-genial"')
    if i < 0: i = s.rfind("<footer")
    if i > 0: s = s[:i] + CART + s[i:]
    if s != a: open(f, "w", encoding="utf-8").write(s)
print("signo-por-mes:", len(feitas), "páginas")
