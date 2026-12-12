#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ovomancia.py — 12/12/2026, pedido dele: «cria uma página no meu site sobre ovomancia, com todas as explicações e fotos
para ficar bonita, geradas pelo ChatGPT do Fold preto, com os tons do site».

Página FIXA /ovomancia: a ADIVINHAÇÃO pelo ovo (a /limpeza-com-ovo trata da limpeza; esta não a repete, aponta para lá).
O que é, a origem, a clara de ovo na noite de São João (tradição portuguesa e brasileira), como fazer, o significado das
formas no copo, cuidados e perguntas. Dito como tradição popular, sem promessas e sem medo; não é apresentado como prática
do Mestre. Imagens: ~/ovomancia/img/o1..o5.png (ChatGPT do Fold) → ovomancia-N.webp. Cartões em /limpeza-com-ovo e
/benzimentos (marcadores <!-- ovomancia -->). Idempotente. Corre no fim do gerar-signos.py, DEPOIS do limpeza-ovo.py
e do banho-ervas.py (que reescrevem a /limpeza-com-ovo)."""
import os, re, json, html
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
E = lambda x: html.escape(str(x), quote=True)
SITE = "https://genialtarot.com"; SLUG = "ovomancia"; URL = f"{SITE}/{SLUG}"
tit = "Ovomancia: a leitura do ovo e da clara no copo de água"
desc = "O que é a ovomancia, como se lê a clara do ovo no copo de água, a tradição da noite de São João e o que significa cada forma: barco, igreja, anel, flor e muito mais."
IMG = lambda n: f"/ovomancia-{n}.webp"
OG = f"{SITE}/ovomancia-og.jpg"

PASSOS = [
 "Encha um copo transparente, liso e sem desenhos, com água limpa. Se puder, água da fonte ou água que repousou uma noite.",
 "Pense com calma na pergunta que quer fazer: o amor, o trabalho, uma viagem, o ano que vem. Uma pergunta de cada vez.",
 "Parta um ovo fresco e separe a clara da gema. Só a clara vai para o copo: deixe-a escorregar devagar para dentro da água.",
 "Deixe o copo num sítio sossegado. Na tradição de São João fica toda a noite à janela, «ao sereno»; noutras alturas bastam algumas horas, longe do sol direto.",
 "De manhã, ou passado esse tempo, olhe para o copo contra a luz e de vários lados. Repare na forma que a clara tomou, sem pressa.",
 "Depois da leitura, deite a água e a clara fora, na sanita (vaso sanitário) ou na terra, e lave bem o copo.",
]
FORMAS = [
 ("⛵", "Barco, navio ou velas", "Viagem, mudança de casa ou de terra. Em Portugal, foi durante muito tempo o sinal de emigrar."),
 ("⛪", "Igreja, torre ou capela", "Casamento ou compromisso. Se a torre é alta e direita, a tradição diz que está perto."),
 ("💍", "Anel ou círculo fechado", "União, noivado, uma promessa que se cumpre."),
 ("🌸", "Flor ou ramo", "Alegria, amor que nasce, um tempo de florescer."),
 ("🌳", "Árvore", "Família, raízes, crescimento lento mas firme."),
 ("🏠", "Casa", "Estabilidade, um lar novo ou a casa que se arruma."),
 ("⭐", "Estrela", "Sorte e proteção, um desejo que se aproxima."),
 ("🌙", "Lua", "Intuição, mudanças, coisas que ainda estão escondidas."),
 ("🪜", "Escada", "Subir na vida, promoção, um passo de cada vez."),
 ("🐦", "Pássaro", "Notícias que chegam, liberdade, uma mensagem."),
 ("🔑", "Chave", "Uma porta que se abre, a solução de um problema."),
 ("✝️", "Cruz", "Um peso a carregar ou uma prova. Não é sinal de desgraça: pede fé e paciência."),
 ("⚱️", "Caixão ou forma fechada e escura", "A tradição antiga lia-o como luto. Hoje lê-se como um fim: de um ciclo, de um hábito, de uma fase."),
 ("〰️", "Fios soltos e confusos", "Dúvidas e pensamentos baralhados. A pergunta ainda não está madura: repita noutro dia."),
 ("💧", "Clara que fica no fundo, sem forma", "A resposta ainda não está pronta. Nada de mal: é um «espera»."),
]
faq = [
 ("O que é a ovomancia?", "É a arte de adivinhar pelo ovo. O nome junta o latim «ovum» (ovo) com o grego «manteia» (adivinhação). Também se chama oomancia. A forma mais conhecida é pôr a clara de um ovo num copo de água e ler a figura que ela forma."),
 ("Qual é a diferença entre ovomancia e limpeza com ovo?", "Na limpeza com ovo, passa-se o ovo inteiro pelo corpo para tirar energias pesadas e depois lê-se o copo. Na ovomancia de São João usa-se só a clara, para fazer uma pergunta sobre o futuro: amor, viagem, casamento."),
 ("Porque se faz na noite de São João?", "É a noite mais curta do ano, perto do solstício de verão, e desde sempre foi tida como uma noite em que o véu entre o mundo e o futuro fica mais fino. Por isso juntaram-se nela as sortes do amor: a clara do ovo, a alcachofra queimada, as fogueiras."),
 ("Posso fazer a leitura da clara noutra altura do ano?", "Pode. A tradição prefere a noite de 23 para 24 de junho, mas muitas pessoas fazem-na na passagem de ano, no dia de Santo António ou quando têm uma pergunta importante. O que conta é a calma e a intenção."),
 ("A clara formou um barco. Vou viajar?", "Na tradição, o barco é o sinal mais claro de viagem ou de mudança. Pode ser uma viagem longa, uma mudança de terra ou de casa. Repare no tamanho e se as velas parecem abertas: velas abertas são caminho livre."),
 ("E se não vir forma nenhuma?", "Acontece muitas vezes. A tradição diz que a pergunta ainda não está madura ou que a resposta depende de si. Repita noutro dia, com outro ovo e a pergunta mais clara."),
 ("A ovomancia adivinha mesmo o futuro?", "É uma tradição popular e simbólica, passada de avós para netos. Vale como espelho do que sente e deseja, não como certeza. Para decisões importantes, uma consulta com calma ajuda a ver o caminho com mais clareza."),
]
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "Article", "headline": tit, "description": desc, "image": [OG] + [SITE + IMG(n) for n in range(1, 6)], "inLanguage": "pt",
     "author": {"@type": "Person", "name": "Mestre Alberto", "url": SITE + "/sobre"},
     "publisher": {"@type": "Organization", "name": "Genial Tarot", "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + "/og-image.jpg"}},
     "mainEntityOfPage": URL},
    {"@type": "HowTo", "name": "Como fazer a leitura da clara do ovo no copo de água", "image": SITE + IMG(2),
     "step": [{"@type": "HowToStep", "position": i + 1, "text": p} for i, p in enumerate(PASSOS)]},
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Benzimentos", "item": SITE + "/benzimentos"},
        {"@type": "ListItem", "position": 3, "name": "Ovomancia", "item": URL}]},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]}]}

modelo = open("cuspide-dos-signos.html", encoding="utf-8").read()
cab = modelo[:modelo.index("</header>") + len("</header>")]
rod = modelo[modelo.index("<footer"):]
rod = re.sub(r'<script>(?:(?!</script>).)*?getElementById\("bt"\).*?</script>\n?', "", rod, flags=re.S)   # 12/12: o script da calculadora da cúspide vinha no molde e dava erro (sem #bt)
cab = re.sub(r"<title>.*?</title>", f"<title>{E(tit)}</title>", cab, count=1, flags=re.S)
for attr, val in (('name="description"', desc), ('property="og:title"', tit), ('property="og:description"', desc),
                  ('name="twitter:title"', tit), ('name="twitter:description"', desc), ('property="og:url"', URL), ('property="og:image"', OG)):
    cab = re.sub(r'(<meta\s+' + attr + r'\s+content=")[^"]*(")', lambda mm: mm.group(1) + E(val) + mm.group(2), cab, count=1)
cab = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda mm: mm.group(1) + URL + mm.group(2), cab, count=1)
cab = re.sub(r'<meta property="og:image:(?:alt|width|height)"[^>]*>\n?', "", cab)
cab = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>\n?', "", cab, flags=re.S)
EST = """<style>
ol.passos li{margin:.5rem 0}
.ov-fig{margin:1.2rem auto;max-width:920px;border-radius:1.2rem;overflow:hidden;border:1px solid var(--borda);box-shadow:0 18px 50px oklch(0.10 0.05 270 / .6)}
.ov-fig img{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover}
.ov-fig figcaption{padding:.6rem 1rem;font-family:var(--serifa);font-style:italic;color:var(--suave);background:oklch(0.20 0.06 270 / .8);text-align:center}
.ov-heroi img{aspect-ratio:16/9}
.formas{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:.8rem;margin-top:1rem}
.formas div{background:var(--vidro);border:1px solid var(--borda);border-radius:1rem;padding:.8rem 1rem}
.formas b{display:block;color:var(--ouro);font-family:var(--titulo);font-size:1.02rem;margin-bottom:.25rem}
.formas span.e{font-size:1.7rem;display:block;margin-bottom:.2rem}
.formas p{margin:0;font-size:.97rem;color:var(--lavanda)}
.ov-duas{display:grid;grid-template-columns:1fr 1fr;gap:1rem;align-items:center} @media(max-width:720px){.ov-duas{grid-template-columns:1fr}}
.ov-duas .ov-fig{margin:0}
section.cartao{border:1px solid oklch(0.82 0.12 85 / .75);border-radius:1.3rem;
 box-shadow:inset 2px 2px 0 oklch(0.96 0.07 90 / .35),inset -2px -3px 0 oklch(0.30 0.08 60 / .55),
 inset 0 0 0 6px oklch(0.24 0.07 285 / .55),inset 0 0 0 7px oklch(0.78 0.12 85 / .45),
 0 0 0 3px oklch(0.30 0.08 285),0 0 0 4px oklch(0.70 0.12 80 / .85),
 0 6px 0 4px oklch(0.42 0.09 70 / .9),0 18px 38px oklch(0.08 0.05 270 / .7);
 transition:transform .25s ease,box-shadow .25s ease}
section.cartao:hover{transform:translateY(-3px)}
.formas div{border:1px solid oklch(0.82 0.12 85 / .6);
 box-shadow:inset 1px 1px 0 oklch(0.96 0.07 90 / .35),inset -1px -2px 0 oklch(0.30 0.08 60 / .6),
 0 4px 0 oklch(0.42 0.09 70 / .85),0 10px 20px oklch(0.08 0.05 270 / .6);
 transition:transform .2s ease}
.formas div:hover{transform:translateY(-2px)}
@media(prefers-reduced-motion:reduce){section.cartao,.formas div{transition:none}section.cartao:hover,.formas div:hover{transform:none}}
</style>"""
cab = cab.replace("</head>", '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False) + "\n</script>\n" + EST + "\n</head>", 1)
fig = lambda n, alt, leg, cls="": f'<figure class="ov-fig {cls}"><img src="{IMG(n)}" alt="{E(alt)}" width="1536" height="1024" loading="{"eager" if n == 1 else "lazy"}" decoding="async"><figcaption>{E(leg)}</figcaption></figure>'
corpo = f"""
  <section class="heroi">
    <h1><span class="az">Ovomancia</span></h1>
    <p class="sub">A leitura do ovo: o que a clara mostra no copo de água, a tradição da noite de São João e o significado de cada forma.</p>
  </section>
  {fig(1, "Ovo branco sobre veludo roxo ao lado de um copo de água e de uma vela acesa", "O ovo, símbolo da vida que ainda não nasceu, é dos oráculos mais antigos.", "ov-heroi")}
  <section class="cartao texto"><h2>O que é a ovomancia</h2>
    <p>Ovomancia, ou oomancia, é a arte de adivinhar pelo ovo. O nome junta o latim <i>ovum</i>, ovo, ao grego <i>manteia</i>, adivinhação. Em quase todas as culturas o ovo é o símbolo do começo: tem dentro uma vida que ainda não se vê. Por isso, diz a tradição, também guarda o que ainda está para vir.</p>
    <p>A forma mais conhecida em Portugal e no Brasil é simples: parte-se um ovo, deita-se a clara num copo com água e espera-se. A clara ganha forma, como uma nuvem dentro do vidro, e quem sabe ler vê nessa figura uma resposta.</p>
    <p>A ovomancia tem uma irmã: a <a href="/limpeza-com-ovo">limpeza com ovo</a>, em que o ovo inteiro passa pelo corpo para tirar o que pesa e depois se lê o copo. Aqui falamos da leitura para perguntar ao futuro.</p></section>
  <section class="cartao texto"><h2>Uma tradição com milhares de anos</h2>
    <div class="ov-duas"><div>
    <p>Já na Antiguidade se liam os ovos. Os gregos e os romanos observavam-nos para tirar presságios, e conta-se que Lívia, mulher do imperador Augusto, chocou um ovo no próprio colo para saber se o filho que esperava seria rapaz.</p>
    <p>Na Europa a prática atravessou a Idade Média nas mãos das mulheres do campo, das benzedeiras e das avós. Chegou ao Brasil com os portugueses e misturou-se com as tradições de lá. Ainda hoje, em muitas aldeias, há quem guarde o costume de pôr o copo à janela.</p></div>
    {fig(4, "Mãos de uma senhora a partir um ovo para um copo de água, com velas e ervas na mesa", "O saber passou de avós para netas, à volta da mesa da cozinha.")}</div></section>
  <section class="cartao texto"><h2>A clara de ovo na noite de São João</h2>
    {fig(3, "Copo com ovo à janela de uma casa antiga numa noite de lua cheia de São João", "Na noite de 23 para 24 de junho, o copo fica à janela, ao sereno.")}
    <p>A noite de São João, de 23 para 24 de junho, é a noite mais curta do ano e, desde sempre, a noite das sortes do amor. Nela juntam-se as fogueiras, a alcachofra queimada que volta a florir e o copo com a clara do ovo.</p>
    <p>À meia-noite, as raparigas deitavam a clara num copo de água e deixavam-no à janela, ao sereno, até de manhã. Ao nascer do sol, olhavam o copo: um barco era viagem ou emigração, uma igreja era casamento, um anel era noivado. Muitas famílias portuguesas guardam histórias de avós que «viram o navio» no copo antes de partirem para França ou para o Brasil.</p></section>
  <section class="cartao texto"><h2>Como fazer a leitura da clara no copo</h2>
    {fig(2, "Ovo a formar fios e bolhas dentro de um copo de água iluminado por uma vela", "Dentro da água, o ovo ganha forma: fios, bolhas, pequenas torres.")}
    <ol class="passos">{"".join(f"<li>{E(p)}</li>" for p in PASSOS)}</ol>
    <p>Faça-o com calma e sem medo. A leitura é um momento de pergunta e de escuta, não de susto.</p></section>
  <section class="cartao texto"><h2>O que significa cada forma no copo</h2>
    <p>Estas são as leituras mais repetidas na tradição portuguesa e brasileira. Olhe para a figura como um todo e deixe a primeira impressão falar.</p>
    {fig(5, "Três copos de água com o ovo a formar um barco, uma igreja e fios soltos", "Barco, igreja e fios soltos: três figuras que a tradição lê de maneira muito diferente.")}
    <div class="formas">{"".join(f'<div><span class="e">{e}</span><b>{E(a)}</b><p>{E(b)}</p></div>' for e, a, b in FORMAS)}</div></section>
  <section class="cartao texto"><h2>Dicas para ler melhor</h2>
    <p>Use sempre um copo liso e transparente, e olhe-o contra uma luz suave, de vários lados. A mesma figura pode parecer outra coisa vista de cima.</p>
    <p>Faça uma pergunta de cada vez e escreva-a num papel antes de começar. Se a figura não disser nada, não force: a resposta pode não estar pronta.</p>
    <p>O que vê no copo é um símbolo, não uma sentença. Para perguntas que pesam, como o amor, o dinheiro ou um caminho a escolher, uma <a href="/consulta-de-tarot">consulta de Tarot</a> ajuda a ver o quadro completo com mais clareza.</p></section>
  <section class="cartao texto"><h2>Perguntas frequentes</h2>{"".join(f"<h3>{E(q)}</h3><p>{E(r)}</p>" for q, r in faq)}</section>
  <section class="cartao" style="text-align:center"><h2>Para continuar</h2><div class="ligas"><a href="/limpeza-com-ovo">🥚 Limpeza com ovo</a><a href="/benzimentos">🙏 Benzimentos</a><a href="/banho-de-ervas">🌿 Banho de ervas</a><a href="/rituais">🕯️ Rituais</a></div></section>
"""
open(f"{SLUG}.html", "w", encoding="utf-8").write(cab + corpo + rod)
CART = ('<!-- ovomancia -->\n<section class="cartao" style="text-align:center;max-width:760px;margin:1.5rem auto"><h2>🔮 Ovomancia</h2>'
        '<div class="ligas"><a href="/ovomancia">A leitura da clara do ovo no copo e o significado de cada forma</a></div></section>\n<!-- /ovomancia -->\n')
for f in ("limpeza-com-ovo.html", "benzimentos.html"):
    t = open(f, encoding="utf-8").read(); a = t
    t = re.sub(r"<!-- ovomancia -->.*?<!-- /ovomancia -->\n?", "", t, flags=re.S)
    i = t.find('<section class="faq-genial"')
    if i < 0: i = t.rfind("<footer")
    if i > 0: t = t[:i] + CART + t[i:]
    if t != a: open(f, "w", encoding="utf-8").write(t)
print("ovomancia: ok")
