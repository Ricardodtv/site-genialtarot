#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cigano-iniciantes.py — 09/12/2026, pedido dele («mede os 5…»), ideia tirada do programa de uma feira esotérica de
São Paulo, sem falar da feira.

Medido a 09/12 (autocomplete Google/YouTube, BR e PT): 62 sugestões — «baralho cigano para iniciantes (pdf, livro,
qual comprar, significado)», «como ler baralho cigano (com baralho normal, 3/5/9 cartas)», «baralho cigano como jogar
(para si mesmo)», «aprender baralho cigano», «baralho cigano ou tarot para iniciantes».

O /tarot-cigano já ensina a tiragem de 3, as combinações e a Mesa Real; o /curso-baralho-cigano tem a lista de espera.
Esta página é o CAMINHO do iniciante: as 36 cartas em 7 famílias (aprender sem decorar, com as imagens do Baralho
Cigano GT e ligação às 36 páginas), cartas de sim/não (de cartas-ciganas-textos.json), as cartas no baralho normal
(os naipes do jogo de 36 cartas), 7 dias para começar, que baralho escolher. Cartões em /tarot-cigano e
/curso-baralho-cigano (marcadores <!-- cigano-iniciantes -->). Idempotente. Corre no fim do gerar-signos.py."""
import os, re, json, html, unicodedata
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
E = lambda x: html.escape(str(x), quote=True)
SITE = "https://genialtarot.com"; SLUG = "baralho-cigano-para-iniciantes"; URL = f"{SITE}/{SLUG}"
T = {int(c["n"]): c for c in json.load(open("cartas-ciganas-textos.json", encoding="utf-8"))}
PAG = {int(f[15:17]): f[:-5] for f in os.listdir(".") if re.fullmatch(r"baralho-cigano-\d\d-[a-z0-9-]+\.html", f)}
IMG = {int(f[:2]): f for f in os.listdir("cartas-ciganas") if re.fullmatch(r"\d\d-.+\.webp", f)}
assert len(T) == len(PAG) == len(IMG) == 36, (len(T), len(PAG), len(IMG))
nome = lambda n: T[n]["nome"]
# As cartas no baralho de jogar de 36 cartas (do 6 ao Ás), como vêm impressas no Lenormand tradicional.
NAIPE = {1: "9 ♥", 2: "6 ♦", 3: "10 ♠", 4: "Rei ♥", 5: "7 ♥", 6: "Rei ♣", 7: "Dama ♣", 8: "9 ♦", 9: "Dama ♠", 10: "Valete ♦",
         11: "Valete ♣", 12: "7 ♦", 13: "Valete ♠", 14: "9 ♣", 15: "10 ♣", 16: "6 ♥", 17: "Dama ♥", 18: "10 ♥", 19: "6 ♠", 20: "8 ♠",
         21: "8 ♣", 22: "Dama ♦", 23: "7 ♣", 24: "Valete ♥", 25: "Ás ♣", 26: "10 ♦", 27: "7 ♠", 28: "Ás ♥", 29: "Ás ♠", 30: "Rei ♠",
         31: "Ás ♦", 32: "8 ♥", 33: "8 ♦", 34: "Rei ♦", 35: "9 ♠", 36: "6 ♣"}
assert len(set(NAIPE.values())) == 36
FAM = [
 ("👤 As pessoas", [28, 29, 13, 15, 18], "Quem entra na história: o Cigano e a Cigana (o consulente e o par), a Criança, o Urso (alguém forte, uma chefia) e o Cão (o amigo fiel)."),
 ("💨 A rapidez e as notícias", [1, 3, 12, 17, 27], "Tudo o que se mexe e traz recados: o Cavaleiro, o Navio, os Pássaros, a Cegonha e a Carta. Quando saem muitas destas, as coisas andam depressa."),
 ("❤️ O amor e os laços", [24, 25, 9, 30], "O Coração (o sentimento), o Anel (o compromisso), o Buquê (a alegria e o presente) e os Lírios (a paz e a maturidade)."),
 ("💰 O dinheiro e o trabalho", [34, 14, 35], "Os Peixes (o dinheiro e o negócio), a Raposa (o emprego, mas também a esperteza) e a Âncora (a estabilidade)."),
 ("✨ A luz e a sorte", [2, 16, 31, 32, 33], "As cartas que abrem portas: o Trevo, a Estrela, o Sol, a Lua e a Chave. Ao lado de uma carta difícil, suavizam-na."),
 ("⚠️ Os alertas", [6, 7, 8, 10, 11, 21, 23, 36], "As Nuvens, a Serpente, o Caixão, a Foice, o Chicote, a Montanha, os Ratos e a Cruz. Não são castigos: avisam onde ter cuidado."),
 ("🏠 Os lugares e os caminhos", [4, 5, 19, 20, 22, 26], "A Casa, a Árvore, a Torre, o Jardim, os Caminhos e o Livro: onde a história se passa e as escolhas que pede."),
]
assert sorted(n for _, l, _ in FAM for n in l) == list(range(1, 37))
SN = {r: [n for n in range(1, 37) if T[n]["sim_nao"]["resposta"] == r] for r in ("Sim", "Não", "Depende")}
DIAS = [
 ("Dia 1", "Baralhe as 36 cartas e olhe para elas devagar, uma a uma, sem ler nada. Repare no que cada imagem lhe diz."),
 ("Dia 2", "Separe as pessoas e as cartas de rapidez. Leia a página de cada uma."),
 ("Dia 3", "Separe o amor, o dinheiro e a luz. Repare que são as cartas que «ajudam»."),
 ("Dia 4", "Separe os alertas e os lugares. Leia cada alerta como um conselho, não como um medo."),
 ("Dia 5", "Tire uma carta por dia, de manhã, com a pergunta «o que preciso de saber hoje?». À noite, veja o que ela quis dizer."),
 ("Dia 6", "Tire duas cartas e leia-as como uma frase: a primeira é o assunto, a segunda diz como ele está."),
 ("Dia 7", "Faça a primeira tiragem de três cartas, como se explica no Tarot Cigano, sobre uma pergunta concreta."),
]
tit = "Baralho Cigano para iniciantes: aprenda as 36 cartas sem decorar"
desc = "Baralho Cigano para iniciantes: as 36 cartas em 7 famílias, as cartas de sim e de não, como ler com o baralho normal e 7 dias para começar a jogar."
faq = [
 ("Qual é o melhor Baralho Cigano para iniciantes?", "Um baralho de 36 cartas com imagens claras, o número de cada carta bem visível e as figuras de que goste de olhar. Evite, no início, baralhos muito artísticos onde é difícil reconhecer o símbolo."),
 ("Baralho Cigano ou Tarot: qual é melhor para começar?", "O Baralho Cigano costuma ser mais fácil: tem 36 cartas com imagens do dia a dia e responde de forma direta. O Tarot tem 78 cartas e fala mais do caminho interior. Muitas pessoas começam pelo Cigano e depois passam ao Tarot."),
 ("Posso jogar o Baralho Cigano para mim mesmo?", "Pode. Comece por uma carta por dia e por perguntas simples. O mais difícil é não ler o que se quer ver: se a resposta o deixar inquieto, deixe as cartas e volte no dia seguinte, sem repetir a pergunta."),
 ("Como se lê o Baralho Cigano com um baralho normal?", "Use só as cartas do 6 ao Ás (36 cartas). Cada uma corresponde a uma carta cigana: o 9 de copas é o Cavaleiro, o 6 de ouros é o Trevo, e assim por diante, como na tabela desta página."),
 ("Quanto tempo se demora a aprender?", "Em uma ou duas semanas já se reconhecem as 36 cartas e se fazem tiragens de três. Ler bem as combinações e a Mesa Real leva meses de prática, e cada leitura ensina alguma coisa."),
]
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "Article", "headline": tit, "description": desc, "image": f"{SITE}/cartas-ciganas/{IMG[1]}", "inLanguage": "pt",
     "author": {"@type": "Person", "name": "Mestre Alberto", "url": SITE + "/sobre"},
     "publisher": {"@type": "Organization", "name": "Genial Tarot", "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + "/og-image.jpg"}},
     "mainEntityOfPage": URL},
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Tarot Cigano", "item": SITE + "/tarot-cigano"},
        {"@type": "ListItem", "position": 3, "name": "Baralho Cigano para iniciantes", "item": URL}]},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]}]}

modelo = open("cuspide-dos-signos.html", encoding="utf-8").read()
cab = modelo[:modelo.index("</header>") + len("</header>")]
rod = modelo[modelo.index("<footer"):]
cab = re.sub(r"<title>.*?</title>", f"<title>{E(tit)}</title>", cab, count=1, flags=re.S)
for attr, val in (('name="description"', desc), ('property="og:title"', tit), ('property="og:description"', desc),
                  ('name="twitter:title"', tit), ('name="twitter:description"', desc), ('property="og:url"', URL), ('property="og:image"', f"{SITE}/cartas-ciganas/{IMG[1]}")):
    cab = re.sub(r'(<meta\s+' + attr + r'\s+content=")[^"]*(")', lambda mm: mm.group(1) + E(val) + mm.group(2), cab, count=1)
cab = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda mm: mm.group(1) + URL + mm.group(2), cab, count=1)
cab = re.sub(r'<meta property="og:image:(?:alt|width|height)"[^>]*>\n?', "", cab)
cab = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>\n?', "", cab, flags=re.S)
EST = """<style>
.fam-cartas{display:grid;grid-template-columns:repeat(auto-fill,minmax(4.3rem,1fr));gap:.55rem;margin:.6rem 0 .2rem}
.fam-cartas a{text-decoration:none;text-align:center;font-size:.8rem;color:var(--ouro)}
.fam-cartas img{width:100%;height:auto;border-radius:.5rem;box-shadow:0 4px 12px rgba(0,0,0,.35);display:block;margin-bottom:.2rem}
.sn a{white-space:nowrap} .naipes td{padding:.25rem .5rem}
</style>"""
cab = cab.replace("</head>", '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False) + "\n</script>\n" + EST + "\n</head>", 1)
lk = lambda n: f'<a href="/{PAG[n]}">{E(nome(n))}</a>'
def cartas(l): return '<div class="fam-cartas">' + "".join(
    f'<a href="/{PAG[n]}"><img src="/cartas-ciganas/{IMG[n]}" alt="Carta {n}, {E(nome(n))}, do Baralho Cigano GT" width="969" height="1624" loading="lazy" />{n} · {E(nome(n))}</a>' for n in l) + "</div>"
fams = "".join(f"<h3>{E(t)}</h3><p>{E(x)}</p>{cartas(l)}" for t, l, x in FAM)
naipes = "".join(f"<tr><td>{n}</td><td>{lk(n)}</td><td>{NAIPE[n]}</td></tr>" for n in range(1, 37))
corpo = f"""
  <section class="heroi">
    <h1><span class="az">Baralho Cigano para iniciantes</span></h1>
    <p class="sub">As 36 cartas aprendidas por famílias, sem decorar, e sete dias para começar a jogar.</p>
  </section>
  <section class="cartao texto"><h2>Por onde começar</h2>
    <p>O Baralho Cigano tem 36 cartas, cada uma com uma imagem do dia a dia: uma casa, um navio, um coração, uma nuvem. É essa a sua força para quem começa. Não precisa de decorar significados: a imagem já diz quase tudo. A Casa fala do lar, o Navio de viagens e mudanças, as Nuvens de dúvidas.</p>
    <p>O segredo é aprender as cartas por famílias. Em vez de 36 coisas soltas, ficam sete grupos que se reconhecem num relance. Toque em cada carta para ver o significado completo no amor, no trabalho e no sim ou não.</p></section>
  <section class="cartao texto"><h2>As 36 cartas em 7 famílias</h2>{fams}</section>
  <section class="cartao texto"><h2>As cartas de sim e as cartas de não</h2><p>Para uma pergunta de sim ou não, tire uma carta. Esta é a leitura de cada uma no site:</p>
    <p class="sn"><b>Sim:</b> {", ".join(lk(n) for n in SN["Sim"])}.</p>
    <p class="sn"><b>Não:</b> {", ".join(lk(n) for n in SN["Não"])}.</p>
    <p class="sn"><b>Depende</b> (leia a carta ao lado): {", ".join(lk(n) for n in SN["Depende"])}.</p></section>
  <section class="cartao texto"><h2>Sete dias para começar a jogar</h2><ul>{"".join(f"<li><b>{E(d)}.</b> {E(x)}</li>" for d, x in DIAS)}</ul>
    <p>Para o sétimo dia, a tiragem de três cartas, as combinações e a Mesa Real estão explicadas no <a href="/tarot-cigano">Tarot Cigano</a>, onde também pode tirar três cartas grátis.</p></section>
  <section class="cartao texto"><h2>Como ler o Baralho Cigano com um baralho normal</h2><p>Se ainda não tem um Baralho Cigano, pode começar com um baralho de jogar. Use só as cartas do 6 ao Ás, 36 ao todo. Cada uma corresponde a uma carta cigana:</p>
    <div style="overflow-x:auto"><table class="q-tab naipes"><thead><tr><th>N.º</th><th>Carta cigana</th><th>Baralho normal</th></tr></thead><tbody>{naipes}</tbody></table></div>
    <p>♥ copas · ♦ ouros · ♠ espadas · ♣ paus.</p></section>
  <section class="cartao texto"><h2>Que baralho escolher</h2><p>Para quem começa, o melhor baralho tem imagens claras, o número de cada carta bem visível e figuras de que goste de olhar. As cartas desta página são do <b>Baralho Cigano GT</b>, desenhado para o Genial Tarot. A primeira edição esgotou; na <a href="/loja">loja</a> pode deixar o contacto para ser avisado da nova edição.</p>
    <p>Para aprender com acompanhamento, o <a href="/curso-baralho-cigano">Curso de Baralho Cigano</a> do Mestre Alberto tem lista de espera. Se também quer aprender o Tarot, o <a href="/leia-o-tarot-sem-decorar">Leia o Tarot Sem Decorar</a> segue a mesma ideia de aprender pelas imagens.</p></section>
  <section class="cartao texto"><h2>Perguntas frequentes</h2>{"".join(f"<h3>{E(q)}</h3><p>{E(r)}</p>" for q, r in faq)}</section>
  <section class="cartao" style="text-align:center"><h2>Para continuar</h2><div class="ligas"><a href="/tarot-cigano">🔮 Tarot Cigano: tire 3 cartas</a><a href="/{PAG[1]}">🃏 Carta 1: o Cavaleiro</a><a href="/curso-baralho-cigano">🎓 Curso de Baralho Cigano</a><a href="/loja">🛍️ Baralho Cigano GT</a></div></section>
"""
open(f"{SLUG}.html", "w", encoding="utf-8").write(cab + corpo + rod)
CART = ('<!-- cigano-iniciantes -->\n<section class="cartao" style="text-align:center;max-width:760px;margin:1.5rem auto"><h2>🌱 Baralho Cigano para iniciantes</h2>'
        '<div class="ligas"><a href="/baralho-cigano-para-iniciantes">As 36 cartas em 7 famílias, sem decorar, e 7 dias para começar</a></div></section>\n<!-- /cigano-iniciantes -->\n')
for f in ("tarot-cigano.html", "curso-baralho-cigano.html"):
    t = open(f, encoding="utf-8").read(); a = t
    t = re.sub(r"<!-- cigano-iniciantes -->.*?<!-- /cigano-iniciantes -->\n?", "", t, flags=re.S)
    i = t.find("<!-- cartas-ciganas -->")
    if i < 0: i = t.find('<section class="faq-genial"')
    if i < 0: i = t.rfind("<footer")
    if i > 0: t = t[:i] + CART + t[i:]
    if t != a: open(f, "w", encoding="utf-8").write(t)
print("cigano-iniciantes: ok", {k: len(v) for k, v in SN.items()})
