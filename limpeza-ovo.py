#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""limpeza-ovo.py — 09/12/2026, pedido dele («mede os 5…»), ideia tirada do programa de uma feira esotérica de
São Paulo («Ovomancia: a leitura e a limpeza do ovo», «Ovoterapia»), sem falar da feira.

Medido a 09/12 (autocomplete Google/YouTube, BR e PT): 73 sugestões distintas — «limpeza com ovo (no corpo, espiritual,
como fazer, na casa, e vela)», «passar ovo no corpo e quebrar significado / o que fazer depois», «ovo no copo com água
para que serve», «ritual do ovo para tirar energia negativa». O site não tinha nada.

Uma página FIXA, /limpeza-com-ovo: a tradição (benzedeiras de Portugal, umbanda e candomblé no Brasil), como se faz,
o que a tradição lê no copo, o que fazer ao ovo, a limpeza da casa, cuidados. Dito como tradição popular, sem promessas
e sem medo; não é apresentado como prática do Mestre (o acervo de rezas não tem o ovo). Cartões em /benzimentos e
/rituais (marcadores <!-- limpeza-ovo -->). Idempotente. Corre no fim do gerar-signos.py."""
import os, re, json, html
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
E = lambda x: html.escape(str(x), quote=True)
SITE = "https://genialtarot.com"; SLUG = "limpeza-com-ovo"; URL = f"{SITE}/{SLUG}"
tit = "Limpeza com ovo: como fazer e o que significa no copo de água"
desc = "Como se faz a limpeza espiritual com ovo, passar o ovo no corpo, o que a tradição lê no copo de água (bolhas, fios, água turva) e o que fazer ao ovo depois."
PASSOS = [
 "Escolha um ovo cru, inteiro e à temperatura ambiente. Lave as mãos e acenda uma vela branca, se quiser.",
 "Diga uma oração da sua fé, como o Pai-Nosso, ou peça com as suas palavras que seja levado o que pesa.",
 "Passe o ovo devagar sobre o corpo, sem apertar, de cima para baixo: cabeça, nuca, ombros, braços, peito, costas, pernas e pés. Os movimentos vão sempre para baixo e para fora, para «tirar».",
 "Quando terminar, parta o ovo para dentro de um copo transparente com água. Deixe repousar uns minutos antes de olhar.",
 "Depois de ler o copo, deite tudo na sanita (vaso sanitário) e puxe o autoclismo (a descarga), ou entregue à terra, longe de casa. Lave o copo à parte e lave as mãos.",
]
LEITURA = [
 ("Água limpa, gema inteira no fundo", "pouca coisa a tirar: a energia está tranquila."),
 ("Bolhas pequenas à volta da gema", "cansaço e preocupações do dia a dia."),
 ("Muitas bolhas grandes", "uma carga mais pesada, ou muita tensão acumulada."),
 ("Fios que sobem da gema", "a tradição lê-os como inveja ou olhares pesados, sobretudo quando parecem agulhas."),
 ("Uma teia ou véu sobre a gema", "uma situação que prende, ou pensamentos repetidos de alguém sobre si."),
 ("Água turva ou leitosa", "cansaço do corpo e da alma: altura de descansar e de se proteger."),
 ("Pontos ou manchas na gema", "a tradição manda repetir a limpeza noutro dia, com calma, e reparar se volta a aparecer."),
]
faq = [
 ("Para que serve passar o ovo no corpo?", "Na tradição popular, o ovo cru, símbolo da vida, puxa para si as energias pesadas: mau-olhado, quebranto, inveja ou simples cansaço. A pessoa fica mais leve e o copo mostra o que saiu."),
 ("O que se faz ao ovo depois da limpeza?", "Não se come nem se guarda. Deita-se na sanita (vaso sanitário) e puxa-se o autoclismo (a descarga), ou entrega-se à terra longe de casa. Há quem o leve a água corrente. Lava-se o copo à parte e lavam-se as mãos."),
 ("O que significam as bolhas no copo de água?", "Na leitura tradicional, poucas bolhas pequenas falam do cansaço do dia a dia; muitas bolhas grandes, de uma carga maior. Os fios que sobem da gema são lidos como inveja ou olhares pesados."),
 ("Posso fazer a limpeza com ovo a mim mesmo?", "Pode, com calma e com fé. Muitas pessoas preferem que seja outra pessoa, de confiança, a passar o ovo, para chegar bem às costas. Nas crianças, a tradição pede que seja feita por um adulto e com muita delicadeza."),
 ("Quantas vezes se pode fazer?", "Não há regra fixa. A tradição fala de uma vez quando se sente o peso, e de repetir três dias seguidos se o copo continuar carregado. Se depois disso a sensação continuar, procure quem saiba benzer."),
 ("A limpeza com ovo substitui o médico?", "Não. É uma prática espiritual e simbólica. Se houver dores, febre, tristeza que não passa ou qualquer sintoma, procure o médico."),
]
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "Article", "headline": tit, "description": desc, "image": f"{SITE}/og-image.jpg", "inLanguage": "pt",
     "author": {"@type": "Person", "name": "Mestre Alberto", "url": SITE + "/sobre"},
     "publisher": {"@type": "Organization", "name": "Genial Tarot", "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + "/og-image.jpg"}},
     "mainEntityOfPage": URL},
    {"@type": "HowTo", "name": "Como fazer a limpeza com ovo", "step": [{"@type": "HowToStep", "position": i + 1, "text": p} for i, p in enumerate(PASSOS)]},
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Benzimentos", "item": SITE + "/benzimentos"},
        {"@type": "ListItem", "position": 3, "name": "Limpeza com ovo", "item": URL}]},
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
ol.passos li{margin:.45rem 0} .leit td:first-child{font-weight:700;color:var(--ouro)}
section.cartao{border:1px solid oklch(0.82 0.12 85 / .75);border-radius:1.3rem;
 box-shadow:inset 2px 2px 0 oklch(0.96 0.07 90 / .35),inset -2px -3px 0 oklch(0.30 0.08 60 / .55),
 inset 0 0 0 6px oklch(0.24 0.07 285 / .55),inset 0 0 0 7px oklch(0.78 0.12 85 / .45),
 0 0 0 3px oklch(0.30 0.08 285),0 0 0 4px oklch(0.70 0.12 80 / .85),
 0 6px 0 4px oklch(0.42 0.09 70 / .9),0 18px 38px oklch(0.08 0.05 270 / .7);
 transition:transform .25s ease,box-shadow .25s ease}
section.cartao:hover{transform:translateY(-3px)}
.leit{border-radius:.8rem;border:1px solid oklch(0.82 0.12 85 / .6);
 box-shadow:inset 1px 1px 0 oklch(0.96 0.07 90 / .35),inset -1px -2px 0 oklch(0.30 0.08 60 / .6),
 0 4px 0 oklch(0.42 0.09 70 / .85),0 10px 20px oklch(0.08 0.05 270 / .6);
 transition:transform .2s ease}

@media(prefers-reduced-motion:reduce){section.cartao,.leit{transition:none}section.cartao:hover,.leit:hover{transform:none}}
</style>"""
cab = cab.replace("</head>", '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False) + "\n</script>\n" + EST + "\n</head>", 1)
corpo = f"""
  <section class="heroi">
    <h1><span class="az">Limpeza com ovo</span></h1>
    <p class="sub">Como se faz, o que a tradição lê no copo de água e o que fazer ao ovo depois.</p>
  </section>
  <section class="cartao texto"><h2>O que é a limpeza com ovo</h2>
    <p>Passar um ovo cru pelo corpo para tirar o que pesa é das práticas mais antigas da cultura popular. Em Portugal faz parte do saber das benzedeiras, ao lado das <a href="/benzimentos">benzeduras</a> do mau-olhado e do quebranto. No Brasil vive na umbanda, no candomblé e nas rezadeiras, e no México chama-se «limpia».</p>
    <p>O ovo é o símbolo da vida que ainda não nasceu. Por isso, diz a tradição, puxa para dentro de si as energias carregadas: o cansaço, a inveja, os olhares pesados. Depois, partido num copo de água, mostra o que levou. A essa leitura do ovo chama-se ovomancia.</p></section>
  <section class="cartao texto"><h2>Como fazer a limpeza com ovo</h2><ol class="passos">{"".join(f"<li>{E(p)}</li>" for p in PASSOS)}</ol>
    <p>Faça-a com calma, num momento sossegado. Muitas pessoas preferem a Lua Minguante, a fase de <a href="/lua-para-cortar-o-cabelo">deixar ir</a>.</p></section>
  <section class="cartao texto"><h2>O que significa o ovo no copo de água</h2><p>Estas são as leituras mais repetidas na tradição. Não há duas iguais: olhe para o conjunto, sem medo.</p>
    <div style="overflow-x:auto"><table class="q-tab leit"><thead><tr><th>O que vê</th><th>O que a tradição diz</th></tr></thead><tbody>{"".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td></tr>" for a, b in LEITURA)}</tbody></table></div></section>
  <section class="cartao texto"><h2>A limpeza da casa com ovo</h2><p>Para a casa, a tradição usa um copo com água e uma pitada de sal grosso, com um ovo cru dentro, posto atrás da porta de entrada durante um dia e uma noite. No dia seguinte, deita-se tudo fora como na limpeza do corpo. Combina bem com o <a href="/responso-limpar-a-casa">responso para limpar a casa</a> e com uma janela aberta para o ar circular.</p></section>
  <section class="cartao texto"><h2>Rezas que acompanham a limpeza</h2><p>Quem benze costuma dizer uma reza enquanto passa o ovo. No site estão as rezas tradicionais do <a href="/reza-mau-olhado">mau-olhado</a>, do <a href="/reza-tirar-o-quebranto">quebranto</a> e do <a href="/reza-mal-de-inveja">mal de inveja</a>, e as <a href="/rezas-de-protecao">rezas de proteção</a>.</p>
    <p>A limpeza com ovo é uma prática espiritual e simbólica. Não substitui o médico nem qualquer tratamento.</p></section>
  <section class="cartao texto"><h2>Perguntas frequentes</h2>{"".join(f"<h3>{E(q)}</h3><p>{E(r)}</p>" for q, r in faq)}</section>
  <section class="cartao" style="text-align:center"><h2>Para continuar</h2><div class="ligas"><a href="/benzimentos">🙏 Benzimentos</a><a href="/rezas-de-protecao">🛡️ Rezas de proteção</a><a href="/rituais">🕯️ Rituais</a><a href="/simpatias-de-ano-novo">🎆 Simpatias de Ano Novo</a></div></section>
"""
open(f"{SLUG}.html", "w", encoding="utf-8").write(cab + corpo + rod)
CART = ('<!-- limpeza-ovo -->\n<section class="cartao" style="text-align:center;max-width:760px;margin:1.5rem auto"><h2>🥚 Limpeza com ovo</h2>'
        '<div class="ligas"><a href="/limpeza-com-ovo">Como se faz e o que significa o ovo no copo de água</a></div></section>\n<!-- /limpeza-ovo -->\n')
for f in ("benzimentos.html", "rituais.html"):
    t = open(f, encoding="utf-8").read(); a = t
    t = re.sub(r"<!-- limpeza-ovo -->.*?<!-- /limpeza-ovo -->\n?", "", t, flags=re.S)
    i = t.find('<section class="faq-genial"')
    if i < 0: i = t.rfind("<footer")
    if i > 0: t = t[:i] + CART + t[i:]
    if t != a: open(f, "w", encoding="utf-8").write(t)
print("limpeza-ovo: ok")
