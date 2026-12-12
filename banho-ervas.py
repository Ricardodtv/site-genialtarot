#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""banho-ervas.py — 10/12/2026, pedido dele («segue para o banho de ervas»), um dos 5 temas medidos a 09/12 a partir do
programa de uma feira esotérica de São Paulo, sem falar da feira.

Medido (autocomplete Google/YouTube, BR e PT): 40 sugestões — «banho de ervas para limpeza / descarrego / abrir caminhos /
proteção / prosperidade / contra inveja», «como fazer», «quarta-feira / domingo / sábado», «depois do banho de sal grosso»,
«banho de 7 ervas», «banho de descarrego forte / simples / com sal grosso».
🚨 Regra dele: nada de plantas que curam. As pesquisas de saúde (dermatite, ansiedade, dores) ficam DE FORA; a página é
espiritual, com cuidados de segurança (não se bebe, arruda fora na gravidez, plantas tóxicas do vaso fora do banho).

Uma página FIXA, /banho-de-ervas: como fazer, as ervas por intenção, o descarrego com sal grosso e o banho que vem depois,
o banho de cada dia da semana pelo planeta do dia (ligado às páginas dos planetas), a Lua, cuidados. Cartões em /rituais e
/limpeza-com-ovo (marcadores <!-- banho-ervas -->). Idempotente. Corre no fim do gerar-signos.py."""
import os, re, json, html
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
E = lambda x: html.escape(str(x), quote=True)
SITE = "https://genialtarot.com"; SLUG = "banho-de-ervas"; URL = f"{SITE}/{SLUG}"
tit = "Banho de ervas: como fazer, para limpeza, proteção e prosperidade"
desc = "Como fazer o banho de ervas: as ervas para limpeza e descarrego, proteção, abrir caminhos, prosperidade e amor, o banho de cada dia da semana e os cuidados."
PASSOS = [
 "Escolha a intenção do banho e três, cinco ou sete ervas que combinem com ela. Podem ser frescas ou secas.",
 "Ferva dois litros de água e desligue o lume. Junte as ervas, tape a panela e deixe em infusão até amornar, cerca de 15 a 20 minutos. Se as ervas forem frescas, há quem prefira macerá-las com as mãos em água morna, sem ferver.",
 "Coe a água para um jarro ou balde e entregue as ervas à terra de um vaso ou de um jardim.",
 "Tome o banho de higiene normal. Depois, deite a água das ervas do pescoço para baixo, devagar, a pensar na sua intenção. A cabeça só se molha em banhos leves e na tradição de cada casa.",
 "Não se enxague. Seque-se com leveza, sem esfregar, e vista roupa clara e confortável.",
]
INTENCOES = [
 ("🧹 Limpeza e descarrego", "arruda, guiné, alecrim, sal grosso (à parte, ver abaixo)", "para quando sente o corpo pesado, o ambiente carregado ou depois de lugares cheios de gente."),
 ("🛡️ Proteção", "arruda, alecrim, louro, manjericão", "para se sentir resguardado, sobretudo antes de uma semana difícil ou contra a inveja."),
 ("🚪 Abrir caminhos", "alecrim, louro, hortelã (levante), canela em pau", "para o trabalho, as entrevistas, os começos e as decisões que estão paradas."),
 ("💰 Prosperidade", "louro, canela em pau, cravinho (cravo-da-índia), casca de laranja", "para o dinheiro, os negócios e a fartura em casa."),
 ("❤️ Amor", "pétalas de rosa vermelha ou cor-de-rosa, canela em pau, alfazema", "para atrair o amor ou adoçar a relação, sempre com o pedido para si e não para obrigar ninguém."),
 ("🕊️ Serenidade", "alfazema (lavanda), pétalas de rosa branca, camomila, erva-cidreira", "para a paz de espírito e um sono tranquilo, depois de dias agitados."),
]
DIAS = [
 ("Domingo", "Sol", "sol", "sucesso, alegria e brilho pessoal", "louro, canela, casca de laranja, girassol"),
 ("Segunda-feira", "Lua", "lua", "a casa, a família e as emoções", "pétalas de rosa branca, alfazema, camomila"),
 ("Terça-feira", "Marte", "marte", "coragem, força e proteção", "arruda, guiné, alecrim"),
 ("Quarta-feira", "Mercúrio", "mercurio", "estudos, conversas, negócios e abrir caminhos", "hortelã, alecrim, erva-doce"),
 ("Quinta-feira", "Júpiter", "jupiter", "prosperidade, fé e crescimento", "louro, cravinho, sálvia"),
 ("Sexta-feira", "Vénus", "venus", "o amor, a beleza e a harmonia", "pétalas de rosa, canela em pau, alfazema"),
 ("Sábado", "Saturno", "saturno", "limpeza profunda, cortar o que pesa e firmeza", "arruda, guiné, sal grosso (descarrego)"),
]
faq = [
 ("Como se faz um banho de ervas?", "Ferve-se a água, desliga-se o lume, juntam-se as ervas da intenção e deixa-se em infusão tapada até amornar. Depois do banho normal, deita-se a água coada do pescoço para baixo, a pensar no pedido, e não se enxagua."),
 ("Quais são as ervas para limpeza e descarrego?", "Na tradição, a arruda, a guiné e o alecrim são as mais usadas para limpar. O descarrego mais forte faz-se com sal grosso, e a seguir toma-se um banho de ervas doces para repor a energia."),
 ("Pode tomar-se o banho de ervas depois do banho de sal grosso?", "Sim, e é isso que a tradição recomenda: o sal grosso tira tudo, o que pesa e o que é bom. O banho de ervas doces (alecrim, rosas, alfazema) vem logo a seguir, para repor."),
 ("Qual é o melhor dia para o banho de ervas?", "Depende da intenção. Cada dia da semana tem o seu planeta: a sexta-feira é de Vénus (amor), a quinta-feira de Júpiter (prosperidade), o sábado de Saturno (limpeza profunda). Na Lua Minguante faz-se limpeza; na Crescente, banhos para atrair."),
 ("O banho de ervas tem perigos?", "Não se bebe, não deve ir aos olhos e deve testar-se num pedaço de pele. As grávidas não devem usar arruda. Plantas como a espada-de-são-jorge e a comigo-ninguém-pode são tóxicas e ficam no vaso, nunca no banho. Não substitui qualquer tratamento médico."),
]
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "Article", "headline": tit, "description": desc, "image": f"{SITE}/og-image.jpg", "inLanguage": "pt",
     "author": {"@type": "Person", "name": "Mestre Alberto", "url": SITE + "/sobre"},
     "publisher": {"@type": "Organization", "name": "Genial Tarot", "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + "/og-image.jpg"}},
     "mainEntityOfPage": URL},
    {"@type": "HowTo", "name": "Como fazer um banho de ervas", "step": [{"@type": "HowToStep", "position": i + 1, "text": p} for i, p in enumerate(PASSOS)]},
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Rituais", "item": SITE + "/rituais"},
        {"@type": "ListItem", "position": 3, "name": "Banho de ervas", "item": URL}]},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]}]}

modelo = open("cuspide-dos-signos.html", encoding="utf-8").read()
cab = modelo[:modelo.index("</header>") + len("</header>")]
rod = modelo[modelo.index("<footer"):]
rod = re.sub(r'<script>(?:(?!</script>).)*?getElementById\("bt"\).*?</script>\n?', "", rod, flags=re.S)   # 12/12: o script da calculadora da cúspide vinha no molde e dava erro (sem #bt)
cab = re.sub(r"<title>.*?</title>", f"<title>{E(tit)}</title>", cab, count=1, flags=re.S)
for attr, val in (('name="description"', desc), ('property="og:title"', tit), ('property="og:description"', desc),
                  ('name="twitter:title"', tit), ('name="twitter:description"', desc), ('property="og:url"', URL), ('property="og:image"', f"{SITE}/og-image.jpg")):
    cab = re.sub(r'(<meta\s+' + attr + r'\s+content=")[^"]*(")', lambda mm: mm.group(1) + E(val) + mm.group(2), cab, count=1)
cab = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda mm: mm.group(1) + URL + mm.group(2), cab, count=1)
cab = re.sub(r'<meta property="og:image:(?:alt|width|height)"[^>]*>\n?', "", cab)
cab = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>\n?', "", cab, flags=re.S)
EST = """<style>
ol.passos li{margin:.45rem 0}
.simp{display:grid;grid-template-columns:repeat(auto-fit,minmax(16rem,1fr));gap:.8rem}
.simp div{border:1px solid var(--borda);border-radius:1rem;padding:.8rem 1rem;background:oklch(0.22 0.07 290 / .55)}
.simp h3{margin:.1rem 0 .3rem} .simp .ervas{color:var(--ouro);margin:0 0 .3rem}
</style>"""
cab = cab.replace("</head>", '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False) + "\n</script>\n" + EST + "\n</head>", 1)
dias = "".join(f'<tr><td><b>{d}</b></td><td><a href="/planeta-{s}">{p}</a></td><td>{E(i)}</td><td>{E(e)}</td></tr>' for d, p, s, i, e in DIAS)
corpo = f"""
  <section class="heroi">
    <h1><span class="az">Banho de ervas</span></h1>
    <p class="sub">Como fazer, as ervas de cada intenção, o descarrego com sal grosso e o banho de cada dia da semana.</p>
  </section>
  <section class="cartao texto"><h2>O que é o banho de ervas</h2>
    <p>O banho de ervas é das práticas espirituais mais simples e mais antigas. Em Portugal vem do saber das avós e das benzedeiras; no Brasil, da umbanda, do candomblé e das rezadeiras. A ideia é a mesma: a água leva o que pesa e as ervas trazem aquilo que se pede, seja limpeza, proteção, caminhos abertos ou paz.</p>
    <p>O que conta é a intenção. Escolha poucas ervas, faça-o com calma e, se quiser, diga uma oração da sua fé enquanto a água cai.</p></section>
  <section class="cartao texto"><h2>Como fazer o banho de ervas</h2><ol class="passos">{"".join(f"<li>{E(p)}</li>" for p in PASSOS)}</ol></section>
  <section class="cartao texto"><h2>As ervas de cada intenção</h2><div class="simp">{"".join(f'<div><h3>{E(t)}</h3><p class="ervas">{E(e)}</p><p>{E(x[0].upper() + x[1:])}</p></div>' for t, e, x in INTENCOES)}</div></section>
  <section class="cartao texto"><h2>O banho de descarrego com sal grosso</h2>
    <p>Quando o peso é grande, a tradição manda começar pelo sal grosso: uma mão-cheia de sal grosso dissolvida em água morna, deitada do pescoço para baixo depois do banho normal. O sal limpa tudo, o que pesa e o que é bom. Por isso, logo a seguir, toma-se um banho de ervas doces, como alecrim, pétalas de rosa branca ou alfazema, para repor a energia.</p>
    <p>O descarrego com sal não se faz todos os dias: uma vez por semana, ou quando se sente mesmo a necessidade, chega.</p></section>
  <section class="cartao texto"><h2>O banho de cada dia da semana</h2><p>Na astrologia, cada dia da semana é regido por um planeta, e o próprio nome dos dias em muitas línguas vem daí. Escolher o dia do banho pelo planeta reforça a intenção:</p>
    <div style="overflow-x:auto"><table class="q-tab"><thead><tr><th>Dia</th><th>Planeta</th><th>Para</th><th>Ervas</th></tr></thead><tbody>{dias}</tbody></table></div>
    <p>A <a href="/lua">fase da Lua</a> também conta: na Lua Minguante fazem-se os banhos de limpeza e descarrego; na Lua Crescente e na Cheia, os de prosperidade, amor e caminhos.</p></section>
  <section class="cartao texto"><h2>Cuidados</h2><ul>
    <li>O banho de ervas não se bebe e não deve ir aos olhos.</li>
    <li>Teste a água num pedaço de pele antes. Quem tem a pele sensível ou alergias deve ficar pelas pétalas de rosa.</li>
    <li>As grávidas não devem usar arruda.</li>
    <li>A espada-de-são-jorge e a comigo-ninguém-pode são plantas de proteção, mas são tóxicas: ficam no vaso, à porta de casa, e nunca vão para o banho.</li>
    <li>Nas crianças, só banhos muito leves, como pétalas de rosa branca, e sempre feitos por um adulto.</li>
    <li>É uma prática espiritual: não substitui o médico nem qualquer tratamento.</li></ul></section>
  <section class="cartao texto"><h2>Perguntas frequentes</h2>{"".join(f"<h3>{E(q)}</h3><p>{E(r)}</p>" for q, r in faq)}</section>
  <section class="cartao" style="text-align:center"><h2>Para continuar</h2><div class="ligas"><a href="/limpeza-com-ovo">🥚 Limpeza com ovo</a><a href="/simpatias-de-ano-novo">🎆 O banho da virada do ano</a><a href="/rezas-de-protecao">🛡️ Rezas de proteção</a><a href="/rituais">🕯️ Rituais</a></div></section>
"""
open(f"{SLUG}.html", "w", encoding="utf-8").write(cab + corpo + rod)
CART = ('<!-- banho-ervas -->\n<section class="cartao" style="text-align:center;max-width:760px;margin:1.5rem auto"><h2>🌿 Banho de ervas</h2>'
        '<div class="ligas"><a href="/banho-de-ervas">Como fazer, as ervas de cada intenção e o banho de cada dia da semana</a></div></section>\n<!-- /banho-ervas -->\n')
for f in ("rituais.html", "limpeza-com-ovo.html"):
    t = open(f, encoding="utf-8").read(); a = t
    t = re.sub(r"<!-- banho-ervas -->.*?<!-- /banho-ervas -->\n?", "", t, flags=re.S)
    i = t.find('<section class="faq-genial"')
    if i < 0: i = t.rfind("<footer")
    if i > 0: t = t[:i] + CART + t[i:]
    if t != a: open(f, "w", encoding="utf-8").write(t)
print("banho-ervas: ok")
