#!/usr/bin/env python3
"""Tarot do Dia (/tarot-do-dia) — 16/12/2026, pedido dele: uma carta por signo, endereço FIXO, renovada todos os dias.
Faz dois ficheiros: tarot-do-dia-dados.js (as 78 cartas + a tiragem, lido pelo worker.js) e tarot-do-dia.html (a moldura).
Quem escreve as 12 cartas no HTML é o worker (tarotDoDiaNoHtml), à meia-noite de Portugal. Textos: tarot-do-dia-textos.py.
A tiragem: em cada bloco de 6 dias as 78 cartas baralham-se uma vez (a semente é o número do bloco) e cada dia gasta 12;
por isso nenhuma carta se repete dentro do bloco, e toda a gente vê as mesmas. Correr: python3 gerar-tarot-do-dia.py"""
import html, json, os, re
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
ns = {}; exec(open("tarot-do-dia-textos.py", encoding="utf-8").read(), ns)
T = {l.split("|")[0]: l.split("|")[1:] for l in ns["TEXTOS"].strip().split("\n")}
BAR = json.load(open("cartas-dia.json", encoding="utf-8"))
assert len(BAR) == 78 and set(T) == {x["s"] for x in BAR}
CARTAS = [[x["s"], x["n"], x["i"], x["c"], *T[x["s"]]] for x in BAR]
for x in BAR: assert os.path.exists(x["i"].strip("/")) and os.path.exists(x["s"] + ".html"), x["s"]

JS = """// Tarot do Dia — GERADO por gerar-tarot-do-dia.py (não editar à mão). Lido pelo worker.js.
const CARTAS = %s;
const N = ["Carneiro (Áries)","Touro","Gémeos (Gêmeos)","Caranguejo (Câncer)","Leão","Virgem","Balança (Libra)","Escorpião","Sagitário","Capricórnio","Aquário","Peixes"];
const SL = ["carneiro","touro","gemeos","caranguejo","leao","virgem","balanca","escorpiao","sagitario","capricornio","aquario","peixes"];
// o elemento do signo e o naipe da carta (tradição: Paus fogo, Ouros terra, Espadas ar, Copas água)
const EL = ["fogo", "terra", "ar", "água"], NAIPE = { paus: 0, ouros: 1, espadas: 2, copas: 3 };
const PAR = [
  ["Paus é fogo, o seu elemento: a vontade vem com força.", "Ouros é terra: dá chão e paciência ao seu fogo.", "Espadas é ar: alimenta o seu fogo, por isso meça as palavras.", "Copas é água: acalma o seu fogo e pede ternura."],
  ["Paus é fogo: aquece a sua terra e tira-a da rotina.", "Ouros é terra, o seu elemento: está em terreno conhecido.", "Espadas é ar: traz ideias novas à sua terra firme.", "Copas é água: rega a sua terra e faz crescer os afetos."],
  ["Paus é fogo: dá ação às suas ideias.", "Ouros é terra: pede que ponha a ideia em prática.", "Espadas é ar, o seu elemento: a cabeça está desperta.", "Copas é água: pede que sinta antes de explicar."],
  ["Paus é fogo: dá coragem à sua sensibilidade.", "Ouros é terra: dá margens e segurança ao que sente.", "Espadas é ar: ajuda a pôr em palavras o que sente.", "Copas é água, o seu elemento: confie no que sente."]];
const MAIOR = ["Saiu um Arcano Maior, uma das cartas de mais peso do baralho: para o seu fogo, o assunto do dia é importante.", "Saiu um Arcano Maior, uma das cartas de mais peso do baralho: para a sua terra, é dia de olhar mais longe.",
  "Saiu um Arcano Maior, uma das cartas de mais peso do baralho: para o seu ar, há uma lição a entender.", "Saiu um Arcano Maior, uma das cartas de mais peso do baralho: para a sua água, o tema toca fundo."];
export function tiragem(iso) {
  const t = baralha(iso), ontem = new Date(Date.parse(iso + "T12:00:00Z") - 864e5).toISOString().slice(0, 10);
  if (Math.floor(Date.parse(iso + "T12:00:00Z") / 864e5) %% 6 === 0) {   // na viragem do bloco: nenhum signo repete a carta de ontem
    const a = baralha(ontem);
    for (let v = 0; v < 12 && t.some((c, s) => c === a[s]); v++) t.push(t.shift());
  }
  return t;
}
function baralha(iso) {
  const dia = Math.floor(Date.parse(iso + "T12:00:00Z") / 864e5), bloco = Math.floor(dia / 6), k = dia - bloco * 6;
  let s = (bloco * 2654435761) >>> 0;
  const r = () => { s = (s + 0x6D2B79F5) >>> 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const o = [...CARTAS.keys()];
  for (let i = o.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [o[i], o[j]] = [o[j], o[i]]; }
  return o.slice(k * 12, k * 12 + 12);
}
export function tarotDoDiaHtml(iso) {
  const t = tiragem(iso);
  const cartoes = t.map((c, s) => {
    const [slug, nome, img, pal, dia, tra, con] = CARTAS[c], e = s %% 4, m = slug.match(/-de-(paus|ouros|espadas|copas)$/);
    return `<article class="td" id="${SL[s]}"><a class="td-c" href="/${slug}"><img src="${img}" alt="${nome}, a carta do tarot de ${N[s]}" width="120" height="204" loading="${s < 2 ? "eager" : "lazy"}" decoding="async"></a><div class="td-t"><h3><img src="/signos/${String(s).padStart(2, "0")}.webp" alt="" width="40" height="40" loading="lazy">${N[s]}</h3><p class="td-n"><a href="/${slug}">${nome}</a><small>${pal}</small></p><p>${dia}</p><p><b>Trabalho e dinheiro:</b> ${tra}</p><p class="td-e">${m ? PAR[e][NAIPE[m[1]]] : MAIOR[e]}</p><p class="td-k"><b>👉 Conselho</b> ${con}</p><p class="td-l"><a href="/amor-do-dia">💕 A carta do amor</a> · <a href="/signo/${SL[s]}">O horóscopo de hoje</a></p></div></article>`;
  }).join("");
  const resumo = t.map((c, s) => `<li><a href="#${SL[s]}"><b>${N[s]}</b>: ${CARTAS[c][1]}</a></li>`).join("");
  return { cartoes, resumo, nomes: t.map((c, s) => [N[s], CARTAS[c][1]]) };
}
""" % json.dumps(CARTAS, ensure_ascii=False, separators=(",", ":"))
open("tarot-do-dia-dados.js", "w", encoding="utf-8").write(JS)

# ── a moldura, com o estilo da página irmã (amor-do-dia.html) ──
URL = "https://genialtarot.com/tarot-do-dia"
TIT = "Tarot do Dia: a carta de hoje para os 12 signos"
DESC = "Tarot do dia grátis: a carta de hoje para cada um dos 12 signos, com a mensagem, o trabalho, o dinheiro e um conselho do Mestre Alberto. Muda à meia-noite."
FAQ = [
 ("O que é o tarot do dia?", "É uma carta do Tarot para cada signo, com a mensagem do dia, uma palavra sobre trabalho e dinheiro e um conselho simples. As 78 cartas do baralho entram na tiragem e cada signo recebe uma carta diferente."),
 ("A que horas muda o tarot do dia?", "À meia-noite de Portugal. No Brasil, pela hora de Brasília, são 21 horas do dia anterior no inverno português e 20 horas no verão. A data da tiragem está sempre no topo da página."),
 ("Como são tiradas as cartas do dia?", "O baralho é baralhado pelo site, com as 78 cartas, e a tiragem é a mesma para toda a gente. Ao longo de cada ciclo de seis dias nenhuma carta se repete. Não é uma consulta pessoal: é uma leitura simbólica para o signo."),
 ("Devo ler a carta do meu signo ou do Ascendente?", "Pode ler as duas. A do signo solar fala do tema do dia e a do Ascendente mostra a forma como o dia lhe chega. Se não sabe o seu Ascendente, pode calculá-lo grátis no site."),
 ("E se me sair uma carta difícil, como A Morte ou A Torre?", "Não é um mau agouro. A Morte fala do fim de um ciclo e A Torre de uma verdade que aparece. Leia o conselho da carta: ele diz por onde pegar no assunto."),
]
LD = {"@context": "https://schema.org", "@graph": [
 {"@type": "WebPage", "name": TIT, "description": DESC, "url": URL, "inLanguage": "pt", "isPartOf": {"@type": "WebSite", "name": "Genial Tarot", "url": "https://genialtarot.com/"}, "author": {"@type": "Person", "name": "Mestre Alberto", "url": "https://genialtarot.com/sobre"}},
 {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": "https://genialtarot.com/"}, {"@type": "ListItem", "position": 2, "name": "Tarot", "item": "https://genialtarot.com/tarot"}, {"@type": "ListItem", "position": 3, "name": "Tarot do Dia", "item": URL}]},
 {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in FAQ]}]}
E = html.escape
m = open("amor-do-dia.html", encoding="utf-8").read()
cab = m[:m.index("</head>")]
cab = re.sub(r'<script type="application/ld\+json".*?</script>\n?', "", cab, flags=re.S)
cab = re.sub(r"<!-- img-destaque-css.*?-->|<!-- img-destaque:inicio -->.*?<!-- img-destaque:fim -->\n?", "", cab, flags=re.S)
cab = re.sub(r"<title>.*?</title>", f"<title>{E(TIT)}</title>", cab, count=1, flags=re.S)
cab = re.sub(r'(<meta name="description" content=")[^"]*', lambda x: x[1] + E(DESC), cab, count=1)
cab = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda x: x[1] + E(TIT), cab, count=1)
cab = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda x: x[1] + E(DESC), cab, count=1)
cab = cab.replace("https://genialtarot.com/amor-do-dia", URL).replace('href="favicon.ico"', 'href="/favicon.ico"').replace("/* ============ O Amor do Dia — uma carta do Tarot por signo", "/* ============ Tarot do Dia (estilo do Amor do Dia)")
CSS = """<style>
.td-g{display:grid;gap:1.1rem;grid-template-columns:repeat(auto-fit,minmax(min(100%,27rem),1fr))}
.td{display:grid;grid-template-columns:7.5rem 1fr;gap:1rem;align-items:start;border-radius:1.2rem;padding:1.1rem;background:oklch(0.20 0.07 300/.85);border:1px solid var(--borda);scroll-margin-top:1rem}
.td:target{outline:2px solid var(--ouro)}
.td-c img{width:7.5rem;height:auto;border-radius:.6rem;border:1px solid oklch(0.85 0.13 88/.5);box-shadow:0 8px 22px #0009;display:block}
.td h3{display:flex;align-items:center;gap:.5rem;font-family:var(--titulo);font-size:1.2rem;margin:0 0 .3rem}.td h3 img{border-radius:50%}
.td p{margin:0 0 .55rem;font-size:1rem;line-height:1.5}
.td-n a{color:var(--ouro);font-weight:800;font-size:1.08rem;text-decoration:none}.td-n small{display:block;color:var(--suave);font-size:.84rem}
.td-e{color:var(--suave);font-size:.93rem!important}
.td-k{padding:.6rem .8rem;border-radius:.8rem;background:oklch(0.85 0.13 88/.1);border:1px solid oklch(0.85 0.13 88/.35)}.td-k b{color:var(--ouro)}
.td-l{font-size:.88rem!important}
.td-r{list-style:none;padding:0;margin:0 0 1.4rem;display:grid;gap:.45rem;grid-template-columns:repeat(auto-fit,minmax(13.5rem,1fr))}
.td-r a{display:block;text-decoration:none;color:var(--texto);border:1px solid var(--borda);background:var(--vidro);border-radius:.8rem;padding:.5rem .8rem;font-size:.92rem}.td-r a:hover{border-color:var(--ouro)}
.ligas{display:flex;flex-wrap:wrap;gap:.5rem;justify-content:center;margin:1rem 0}.ligas a{text-decoration:none;font-weight:700;color:var(--texto);border:1px solid var(--borda);background:var(--vidro);border-radius:999px;padding:.5rem 1rem}
.td-x h2{text-align:left;margin-top:1.2rem}.td-x h3{margin:1rem 0 .3rem;font-size:1.08rem}
@media(max-width:600px){.td-r{grid-template-columns:1fr 1fr}.td-r a{font-size:.82rem;padding:.45rem .6rem;height:100%}.td-r b{display:block}}
@media(max-width:430px){.td{grid-template-columns:5.4rem 1fr;gap:.8rem;padding:.9rem}.td-c img{width:5.4rem}}
</style>
"""
cab += '<script type="application/ld+json">\n' + json.dumps(LD, ensure_ascii=False) + "\n</script>\n" + CSS + "</head>\n"
topo = m[m.index("<body>"):m.index('<section class="heroi">')]
corpo = f"""<section class="heroi">
    <div><span class="selo">🃏 Uma carta por signo ✦</span></div>
    <h1>Tarot do <span class="lil">Dia</span></h1>
    <p class="sub">A carta de hoje para cada um dos 12 signos, com a mensagem do dia, o trabalho, o dinheiro e um conselho.</p>
  </section>
  <section class="cartao">
    <div class="nav-dia"><div class="data" id="td-data"><small>Hoje</small>A carta do seu signo</div></div>
    <ul class="td-r" id="td-resumo"><li><a href="/tarot-do-dia">As cartas de hoje estão a ser baralhadas. Abra de novo dentro de instantes.</a></li></ul>
    <h2>As 12 cartas de hoje</h2>
    <div class="td-g" id="td-cartas"></div>
  </section>
  <section class="cartao chamada">
    <h2>E a carta <span class="lil">só para si</span>?</h2>
    <p>Esta tiragem é para o signo inteiro. Para a sua pergunta, tire as suas cartas grátis ou fale com o Mestre Alberto.</p>
    <div class="botoes"><a class="btn" href="/tarot-gratis">🃏 Tirar as minhas cartas</a><a class="btn ouro" href="/consulta-de-tarot-online">📞 Consulta com o Mestre</a></div>
  </section>
  <section class="cartao td-x">
    <h2>Como ler o tarot do dia</h2>
    <p>Comece pela carta do seu signo e repare primeiro na imagem: o que lhe chama a atenção? Depois leia a mensagem e escolha uma situação de hoje a que ela se possa aplicar. O conselho é curto de propósito, para o levar consigo durante o dia.</p>
    <p>Os <a href="/arcanos">Arcanos Maiores</a> falam dos grandes temas. Os quatro naipes falam do dia a dia: Paus da vontade, Copas dos sentimentos, Espadas das ideias e Ouros da vida prática. Toque em qualquer carta para ler o significado completo.</p>
    <p>Se quer ser você a escolher a carta, veja <a href="/tiragem-carta-do-dia">como tirar a carta do dia</a> em casa. E para saber o que o céu traz ao seu signo, há o <a href="/horoscopo-do-dia">horóscopo do dia</a>.</p>
    <h2>Perguntas frequentes</h2>
    {"".join(f"<h3>{E(q)}</h3><p>{E(r)}</p>" for q, r in FAQ)}
  </section>
  <section class="cartao" style="text-align:center"><h2>Para continuar</h2><div class="ligas"><a href="/amor-do-dia">💕 O Amor do Dia</a><a href="/horoscopo-do-dia">🔮 Horóscopo de hoje</a><a href="/horoscopo-de-amanha">🌙 Horóscopo de amanhã</a><a href="/carta-da-semana">🗓️ Carta da Semana</a><a href="/tiragem-sim-ou-nao">⚖️ Sim ou não</a><a href="/ascendente">♈︎ O meu Ascendente</a><a href="/loja">🛍️ Loja</a></div></section>
  <p class="fonte">Tiragem simbólica com as 78 cartas do baralho do Mestre Alberto, igual para todos e renovada à meia-noite de Portugal. Serve para inspirar o dia e não substitui aconselhamento profissional.</p>
</div>
"""
rod = m[m.index("<footer>"):]
a, b = rod.index("<script>\n/* comum às páginas novas"), rod.index("<script>\n/* 🎵")   # fora: o fuso e a tiragem do Amor do Dia
rod = rod[:a] + rod[b:]
rod = rod.replace('new Audio("ambient.mp3")', 'new Audio("/ambient.mp3")')
open("tarot-do-dia.html", "w", encoding="utf-8").write(cab + topo + corpo + rod)
print("tarot-do-dia:", len(CARTAS), "cartas ·", os.path.getsize("tarot-do-dia-dados.js") // 1024, "KB de dados")
