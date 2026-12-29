#!/usr/bin/env python3
"""As páginas dos 12 signos (/signo/<nome>) e a montra /signos-do-zodiaco — 31/10/2026, pedido dele (SEO: «Signos»,
«Horóscopo», variantes por signo, com o nome de Portugal E do Brasil). Textos em signos-textos.json (POR APROVAR por ele:
enquanto APROVADO = True   # 31/10/2026: ele mandou abrir todas as variantes ao Google, as páginas saem com noindex e ficam fora do sitemap). O horóscopo de hoje de cada signo vem do
mesmo horoscopo-dia/AAAA-MM-DD.json da página Horóscopo do Dia. Correr: python3 gerar-signos.py"""
import json, os, re, html, glob
APROVADO = True   # 31/10/2026: ele mandou abrir todas as variantes ao Google
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
# 03/11/2026: os blocos «Veja também» postos à mão ou pelas rondas de SEO (<!-- dd/mm/aaaa: ligaç… -->) não se perdem
# quando este gerador reescreve a página — guardam-se aqui e voltam a entrar no fim (antes do <footer>)
_BLOCO = re.compile(r"<!-- \d\d/\d\d/\d{4}: liga[^>]*-->.*?</section>\n?", re.S)
_GUARDA = {}
for _f in glob.glob("*.html") + glob.glob("signo/*.html"):
    try: _b = _BLOCO.findall(open(_f, encoding="utf-8").read())
    except OSError: continue
    if _b: _GUARDA[_f] = _b
SITE = "https://genialtarot.com"
S = json.load(open("signos-textos.json", encoding="utf-8"))
SIGIMG = [f"signo-{x['slug']}.webp" for x in S]   # 02/11/2026 (SEO de imagens, pedido dele): nomes descritivos (os NN.webp ficam para os widgets)
ELEM = ["Fogo", "Terra", "Ar", "Água"]; MOD = ["cardinal", "fixo", "mutável"]
GLIFO = ["♈","♉","♊","♋","♌","♍","♎","♏","♐","♑","♒","♓"]
E = lambda t: html.escape(t, quote=True)
estilo = re.search(r"<style>.*?</style>", open("horoscopo-do-dia.html", encoding="utf-8").read(), re.S).group(0)
estilo = estilo.replace("</style>", """
.perfil { display: grid; gap: .5rem; grid-template-columns: repeat(auto-fit, minmax(10rem, 1fr)); margin: 1rem 0 0; }
.perfil div { background: var(--vidro); border: 1px solid var(--borda); border-radius: 1rem; padding: .6rem .8rem; text-align: center; }
.perfil b { display: block; font-size: .72rem; letter-spacing: .1em; text-transform: uppercase; color: var(--suave); }
.texto h2 { text-align: left; margin-top: 1.4rem; } .texto p { font-size: 1.05rem; }
.ligas { display: flex; flex-wrap: wrap; gap: .5rem; justify-content: center; margin: 1rem 0; }
.ligas a { text-decoration: none; font-weight: 700; color: var(--texto); border: 1px solid var(--borda); background: var(--vidro); border-radius: 999px; padding: .5rem 1rem; }
.ligas a:hover { border-color: var(--ouro); }
.video { position: relative; aspect-ratio: 16/9; max-width: 46rem; border-radius: 1rem; overflow: hidden; margin: .8rem auto 1.1rem; background: #000; cursor: pointer; border: 1px solid var(--borda); }
.video img { width: 100%; height: 100%; object-fit: cover; display: block; }
.video button { position: absolute; inset: 0; margin: auto; width: 4.4rem; height: 3.1rem; border: 0; border-radius: .9rem; background: #e01b1b; color: #fff; font-size: 1.5rem; cursor: pointer; box-shadow: 0 4px 18px #0008; }
.video:hover button { background: #ff2a2a; }
.video iframe { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; }
.video .vt { position: absolute; left: 0; right: 0; bottom: 0; padding: 1.4rem .9rem .6rem; background: linear-gradient(transparent, #000d); color: #fff; font-size: .92rem; font-weight: 700; text-align: left; }
.hoje .chave { font-family: var(--serifa); font-size: 1.3rem; color: var(--ouro); margin: .4rem 0; }
.cta { display: inline-block; margin-top: .8rem; text-decoration: none; font-weight: 800; color: oklch(0.22 0.06 270); background: var(--grad-ouro); border-radius: 999px; padding: .75rem 1.4rem; }
.doze { display: grid; gap: .8rem; grid-template-columns: repeat(auto-fit, minmax(14rem, 1fr)); }
.doze a { display: flex; gap: .8rem; align-items: center; text-decoration: none; color: var(--texto); background: oklch(0.20 0.06 272 / .88); border: 1px solid var(--borda); border-radius: 1.2rem; padding: .8rem 1rem; }
.doze a:hover { border-color: var(--ouro); } .doze img { width: 3.6rem; height: 3.6rem; border-radius: 50%; }
.doze small { display: block; color: var(--suave); }
.gmaps-btn{display:inline-flex;align-items:center;gap:.8rem;padding:.7rem 1.3rem .7rem 1rem;border-radius:999px;background:#fff;color:#202124;text-decoration:none;box-shadow:0 6px 24px rgba(0,0,0,.35);text-align:left}
.gmaps-btn b{display:block;font-size:1.02rem} .gmaps-btn small{display:block;color:#5f6368;font-size:.8rem}
</style>""")
def cabeca(titulo, desc, url, img, ld, indexar):
    return f"""<!doctype html>
<html lang="pt">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{E(titulo)}</title>
<meta name="description" content="{E(desc)}" />
{'' if indexar else '<meta name="robots" content="noindex" />'}
<meta name="theme-color" content="#1d2350" />
<link rel="icon" href="/favicon.ico" />
<link rel="canonical" href="{url}" />
<meta property="og:title" content="{E(titulo)}" />
<meta property="og:description" content="{E(desc)}" />
<meta property="og:type" content="article" />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="{img}" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&family=Cinzel:wght@500;600;700&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False)}
</script>
{estilo}
</head>
<body>
<div class="estrelas" aria-hidden="true"></div>
<div class="caixa">
  <header class="topo">
    <a class="backlink" href="/"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m15 18-6-6 6-6"/></svg>genialtarot.com</a>
  </header>
"""
RODAPE = """<footer>
  Genial Tarot · Mestre Alberto · Leituras simbólicas, não substituem aconselhamento profissional.<br>
  <a href="/privacidade">Política de Privacidade</a> · <a href="/termos">Termos de Serviço</a>
</footer>
</div>
<script src="/vip-faixa.js" defer></script>
<script src="/vivo.js" defer></script>
<script src="/amanha-convite.js" defer></script>
</body>
</html>
"""
AUTOR = {"@type": "Person", "name": "Mestre Alberto", "url": SITE + "/sobre"}
EDITOR = {"@type": "Organization", "name": "Genial Tarot", "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + "/og-image.jpg"}}
os.makedirs("signo", exist_ok=True)
for i, s in enumerate(S):
    url = f"{SITE}/signo/{s['slug']}"; img = f"{SITE}/signos/{SIGIMG[i]}"
    nome = s["pt"] if s["pt"] == s["br"] else f"{s['pt']} ({s['br']})"
    # 12/11/2026 (O-354): as pesquisas que trazem /signo/touro ao Google são quase todas sobre DATAS («quem nasce a 6 de maio
    # é que signo», «signo de touro qual mês») e havia 0 cliques — as datas passam para o título e a descrição responde logo.
    _dd = lambda d: "/".join(f"{int(x):02d}" for x in d)
    _m = {"janeiro":1,"fevereiro":2,"março":3,"abril":4,"maio":5,"junho":6,"julho":7,"agosto":8,"setembro":9,"outubro":10,"novembro":11,"dezembro":12}
    _a, _b = [re.match(r"(\d+) de (\w+)", p).groups() for p in s["datas"].split(" a ")]
    titulo = f"Signo {nome} ({_dd((_a[0], _m[_a[1]]))} a {_dd((_b[0], _m[_b[1]]))}): datas, amor e horóscopo de hoje"
    if len(titulo) > 65: titulo = f"Signo {nome} ({_dd((_a[0], _m[_a[1]]))} a {_dd((_b[0], _m[_b[1]]))}): amor e horóscopo de hoje"
    if len(titulo) > 65: titulo = f"Signo {nome}: datas, amor e horóscopo de hoje"   # o Google corta acima de ~65
    desc = f"Nasceu entre {s['datas'].replace(' a ', ' e ')}? É do signo {nome}. Veja a personalidade, o amor, o dinheiro, com quem combina e o horóscopo de hoje."
    if s["slug"] == "leao":   # 17/11/2026 (O-509): as pesquisas são «leão horoscopo», «signo leão datas» (Brasil quase todas)
        titulo = "Signo de Leão (23/07 a 22/08): horóscopo de hoje e perfil"
        desc = "Quem nasce entre 23 de julho e 22 de agosto é de Leão. Leia o horóscopo de hoje para Leão, como é este signo no amor e no dinheiro, e com quem combina."
    el = ELEM[i % 4]; md = MOD[i % 3]; op = S[(i + 6) % 12]
    afins = [S[j] for j in range(12) if j != i and (j % 4 == i % 4 or (i % 4 in (0, 2) and j % 4 in (0, 2)) or (i % 4 in (1, 3) and j % 4 in (1, 3)))]
    nm = lambda x: x["pt"] if x["pt"] == x["br"] else f"{x['pt']} ({x['br']})"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": titulo, "description": desc, "image": img, "inLanguage": "pt", "author": AUTOR, "publisher": EDITOR, "mainEntityOfPage": url},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Os 12 Signos", "item": SITE + "/signos-do-zodiaco"},
            {"@type": "ListItem", "position": 3, "name": nome, "item": url}]}]}
    # 04/11/2026 (ele: «melhora o primeiro ecrã das páginas dos signos»): medido — quem vem do YouTube ficava 9 s e não via
    # mais nada (o 1.º ecrã era o MESMO vídeo que acabara de ver). Agora: topo compacto, a mensagem de hoje logo à vista,
    # 3 portas grandes para o passo seguinte, e o vídeo DEPOIS do texto (escondido para quem vem do YouTube).
    corpo = f"""<style>
/* 04/11/2026: o 1.º ecrã das páginas dos signos — topo compacto, a mensagem de hoje à vista, 3 portas grandes */
.heroi-signo {{ display: flex; align-items: center; gap: .9rem; text-align: left; padding: .3rem 0 .9rem; }}
.heroi-signo .foto-mestre {{ width: 4.6rem; height: 4.6rem; flex: none; }}
.heroi-signo h1 {{ font-size: clamp(1.45rem, 6vw, 2.1rem); margin: 0; line-height: 1.15; }}
.heroi-signo .sub {{ margin: .25rem 0 0; font-size: .9rem; }}
.ja-viu {{ margin: 0 0 .6rem; padding: .55rem .8rem; border-radius: .8rem; font-weight: 700; font-size: .95rem; background: oklch(0.85 0.13 88 / .14); border: 1px solid oklch(0.85 0.13 88 / .45); }}
.portas-signo {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: .5rem; margin: 1rem 0 .8rem; }}
.portas-signo a {{ display: flex; flex-direction: column; align-items: center; gap: .2rem; padding: .7rem .4rem; border-radius: .9rem; text-align: center; text-decoration: none;
  font-weight: 700; font-size: .85rem; line-height: 1.2; color: oklch(0.96 0.02 300); background: linear-gradient(160deg, oklch(0.4 0.13 300 / .75), oklch(0.25 0.08 290 / .85)); border: 1px solid oklch(0.85 0.13 88 / .5); }}
.portas-signo a i {{ font-style: normal; font-size: 1.6rem; }}
.portas-signo a:hover {{ border-color: oklch(0.85 0.13 88); }}
/* 12/11/2026 (Oportunidades: 11 páginas dos signos com ~100% a sair logo): quem vem do Google procura as DATAS, lê-as e sai.
   O passo seguinte fica colado às datas e é pessoal: confirmar o signo ao minuto (as pontas) e o Ascendente. */
.asc-signo {{ margin: 0 0 1rem; padding: .9rem 1rem; border-radius: 1rem; text-align: left; background: linear-gradient(150deg, oklch(0.36 0.13 300 / .85), oklch(0.22 0.08 285 / .9)); border: 1.5px solid oklch(0.85 0.13 88 / .7); }}
.asc-signo p {{ margin: 0 0 .6rem; font-size: .93rem; line-height: 1.45; }}
.asc-signo b {{ color: oklch(0.88 0.13 88); }}
.asc-signo .linha {{ display: flex; gap: .5rem; flex-wrap: wrap; }}
.asc-signo input {{ flex: 1 1 12rem; min-width: 0; font-size: 1rem; padding: .6rem .75rem; border-radius: .7rem; border: 1px solid oklch(0.85 0.13 88 / .5); background: oklch(0.18 0.05 290); color: #fff; }}
.asc-signo button {{ flex: 1 1 12rem; font: inherit; font-weight: 800; font-size: .95rem; padding: .62rem 1rem; border: 0; border-radius: 999px; cursor: pointer; color: oklch(0.22 0.06 300); background: linear-gradient(135deg, oklch(0.9 0.12 90), oklch(0.78 0.15 70)); }}
.seguir-grid {{ display: grid; grid-template-columns: 1fr; gap: .6rem; margin-top: .6rem; }}
@media (min-width: 640px) {{ .seguir-grid {{ grid-template-columns: repeat(3, 1fr); }} }}
.seguir-grid a {{ display: flex; flex-direction: column; gap: .25rem; padding: .85rem .95rem; border-radius: 1rem; text-decoration: none; text-align: left; color: oklch(0.96 0.02 300);
  background: linear-gradient(160deg, oklch(0.4 0.13 300 / .7), oklch(0.24 0.08 290 / .85)); border: 1px solid oklch(0.85 0.13 88 / .45); }}
.seguir-grid a:hover {{ border-color: oklch(0.85 0.13 88); }}
.seguir-grid b {{ font-size: 1rem; }} .seguir-grid small {{ font-size: .84rem; opacity: .85; line-height: 1.35; }} .seguir-grid i {{ font-style: normal; font-size: 1.5rem; }}
</style>
  <section class="heroi heroi-signo">
    <img class="foto-mestre" src="/signos/{SIGIMG[i]}" alt="Signo {E(nome)}" width="120" height="120" />
    <div class="heroi-txt"><h1><span class="az">{GLIFO[i]}︎ Signo {E(nome)}</span></h1>
    <p class="sub">{E(s['datas'])} · signo de {el} · regido {E(re.sub(r'^a ', 'pela ', re.sub(r'^o ', 'pelo ', s['regente'])) if re.match(r'^[ao] ', s['regente']) else 'por ' + s['regente'])}</p></div>
  </section>
  <form class="asc-signo" action="/ascendente" method="get">
    <p><b>Nasceu perto de {E(s['datas'].split(' a ')[0])} ou de {E(s['datas'].split(' a ')[1])}?</b> O dia da mudança de signo varia de ano para ano. Confirme o seu signo ao minuto e descubra o seu Ascendente, grátis.</p>
    <div class="linha"><input name="data" inputmode="numeric" autocomplete="bday" maxlength="22" placeholder="Dia de nascimento: DD/MM/AAAA" aria-label="A sua data de nascimento" required><button type="submit">🔮 Ver o meu signo e Ascendente</button></div>
  </form>
  <section class="cartao hoje">
    <p class="ja-viu" id="ja-viu" hidden>🎬 Já viu o vídeo? Aqui está o que não coube nele 👇</p>
    <h2>✨ {E(s['pt'])} hoje: o horóscopo de hoje</h2>
    <div id="hoje"><p class="aviso">A carregar o céu de hoje…</p></div>
    <nav class="portas-signo" aria-label="O próximo passo">
      <a href="/carta-de-tarot"><i>🃏</i><span>Tire a sua carta de hoje</span></a>
      <a href="/compatibilidade"><i>💞</i><span>Com quem combina {E(s['pt'])}?</span></a>
      <a href="/vip"><i>🎁</i><span>Lista VIP grátis</span></a>
    </nav>
    <div class="video" id="v-dia" hidden></div>
    <div class="ligas"><a href="/horoscopo-do-dia#s{i}">Ver os 12 signos de hoje</a><a href="/tarot-do-dia#{s['slug']}">🃏 A carta de hoje</a><a href="/horoscopo-de-amanha/{s['slug']}">Amanhã para {E(s['pt'])}</a><a href="/fimdesemana">Fim de semana</a><a href="/anual">Previsão anual</a></div>
  </section>
  <section class="cartao" id="c-anual" hidden>
    <h2>📅 Previsão anual para {E(s['pt'])}</h2>
    <div class="video" id="v-anual"></div>
    <div class="ligas"><a href="/anual">Ler a previsão anual</a><a href="https://www.youtube.com/@Genialtarot?sub_confirmation=1" target="_blank" rel="noopener noreferrer">Subscrever o canal</a></div>
  </section>
  <section class="cartao texto">
    <div class="perfil">
      <div><b>Datas</b>{E(s['datas'])}</div><div><b>Elemento</b>{el}</div><div><b>Modalidade</b>{md}</div><div><b>Regente</b>{E(s['regente'])}</div><div><b>Signo oposto</b><a href="/signo/{op['slug']}">{E(nm(op))}</a></div>
    </div>
    <h2>A personalidade de {E(s['pt'])}</h2><p>{E(s['essencia'])}</p>
    <h2>{E(s['pt'])} no amor</h2><p>{E(s['amor'])}</p>
    <h2>Trabalho e dinheiro</h2><p>{E(s['trabalho'])}</p>
    <h2>O desafio de {E(s['pt'])}</h2><p>{E(s['desafio'])}</p>
    <h2>Com que signos combina {E(s['pt'])}?</h2>
    <p>Pela tradição dos elementos, {E(s['pt'])} entende-se naturalmente com {", ".join(f'<a href="/signo/{x["slug"]}">{E(nm(x))}</a>' for x in afins)}. Mas um casal é muito mais do que o signo solar: para ver a ligação a sério, use a <a href="/compatibilidade">Compatibilidade</a> ou o <a href="/mapa-do-casal">Mapa do Casal</a>.</p>
    <p>Nasceu perto do início ou do fim destas datas? O dia exato da mudança de signo varia de ano para ano. E o seu <a href="/ascendente">Ascendente</a> diz tanto sobre si como o signo solar.</p>
  </section>
  <section class="cartao">
    <h2>Continue a ler sobre {E(s['pt'])}</h2>
    <div class="seguir-grid">
      <a href="/ascendente-em-{s['slug']}"><i>🌅</i><b>Ascendente em {E(s['pt'])}</b><small>Como se mostra ao mundo quem tem {E(s['pt'])} a nascer no horizonte.</small></a>
      <a href="/horoscopo-2027-{s['slug']}"><i>📅</i><b>{E(s['pt'])} em 2027</b><small>O ano mês a mês: amor, dinheiro e os momentos que contam.</small></a>
      <a href="/compatibilidade-{(s if i < (i + 6) % 12 else op)['slug']}-e-{(op if i < (i + 6) % 12 else s)['slug']}"><i>💞</i><b>{E(s['pt'])} e {E(op['pt'])}</b><small>O signo oposto: a atração que mais ensina, e o que a faz durar.</small></a>
    </div>
    <p style="text-align:center;margin:.9rem 0 0">Para ver mais à frente: o <a href="/horoscopo-de-amanha">horóscopo para amanhã</a> e o <a href="/horoscopo-semanal">horóscopo da semana</a> dos 12 signos.</p>
  </section>
  <section class="cartao" style="text-align:center">
    <h2>Quer saber o que as cartas dizem para si?</h2>
    <p>Faça uma tiragem no <a href="/tarot-gratis">Tarot Grátis</a> ou marque uma consulta com o Mestre Alberto.</p>
    <a class="cta" href="/loja">Marcar consulta</a>
    <div class="ligas">{"".join(f'<a href="/signo/{x["slug"]}">{GLIFO[j]}︎ {E(x["pt"])}</a>' for j, x in enumerate(S) if j != i)}</div>
  </section>
"""
    js = f"""<script src="/gancho-dia.js"></script>
<script>
(function () {{
  var i = {i}, tz = (Intl.DateTimeFormat().resolvedOptions().timeZone || "").indexOf("Europe") === 0 ? "Europe/Lisbon" : "America/Sao_Paulo";
  try {{ tz = localStorage.getItem("lua-fuso") || tz; }} catch (e) {{}}
  var PT = ["Carneiro","Touro","Gémeos","Caranguejo","Leão","Virgem","Balança","Escorpião","Sagitário","Capricórnio","Aquário","Peixes"],
      BR = ["Áries","Touro","Gêmeos","Câncer","Leão","Virgem","Libra","Escorpião","Sagitário","Capricórnio","Aquário","Peixes"], N = tz === "Europe/Lisbon" ? PT : BR;
  var ESC = function (s) {{ return String(s).replace(/[&<>"]/g, function (c) {{ return {{ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }}[c]; }}); }};
  var hora = function (ms) {{ return new Intl.DateTimeFormat("pt-PT", {{ timeZone: tz, hour: "2-digit", minute: "2-digit" }}).format(new Date(ms)); }};
  var por = function (t) {{ return ESC(t).replace(/\\{{S:(\\d+)\\}}/g, function (_, n) {{ return N[+n]; }}).replace(/\\{{H:(\\d+)\\}}/g, function (_, ms) {{ return hora(+ms); }}); }};
  var iso = new Intl.DateTimeFormat("en-CA", {{ timeZone: tz }}).format(new Date());
  fetch("/horoscopo-dia/" + iso + ".json").then(function (r) {{ if (!r.ok) throw 0; return r.json(); }}).then(function (x) {{
    var y = x.s[i];
    document.getElementById("hoje").innerHTML = (window.gtGancho ? window.gtGancho(x, i, N, "hoje") : "") + '<div class="ene">' + "★".repeat(y.e) + "☆".repeat(5 - y.e) + ' energia</div><div class="chave">' + por(y.k) + "</div>"
      + y.t.map(function (t) {{ return "<p>" + por(t) + "</p>"; }}).join("") + '<div class="dica"><b>👉 A dica de hoje</b> ' + por(y.d) + "</div>";
    // 04/11/2026: as 3 portas logo a seguir à frase principal do dia — ficam no 1.º ecrã do telemóvel
    var pt = document.querySelector(".portas-signo"), ch = document.querySelector("#hoje .chave");
    if (pt && ch) ch.insertAdjacentElement("afterend", pt);
  }}).catch(function () {{ document.getElementById("hoje").innerHTML = '<p><a href="/horoscopo-do-dia#s{i}">Ver o horóscopo de hoje</a></p>'; }});
  // 04/11/2026: quem chega de um vídeo do YouTube já o viu — não se lho mostra outra vez no topo
  var doYT = false;
  try {{ var mq = new URLSearchParams(location.search).get("de") || (JSON.parse(sessionStorage.getItem("gt_marca") || "null") || [""])[0];
         doYT = mq === "youtube" || /(^|\.)youtube\.com$|youtu\.be$/.test(document.referrer ? new URL(document.referrer).hostname : ""); }} catch (e) {{}}
  if (doYT) {{ var jv = document.getElementById("ja-viu"); if (jv) jv.hidden = false; }}
  var vid = function (el, v) {{
    if (doYT && el.id === "v-dia") return;
    el.hidden = false;
    el.innerHTML = '<img src="https://i.ytimg.com/vi/' + v.id + '/hqdefault.jpg" alt="' + ESC(v.t) + '" width="480" height="270"><button type="button" aria-label="Ver o vídeo: ' + ESC(v.t) + '">▶</button><div class="vt">' + ESC(v.t) + "</div>";
    el.onclick = function () {{ el.onclick = null; el.innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/' + v.id + '?autoplay=1&rel=0" title="' + ESC(v.t) + '" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>'; }};
  }};
  // 04/11/2026: o vídeo marcado para o Google (VideoObject) — a data e a duração vêm do videos-signos.json (videos-signos.py)
  var ld = function (v) {{
    if (!v.d || !v.dur) return;
    var s = document.createElement("script"); s.type = "application/ld+json";
    s.text = JSON.stringify({{ "@context": "https://schema.org", "@type": "VideoObject", "name": v.t, "description": v.t + " — vídeo do Mestre Alberto no canal Tarot e Horóscopo.",
      "thumbnailUrl": ["https://i.ytimg.com/vi/" + v.id + "/hqdefault.jpg"], "uploadDate": v.d, "duration": v.dur, "embedUrl": "https://www.youtube.com/embed/" + v.id,
      "url": "https://www.youtube.com/watch?v=" + v.id, "creator": {{ "@type": "Person", "name": "Mestre Alberto", "url": "https://genialtarot.com/sobre" }} }});
    document.head.appendChild(s);
  }};
  fetch("/videos-signos.json").then(function (r) {{ if (!r.ok) throw 0; return r.json(); }}).then(function (x) {{
    var v = x["{s['slug']}"] || {{}};
    if (v.dia) {{ vid(document.getElementById("v-dia"), v.dia); ld(v.dia); }}
    if (v.anual) {{ vid(document.getElementById("v-anual"), v.anual); document.getElementById("c-anual").hidden = false; ld(v.anual); }}
  }}).catch(function () {{}});
}})();
</script>
"""
    open(f"signo/{s['slug']}.html", "w", encoding="utf-8").write(cabeca(titulo, desc, url, img, ld, APROVADO) + corpo + js + RODAPE)
# a montra dos 12
url = SITE + "/signos-do-zodiaco"
titulo = "Signos do Zodíaco: os 12 signos, datas e significado"   # 15/12/2026, O-924
desc = "Qual é o seu signo? Veja os 12 signos do zodíaco por ordem, com as datas, o elemento e o significado de cada um, e leia o horóscopo de hoje grátis."
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "CollectionPage", "name": titulo, "description": desc, "url": url, "inLanguage": "pt", "author": AUTOR, "publisher": EDITOR},
    {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Os 12 Signos", "item": url}]}]}
grelha = "".join(f'<a href="/signo/{x["slug"]}"><img src="/signos/{SIGIMG[j]}" alt="" width="58" height="58" loading="lazy"><span><b>{GLIFO[j]}︎ {E(x["pt"] if x["pt"] == x["br"] else x["pt"] + " (" + x["br"] + ")")}</b><small>{E(x["datas"])} · {ELEM[j % 4]}</small></span></a>' for j, x in enumerate(S))
corpo = f"""  <section class="heroi">
    <h1><span class="az">Os 12 Signos do Zodíaco</span></h1>
    <p class="sub">Os 12 signos astrológicos, por ordem. Escolha o seu signo para ver a personalidade, o amor, o trabalho e o horóscopo de hoje.</p>
  </section>
  <section><div class="doze">{grelha}</div></section>
  <section class="cartao texto">
    <p><b>Os 12 signos, por ordem:</b> Carneiro (Áries), Touro, Gémeos (Gêmeos), Caranguejo (Câncer), Leão, Virgem, Balança (Libra), Escorpião, Sagitário, Capricórnio, Aquário e Peixes. A roda começa em Carneiro porque é nesse signo que o Sol entra no equinócio de março, a 20 ou 21, quando começa a primavera no hemisfério norte. Cada signo ocupa 30 graus do céu e o Sol demora cerca de um mês a atravessá-lo.</p>
    <p>As datas de passagem mudam um dia para a frente ou para trás conforme o ano. Se nasceu num desses dias, a página da <a href="/cuspide-dos-signos">cúspide dos signos</a> calcula onde estava o Sol à hora em que nasceu. Há também a tabela com as <a href="/datas-dos-signos">datas de cada signo</a> e a explicação dos <a href="/simbolos-dos-signos">símbolos dos signos</a>, de ♈ a ♓.</p>
  </section>
  <section class="cartao texto">
    <h2>Os quatro elementos</h2>
    <p>Os signos dividem-se em quatro elementos. <b>Fogo</b> (Carneiro, Leão, Sagitário): entusiasmo e ação. <b>Terra</b> (Touro, Virgem, Capricórnio): estabilidade e sentido prático. <b>Ar</b> (Gémeos, Balança, Aquário): ideias e comunicação. <b>Água</b> (Caranguejo, Escorpião, Peixes): emoção e intuição.</p>
    <p>No Brasil, alguns signos têm outro nome: Carneiro é Áries, Gémeos é Gêmeos, Caranguejo é Câncer e Balança é Libra.</p>
    <div class="ligas"><a href="/horoscopo-do-dia">Horóscopo de hoje</a><a href="/horoscopo-de-amanha">Horóscopo de amanhã</a><a href="/ascendente">Calcular o Ascendente</a><a href="/compatibilidade">Compatibilidade</a><a href="/lua">A Lua de hoje</a></div>
  </section>
"""
open("signos-do-zodiaco.html", "w", encoding="utf-8").write(cabeca(titulo, desc, url, SITE + "/og-image.jpg", ld, APROVADO) + corpo + RODAPE)
print("13 páginas", "(aprovadas)" if APROVADO else "(noindex: por aprovar)")

# ── A página local: Tarólogo em Fafe (31/10/2026: ele atende no consultório de Fafe; ficha no Google Maps
#    «Genialtarot - Mestre Alberto»). Nome, morada e telefone IGUAIS aos do Maps (o Google cruza-os).
MAPS = "https://maps.google.com/?cid=17405932589735170894"
url = SITE + "/tarologo-fafe"
titulo = "Tarot em Fafe: consultas com o Mestre Alberto, há 18 anos"
desc = "Consulta de Tarot e cartas em Fafe (Golães), no consultório ou à distância. 18 anos de prática com o Mestre Alberto. Marque pelo WhatsApp."
NEGOCIO = {"@type": "ProfessionalService", "@id": SITE + "/#consultorio", "name": "Genialtarot - Mestre Alberto", "alternateName": ["Mestre Alberto — Genial Tarot", "Genial Tarot", "Mestre Alberto"], "url": SITE + "/",
           "image": SITE + "/mestre-fafe.jpg", "telephone": "+351914920427", "hasMap": MAPS,
           "address": {"@type": "PostalAddress", "streetAddress": "Rua da Barreira, 92", "addressLocality": "Fafe", "postalCode": "4820-459", "addressRegion": "Braga", "addressCountry": "PT"},
           "geo": {"@type": "GeoCoordinates", "latitude": 41.4682778, "longitude": -8.1984452},
           "founder": AUTOR, "areaServed": ["Fafe", "Guimarães", "Braga", "Portugal", "Brasil"],
           "sameAs": ["https://maps.google.com/?cid=17405932589735170894", "https://www.youtube.com/@Genialtarot", "https://www.facebook.com/genial.tarot", "https://www.facebook.com/Mestre.Alberto", "https://www.facebook.com/LojaEspiritualbr", "https://www.instagram.com/genialtarot/", "https://www.tiktok.com/@genialtarot"]}
ld = {"@context": "https://schema.org", "@graph": [NEGOCIO,
      {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Tarólogo em Fafe", "item": url}]}]}
corpo = f"""  <section class="heroi">
    <img class="foto-mestre" src="/mestre-fafe.jpg" alt="Mestre Alberto, tarólogo em Fafe" width="120" height="120" />
    <h1><span class="az">Tarólogo em Fafe</span></h1>
    <p class="sub">Consultas de Tarot com o Mestre Alberto, no consultório em Fafe ou à distância.</p>
    <a class="cta" href="https://wa.me/351914920427">Marcar pelo WhatsApp</a>
  </section>
  <section class="cartao texto">
    <h2>Consultas de Tarot em Fafe</h2>
    <p>O Mestre Alberto lê as cartas há 18 anos e atende no seu consultório em Fafe, em Golães. Cada consulta é feita por ele, com o seu próprio baralho: não é uma plataforma com vários tarólogos, é uma pessoa que o ouve, lê as cartas e lhe responde com sinceridade.</p>
    <p>As consultas ajudam a ganhar clareza no amor, no trabalho, na família e nas decisões importantes da vida. O Tarot não substitui um médico, um advogado ou um psicólogo, mas pode ajudar a ver o seu momento com outros olhos.</p>
    <h2>Também à distância</h2>
    <p>Se não está perto de Fafe, pode fazer a consulta à distância, a partir de qualquer ponto de Portugal, do Brasil ou do mundo. A marcação é sempre pelo WhatsApp.</p>
    <h2>Onde fica o consultório</h2>
    <div class="perfil"><div><b>Morada</b>Rua da Barreira, 92<br>4820-459 Golães, Fafe</div><div><b>Marcações</b><a href="https://wa.me/351914920427">WhatsApp +351 914 920 427</a></div><div><b>Mapa</b><a href="{MAPS}">Abrir no Google Maps</a></div></div>
    <p style="text-align:center"><a class="gmaps-btn" href="{MAPS}" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 34" width="26" height="36" aria-hidden="true"><defs><linearGradient id="gm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4285F4"/><stop offset=".35" stop-color="#4285F4"/><stop offset=".35" stop-color="#EA4335"/><stop offset=".6" stop-color="#EA4335"/><stop offset=".6" stop-color="#FBBC04"/><stop offset=".78" stop-color="#FBBC04"/><stop offset=".78" stop-color="#34A853"/></linearGradient></defs><path d="M12 0C5.4 0 0 5.3 0 11.9 0 20.8 12 34 12 34s12-13.2 12-22.1C24 5.3 18.6 0 12 0z" fill="url(#gm)"/><circle cx="12" cy="12" r="4.6" fill="#fff"/></svg><span><b>Encontre-nos no Google Maps</b><small>Rua da Barreira, 92 · Golães, Fafe</small></span></a></p>
    <p>Atende quem vem de Fafe, Guimarães, Felgueiras, Cabeceiras de Basto, Póvoa de Lanhoso, Braga e de todo o Norte do país.</p>
  </section>
  <section class="cartao" style="text-align:center">
    <h2>Antes de marcar</h2>
    <p>Conheça o <a href="/sobre">Mestre Alberto</a>, veja os <a href="/loja">tipos de consulta</a>, ou experimente o <a href="/tarot-gratis">Tarot Grátis</a> e o <a href="/horoscopo-do-dia">Horóscopo do Dia</a>.</p>
    <a class="cta" href="https://wa.me/351914920427">Marcar consulta</a>
  </section>
"""
open("tarologo-fafe.html", "w", encoding="utf-8").write(cabeca(titulo, desc, url, SITE + "/og-image.jpg", ld, APROVADO) + corpo + RODAPE)
print("tarologo-fafe", "(aprovada)" if APROVADO else "(noindex: por aprovar)")

# ── Tarot por tema (31/10/2026, pedido dele): Amor, Dinheiro, Trabalho, Família, Heranças, Negócios, Medos e Receios,
#    Rituais, Amuletos, Cura do Medo / Talhar o Medo, Talhar o Ar, Cartomancia, Leitura de Cartas. Textos em temas-textos.py;
#    os produtos (nome e preço) lêem-se do produtos.js, para nunca ficarem desactualizados.
EXCERTO = lambda linhas: ('<h2>Um excerto da reza</h2><blockquote style="font-family:var(--serifa);font-size:1.25rem;font-style:italic;color:var(--lavanda);border-left:3px solid var(--ouro);margin:0;padding:.3rem 0 .3rem 1rem">'
    + "<br>".join(E(l) for l in linhas) + '</blockquote><p style="font-size:.9rem;color:var(--suave)">A reza completa é feita pelo Mestre Alberto, no consultório em Fafe ou à distância.</p>')
TEMAS = {}; exec(open("temas-textos.py", encoding="utf-8").read(), TEMAS); TEMAS = TEMAS["TEMAS"]
PROD = [(re.sub(r"\s+", " ", m.group(1)).strip(), m.group(2)) for m in re.finditer(r'nome\s*:\s*"([^"]+)"[\s\S]*?preco\s*:\s*"([^"]*)"', open("produtos.js", encoding="utf-8").read())]
WA = "https://wa.me/351914920427"
menu = lambda atual: "".join(f'<a href="/{t["slug"]}">{E(t["menu"])}</a>' for t in TEMAS if t["slug"] != atual)
for t in TEMAS:
    url = f"{SITE}/{t['slug']}"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": t["titulo"], "description": t["desc"], "image": SITE + "/og-image.jpg", "inLanguage": "pt", "author": AUTOR, "publisher": EDITOR, "mainEntityOfPage": url},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Tarot por tema", "item": SITE + "/tarot-por-tema"},
            {"@type": "ListItem", "position": 3, "name": t["h1"], "item": url}]}]}
    secs = "".join(f"<h2>{E(h)}</h2><p>{p}</p>" for h, p in t["seccoes"])   # os parágrafos podem levar <a> (escritos por mim)
    perg = ("<h2>Perguntas que pode fazer às cartas</h2><ul>" + "".join(f"<li>{E(q)}</li>" for q in t["perguntas"]) + "</ul>") if t["perguntas"] else ""
    prods = [(n, pr) for q in t["produtos"] for n, pr in PROD if q.lower() in n.lower()]
    vistos = []; [vistos.append(x) for x in prods if x not in vistos]
    lista = ("<h2>Serviços do Mestre Alberto para este tema</h2><div class=\"ligas\">" + "".join(f'<a href="/loja">{E(n)}{" · " + E(pr) if pr else ""}</a>' for n, pr in vistos) + "</div>") if vistos else ""
    aviso = f'<p style="font-size:.9rem;color:var(--suave)">⚠️ {E(t["aviso"])}</p>' if t.get("aviso") else ""
    if t.get("reza"): secs += EXCERTO(t["reza"])
    corpo = f"""  <section class="heroi">
    <img class="foto-mestre" src="/mestre-roda.jpg" alt="Mestre Alberto" width="120" height="120" />
    <h1><span class="az">{E(t['h1'])}</span></h1>
    <p class="sub">{E(t['sub'])}</p>
    <a class="cta" href="{WA}">Falar com o Mestre Alberto</a>
  </section>
  <section class="cartao texto">{secs}{perg}{aviso}</section>
  <section class="cartao texto" style="text-align:center">{lista}
    <p>Pode fazer a consulta no <a href="/tarologo-fafe">consultório em Fafe</a> ou à distância, a partir de Portugal, do Brasil ou de qualquer país.</p>
    <a class="cta" href="{WA}">Marcar pelo WhatsApp</a>
  </section>
  <section class="cartao" style="text-align:center"><h2>Outros temas</h2><div class="ligas">{menu(t['slug'])}<a href="/signos-do-zodiaco">♈︎ Os 12 Signos</a><a href="/tarot-gratis">🃏 Tarot Grátis</a></div></section>
"""
    open(f"{t['slug']}.html", "w", encoding="utf-8").write(cabeca(t["titulo"], t["desc"], url, SITE + "/og-image.jpg", ld, APROVADO) + corpo + RODAPE)
url = SITE + "/tarot-por-tema"; titulo = "Tarot por tema: amor, dinheiro, trabalho, família e mais"
desc = "Escolha o tema da sua pergunta: amor, dinheiro, trabalho, família, heranças, negócios, medos, rituais, amuletos e tradições portuguesas, com o Mestre Alberto."
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "CollectionPage", "name": titulo, "description": desc, "url": url, "inLanguage": "pt", "author": AUTOR, "publisher": EDITOR},
    {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Tarot por tema", "item": url}]}]}
grelha = "".join(f'<a href="/{t["slug"]}"><span><b>{E(t["menu"])}</b><small>{E(t["sub"])}</small></span></a>' for t in TEMAS)
corpo = f"""  <section class="heroi">
    <h1><span class="az">Tarot por tema</span></h1>
    <p class="sub">Escolha o tema da sua pergunta e veja como as cartas e o Mestre Alberto o podem ajudar.</p>
  </section>
  <section><div class="doze">{grelha}</div></section>
  <section class="cartao" style="text-align:center"><div class="ligas"><a href="/signos-do-zodiaco">♈︎ Os 12 Signos</a><a href="/tarot-gratis">🃏 Tarot Grátis</a><a href="/tarologo-fafe">📍 Consultório em Fafe</a><a href="/loja">🛍️ Loja</a></div></section>
"""
open("tarot-por-tema.html", "w", encoding="utf-8").write(cabeca(titulo, desc, url, SITE + "/og-image.jpg", ld, APROVADO) + corpo + RODAPE)
print(len(TEMAS), "temas + a montra /tarot-por-tema")

# ── Rezas e Orações (31/10/2026, pedido dele): a tradição explicada + só um EXCERTO da reza (nunca a reza inteira).
#    Textos em rezas-textos.py (fonte: o Obsidian dele). Montra /rezas-e-oracoes.
REZ = {}; exec(open("rezas-textos.py", encoding="utf-8").read(), REZ); REZAS = REZ["REZAS"]
ligadas = [("talhar-o-ar", "Talhar o Ar"), ("talhar-o-medo", "Cura do Medo · Talhar o Medo")]
todas = [(r["slug"], r["menu"]) for r in REZAS] + ligadas
for r in REZAS:
    url = f"{SITE}/{r['slug']}"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": r["titulo"], "description": r["desc"], "image": SITE + "/og-image.jpg", "inLanguage": "pt", "author": AUTOR, "publisher": EDITOR, "mainEntityOfPage": url},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Rezas e Orações", "item": SITE + "/rezas-e-oracoes"},
            {"@type": "ListItem", "position": 3, "name": r["h1"], "item": url}]}]}
    secs = "".join(f"<h2>{E(h)}</h2><p>{p}</p>" for h, p in r["seccoes"]) + (EXCERTO(r["reza"]) if r["reza"] else "")
    aviso = f'<p style="font-size:.9rem;color:var(--suave)">⚠️ {E(r.get("aviso") or REZ["CUIDADO"])}</p>'
    outras = "".join(f'<a href="/{s}">{E(m)}</a>' for s, m in todas if s != r["slug"])
    corpo = f"""  <section class="heroi">
    <img class="foto-mestre" src="/mestre-roda.jpg" alt="Mestre Alberto" width="120" height="120" />
    <h1><span class="az">{E(r['h1'])}</span></h1>
    <p class="sub">{E(r['sub'])}</p>
    <a class="cta" href="{WA}">Pedir esta reza ao Mestre Alberto</a>
  </section>
  <section class="cartao texto">{secs}{aviso}</section>
  <section class="cartao" style="text-align:center">
    <h2>O Mestre Alberto faz esta reza</h2>
    <p>No <a href="/tarologo-fafe">consultório em Fafe</a> ou à distância, para Portugal, Brasil e todo o mundo. Fale com ele pelo WhatsApp.</p>
    <a class="cta" href="{WA}">Marcar pelo WhatsApp</a>
    <h2 style="margin-top:1.4rem">Outras rezas e benzeduras</h2><div class="ligas">{outras}<a href="/benzimentos">✝️ Benzimentos</a></div>
  </section>
"""
    open(f"{r['slug']}.html", "w", encoding="utf-8").write(cabeca(r["titulo"], r["desc"], url, SITE + "/og-image.jpg", ld, APROVADO) + corpo + RODAPE)
# 21/11/2026 (O-635): + ligação a /os-72-anjos no fundo da montra
url = SITE + "/rezas-e-oracoes"; titulo = "Rezas e Orações tradicionais: quebranto, mau olhado, talhar o ar"
desc = "As rezas e benzeduras da tradição portuguesa: quebranto, mau olhado, inveja, talhar o ar, o sol e o medo, espinhela caída e responsos."
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "CollectionPage", "name": titulo, "description": desc, "url": url, "inLanguage": "pt", "author": AUTOR, "publisher": EDITOR},
    {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Rezas e Orações", "item": url}]}]}
grelha = "".join(f'<a href="/{r["slug"]}"><span><b>🙏 {E(r["h1"])}</b><small>{E(r["sub"])}</small></span></a>' for r in REZAS) + "".join(f'<a href="/{s}"><span><b>🙏 {E(m)}</b></span></a>' for s, m in ligadas)
corpo = f"""  <section class="heroi">
    <h1><span class="az">Rezas e Orações</span></h1>
    <p class="sub">As rezas e benzeduras que as nossas avós guardaram, explicadas pelo Mestre Alberto, que as faz no consultório em Fafe e à distância.</p>
    <a class="cta" href="{WA}">Falar com o Mestre Alberto</a>
  </section>
  <section><div class="doze">{grelha}</div></section>
  <section class="cartao texto"><p>Quem reza com a Bíblia encontra nos <a href="/salmos">Salmos</a> outra forma de pedir proteção e conforto. Há um salmo para cada signo, ligado aos 72 anjos, e o texto completo de salmos como o <a href="/salmos/salmo-91">Salmo 91</a>, o salmo da proteção, e o <a href="/salmos/salmo-121">Salmo 121</a>, que se reza antes de uma viagem e nos momentos de aflição.</p><p style="font-size:.9rem;color:var(--suave)">⚠️ {E(REZ["CUIDADO"])} Perante qualquer sintoma físico, procure sempre um profissional de saúde.</p>
  <div class="ligas"><a href="/benzimentos">✝️ Benzimentos</a><a href="/rituais">🕯️ Rituais</a><a href="/tarot-por-tema">🃏 Tarot por tema</a><a href="/tarologo-fafe">📍 Consultório em Fafe</a><a href="/os-72-anjos">👼 Os 72 Anjos: a oração de cada um</a><a href="/salmos">📖 Salmos</a></div></section>
"""
open("rezas-e-oracoes.html", "w", encoding="utf-8").write(cabeca(titulo, desc, url, SITE + "/og-image.jpg", ld, APROVADO) + corpo + RODAPE)
print(len(REZAS), "rezas + a montra /rezas-e-oracoes")

# ── Parábolas e Histórias (31/10/2026, pedido dele). Primeiro quis só amostra; depois decidiu: «coloca no site a parábola
#    completa». A fonte (recontada por palavras nossas) vive no cofre (Obsidian); a página leva a história, a lição e a
#    reflexão. Se o cofre estiver fechado, as páginas já feitas ficam como estão. Montra /parabolas.
PAR_F = "/media/veracrypt23/ObsidianS/CentralS/Central Tarot/📖 Parábolas recontadas (conteúdo pago)/parabolas-textos.py"
if os.path.exists(PAR_F):
    PAR = {}; exec(open(PAR_F, encoding="utf-8").read(), PAR); PAR = PAR["PARABOLAS"]
    TEMA_TXT = lambda p: " · ".join(p.get("temas", []))
    for k, p in enumerate(PAR):
        url = f"{SITE}/{p['slug']}"
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "Article", "headline": p["titulo"], "description": p["desc"], "image": SITE + "/og-image.jpg", "inLanguage": "pt", "author": AUTOR, "publisher": EDITOR, "mainEntityOfPage": url, "keywords": ", ".join(["parábola"] + p.get("temas", []))},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Parábolas", "item": SITE + "/parabolas"},
                {"@type": "ListItem", "position": 3, "name": p["titulo_curto"], "item": url}]}]}
        viz = [PAR[(k + d) % len(PAR)] for d in (1, 2, 3, -1)]
        corpo = f"""  <section class="heroi">
    <h1><span class="az">{E(p['titulo_curto'])}</span></h1>
    <p class="sub">Uma parábola contada pelo Mestre Alberto{(" · " + E(TEMA_TXT(p))) if p.get("temas") else ""}</p>
  </section>
  <section class="cartao texto">{"".join(f"<p>{E(x)}</p>" for x in p["historia"])}
    <h2>A lição</h2><blockquote style="font-family:var(--serifa);font-size:1.3rem;font-style:italic;color:var(--ouro);border-left:3px solid var(--ouro);margin:0;padding:.3rem 0 .3rem 1rem">{E(p['moral'])}</blockquote>
    <h2>Para a sua vida</h2><p>{E(p['reflexao'])}</p>
    <div style="text-align:center;margin-top:1rem"><a class="cta" href="{WA}">Falar com o Mestre Alberto</a></div>
  </section>
  <section class="cartao" style="text-align:center">
    <h2>Outras parábolas</h2><div class="ligas">{"".join(f'<a href="/{v["slug"]}">{E(v["titulo_curto"])}</a>' for v in viz)}<a href="/parabolas">📖 Todas as parábolas</a></div>
    <p>Experimente também o <a href="/tarot-gratis">Tarot Grátis</a> ou veja as <a href="/rezas-e-oracoes">Rezas e Orações</a>.</p>
  </section>
"""
        open(f"{p['slug']}.html", "w", encoding="utf-8").write(cabeca(p["titulo"], p["desc"], url, SITE + "/og-image.jpg", ld, APROVADO) + corpo + RODAPE)
    url = SITE + "/parabolas"; titulo = "Parábolas e Histórias com Lição de Vida | Mestre Alberto"
    desc = "Parábolas e histórias com lição de vida sobre escolhas, amor, persistência, gratidão e coragem, contadas pelo Mestre Alberto. Pequenas histórias para pensar."
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "name": titulo, "description": desc, "url": url, "inLanguage": "pt", "author": AUTOR, "publisher": EDITOR},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Parábolas", "item": url}]}]}
    grelha = "".join(f'<a href="/{p["slug"]}"><span><b>📖 {E(p["titulo_curto"])}</b><small>{E(TEMA_TXT(p))}</small></span></a>' for p in PAR)
    corpo = f"""  <section class="heroi">
    <h1><span class="az">Parábolas e Histórias</span></h1>
    <p class="sub">Pequenas histórias com grandes lições, para pensar sobre as escolhas, o amor e o caminho de cada um.</p>
  </section>
  <section><div class="doze">{grelha}</div></section>
  <section class="cartao" style="text-align:center"><div class="ligas"><a href="/rezas-e-oracoes">🙏 Rezas e Orações</a><a href="/tarot-por-tema">🃏 Tarot por tema</a><a href="/signos-do-zodiaco">♈︎ Os 12 Signos</a></div></section>
"""
    open("parabolas.html", "w", encoding="utf-8").write(cabeca(titulo, desc, url, SITE + "/og-image.jpg", ld, APROVADO) + corpo + RODAPE)
    print(len(PAR), "parábolas + a montra /parabolas")

# ── Variantes (31/10/2026, pedido dele: «cria variantes baseadas nas rezas e nas parábolas»): parábolas por tema
#    (/parabolas-sobre-<tema>, só temas com 3 ou mais). Usa a lista PAR de cima (do cofre).
SLUG_T = lambda t: t.replace("ç", "c").replace("ã", "a").replace("õ", "o").replace("é", "e").replace("í", "i").replace("ú", "u").replace("á", "a").replace("ó", "o").replace("ê", "e").replace(" ", "-")
FRASE_T = {"trabalho": "o trabalho e o esforço", "coragem": "a coragem", "sabedoria": "a sabedoria", "escolhas": "as escolhas", "família": "a família",
           "emoções": "as emoções", "mudança": "a mudança", "humildade": "a humildade", "persistência": "a persistência", "gratidão": "a gratidão",
           "amor": "o amor", "paciência": "a paciência", "honestidade": "a honestidade", "dinheiro": "o dinheiro"}
if os.path.exists(PAR_F):
    import collections
    por = collections.defaultdict(list)
    for p in PAR:
        for t in p.get("temas", []): por[t].append(p)
    temas_ok = [t for t, ps in sorted(por.items(), key=lambda x: -len(x[1])) if len(ps) >= 3]
    for t in temas_ok:
        ps = por[t]; slug = "parabolas-sobre-" + SLUG_T(t); url = f"{SITE}/{slug}"; fr = FRASE_T.get(t, t)
        titulo = f"Parábolas sobre {fr}: {len(ps)} histórias com lição de vida"
        if len(titulo) > 65: titulo = f"Parábolas sobre {fr}: {len(ps)} histórias"
        desc = f"Parábolas e histórias curtas sobre {fr}, com a lição de cada uma, contadas pelo Mestre Alberto: {', '.join(x['titulo_curto'] for x in ps[:3])} e outras."
        while len(desc) > 165 and "," in desc: desc = desc.rsplit(",", 1)[0].rsplit(":", 1)[0] + ": " + ", ".join(desc.split(": ", 1)[1].split(", ")[:-1]) + " e outras." if desc.count(",") > 1 else desc.split(": ", 1)[0] + "."
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "CollectionPage", "name": titulo, "description": desc, "url": url, "inLanguage": "pt", "author": AUTOR, "publisher": EDITOR},
            {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Parábolas", "item": SITE + "/parabolas"}, {"@type": "ListItem", "position": 3, "name": "Sobre " + fr, "item": url}]}]}
        itens = "".join(f'<a href="/{p["slug"]}"><span><b>📖 {E(p["titulo_curto"])}</b><small>{E(p["moral"])}</small></span></a>' for p in ps)
        outros = "".join(f'<a href="/parabolas-sobre-{SLUG_T(x)}">{E(FRASE_T.get(x, x).capitalize())}</a>' for x in temas_ok if x != t)
        corpo = f"""  <section class="heroi">
    <h1><span class="az">Parábolas sobre {E(fr)}</span></h1>
    <p class="sub">{len(ps)} histórias com lição de vida sobre {E(fr)}, contadas pelo Mestre Alberto.</p>
  </section>
  <section><div class="doze">{itens}</div></section>
  <section class="cartao" style="text-align:center"><h2>Outros temas</h2><div class="ligas">{outros}<a href="/parabolas">📖 Todas as parábolas</a></div>
    <p>Quer conversar sobre o seu momento? <a href="{WA}">Fale com o Mestre Alberto</a>.</p></section>
"""
        open(f"{slug}.html", "w", encoding="utf-8").write(cabeca(titulo, desc, url, SITE + "/og-image.jpg", ld, APROVADO) + corpo + RODAPE)
    # a montra das parábolas ganha os temas
    s = open("parabolas.html", encoding="utf-8").read()
    if "parabolas-sobre-" not in s:
        bloco = '<section class="cartao" style="text-align:center"><h2>Parábolas por tema</h2><div class="ligas">' + "".join(f'<a href="/parabolas-sobre-{SLUG_T(x)}">{E(FRASE_T.get(x, x).capitalize())} ({len(por[x])})</a>' for x in temas_ok) + "</div></section>\n"
        s = s.replace('  <section><div class="doze">', bloco + '  <section><div class="doze">', 1); open("parabolas.html", "w", encoding="utf-8").write(s)
    print(len(temas_ok), "páginas de parábolas por tema")

# ── Rezas, lote 2 (orações de proteção, prosperidade, coragem…) — rezas-textos-2.py, mesmo molde do lote 1.
if os.path.exists("rezas-textos-2.py"):
    R2 = {}; exec(open("rezas-textos-2.py", encoding="utf-8").read(), R2); REZAS2 = R2["REZAS2"]
    todas2 = [(r["slug"], r["menu"]) for r in REZAS + REZAS2] + ligadas
    for r in REZAS2:
        url = f"{SITE}/{r['slug']}"
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "Article", "headline": r["titulo"], "description": r["desc"], "image": SITE + "/og-image.jpg", "inLanguage": "pt", "author": AUTOR, "publisher": EDITOR, "mainEntityOfPage": url},
            {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Rezas e Orações", "item": SITE + "/rezas-e-oracoes"}, {"@type": "ListItem", "position": 3, "name": r["h1"], "item": url}]}]}
        secs = "".join(f"<h2>{E(h)}</h2><p>{p}</p>" for h, p in r["seccoes"]) + (EXCERTO(r["reza"]) if r.get("reza") else "")
        aviso = f'<p style="font-size:.9rem;color:var(--suave)">⚠️ {E(r["aviso"])}</p>' if r.get("aviso") else ""
        outras = "".join(f'<a href="/{s}">{E(m)}</a>' for s, m in todas2 if s != r["slug"])
        corpo = f"""  <section class="heroi">
    <img class="foto-mestre" src="/mestre-roda.jpg" alt="Mestre Alberto" width="120" height="120" />
    <h1><span class="az">{E(r['h1'])}</span></h1>
    <p class="sub">{E(r['sub'])}</p>
    <a class="cta" href="{WA}">Pedir esta oração ao Mestre Alberto</a>
  </section>
  <section class="cartao texto">{secs}{aviso}</section>
  <section class="cartao" style="text-align:center">
    <h2>O Mestre Alberto faz esta oração</h2>
    <p>No <a href="/tarologo-fafe">consultório em Fafe</a> ou à distância, para Portugal, Brasil e todo o mundo.</p>
    <a class="cta" href="{WA}">Marcar pelo WhatsApp</a>
    <h2 style="margin-top:1.4rem">Outras rezas e orações</h2><div class="ligas">{outras}</div>
  </section>
"""
        open(f"{r['slug']}.html", "w", encoding="utf-8").write(cabeca(r["titulo"], r["desc"], url, SITE + "/og-image.jpg", ld, APROVADO) + corpo + RODAPE)
    s = open("rezas-e-oracoes.html", encoding="utf-8").read()
    if REZAS2[0]["slug"] not in s:
        extra = "".join(f'<a href="/{r["slug"]}"><span><b>✨ {E(r["h1"])}</b><small>{E(r["sub"])}</small></span></a>' for r in REZAS2)
        s = s.replace("</div></section>\n  <section class=\"cartao texto\">", extra + "</div></section>\n  <section class=\"cartao texto\">", 1); open("rezas-e-oracoes.html", "w", encoding="utf-8").write(s)
    print(len(REZAS2), "orações (lote 2)")

# ── Rezas por intenção (colecções): para as crianças, de proteção, para dores. Só junta páginas que já existem.
COLS = [("rezas-para-criancas", "Rezas para Crianças", "As rezas tradicionais que as avós portuguesas faziam aos mais pequenos: quebranto, ventre caído, bichas e o susto.",
         ["reza-tirar-o-quebranto", "reza-ventre-caido", "reza-talhar-as-bichas", "talhar-o-medo", "reza-mau-olhado"]),
        ("rezas-de-protecao", "Rezas e Orações de Proteção", "Contra o mau olhado, a inveja e o assombramento, para proteger a pessoa e a casa.",
         ["reza-mau-olhado", "reza-mal-de-inveja", "reza-assombramento", "responso-limpar-a-casa", "talhar-o-ar"]),
        ("rezas-para-dores", "Rezas Tradicionais para Dores e Maleitas", "As benzeduras antigas para a ciática, a espinhela caída, o sol, as aftas e outras maleitas.",
         ["reza-dor-ciatica", "reza-espinhela-caida", "reza-talhar-o-sol", "reza-talhar-aftas", "talhar-o-ar"])]
if os.path.exists("rezas-textos-2.py"):
    for r in REZAS2:
        k = (r["slug"] + " " + r["h1"]).lower()
        if "consulta" not in k and any(w in k for w in ("prote", "energia", "cruz")): COLS[1][3].append(r["slug"])
NOMEP = {r["slug"]: (r["h1"], r["sub"]) for r in REZAS + (REZAS2 if os.path.exists("rezas-textos-2.py") else [])}
NOMEP.update({"talhar-o-ar": ("Talhar o Ar", "Para quem «apanhou um ar»."), "talhar-o-medo": ("Cura do Medo · Talhar o Medo", "Para quem se assustou.")})
for slug, h1, sub, lista in COLS:
    url = f"{SITE}/{slug}"; titulo = f"{h1}: a tradição portuguesa"; desc = sub + " Com o Mestre Alberto, em Fafe e à distância."
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "name": titulo, "description": desc, "url": url, "inLanguage": "pt", "author": AUTOR, "publisher": EDITOR},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Rezas e Orações", "item": SITE + "/rezas-e-oracoes"}, {"@type": "ListItem", "position": 3, "name": h1, "item": url}]}]}
    itens = "".join(f'<a href="/{s}"><span><b>🙏 {E(NOMEP[s][0])}</b><small>{E(NOMEP[s][1])}</small></span></a>' for s in dict.fromkeys(lista) if s in NOMEP)
    corpo = f"""  <section class="heroi">
    <h1><span class="az">{E(h1)}</span></h1>
    <p class="sub">{E(sub)}</p>
    <a class="cta" href="{WA}">Falar com o Mestre Alberto</a>
  </section>
  <section><div class="doze">{itens}</div></section>
  <section class="cartao texto"><p style="font-size:.9rem;color:var(--suave)">⚠️ {E(REZ["CUIDADO"])} Perante qualquer sintoma, sobretudo em crianças, procure sempre um profissional de saúde.</p>
  <div class="ligas">{"".join(f'<a href="/{c[0]}">{E(c[1])}</a>' for c in COLS if c[0] != slug)}<a href="/rezas-e-oracoes">🙏 Todas as rezas</a><a href="/benzimentos">✝️ Benzimentos</a></div></section>
"""
    open(f"{slug}.html", "w", encoding="utf-8").write(cabeca(titulo, desc, url, SITE + "/og-image.jpg", ld, APROVADO) + corpo + RODAPE)
s = open("rezas-e-oracoes.html", encoding="utf-8").read()
if "rezas-para-criancas" not in s:
    s = s.replace('  <section><div class="doze">', '<section class="cartao" style="text-align:center"><div class="ligas">' + "".join(f'<a href="/{c[0]}">{E(c[1])}</a>' for c in COLS) + "</div></section>\n  <section><div class=\"doze\">", 1)
    open("rezas-e-oracoes.html", "w", encoding="utf-8").write(s)
print(len(COLS), "colecções de rezas")

# ── Arcanos Menores (56) — arcanos-menores-textos.py; montra /arcanos-menores. Imagens do baralho dele em cartas/menores/.
if os.path.exists("arcanos-menores-textos.py"):
    AM = {}; exec(open("arcanos-menores-textos.py", encoding="utf-8").read(), AM); MEN = AM["MENORES"]; NAI = AM["NAIPES"]
    NOME_N = {"paus": "Paus", "copas": "Copas", "espadas": "Espadas", "ouros": "Ouros"}
    for k, c in enumerate(MEN):
        url = f"{SITE}/{c['slug']}"; img = f"{SITE}/cartas/menores/{c['img']}"
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "Article", "headline": c["titulo"], "description": c["desc"], "image": img, "inLanguage": "pt", "author": AUTOR, "publisher": EDITOR, "mainEntityOfPage": url},
            {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Arcanos Menores", "item": SITE + "/arcanos-menores"}, {"@type": "ListItem", "position": 3, "name": c["nome"], "item": url}]}]}
        mesmo = [x for x in MEN if x["naipe"] == c["naipe"] and x["slug"] != c["slug"]]
        corpo_c = AM.get("CORPO", {}).get(c["slug"]) or f"""<h2>O significado do {E(c['nome'])}</h2><p>{E(c['geral'])}</p>
    <h2>No amor</h2><p>{E(c['amor'])}</p>
    <h2>No trabalho e no dinheiro</h2><p>{E(c['trabalho'])}</p>
    <h2>Invertida</h2><p>{E(c['invertida'])}</p>
    <h2>O conselho da carta</h2><p>{E(c['conselho'])}{AM.get('LIGA', {}).get(c['slug'], '')}</p>{"".join(f"<h2>{E(h)}</h2><p>{p}</p>" for h, p in AM.get("EXTRA", {}).get(c["slug"], []))}"""   # O-980: cartas com o corpo escrito à medida
        corpo = f"""  <section class="heroi">
    <img src="/cartas/menores/{c['img']}" alt="Carta {E(c['nome'])} do baralho do Mestre Alberto" width="200" style="border-radius:.8rem;box-shadow:0 10px 40px #0008" />
    <h1><span class="az">{E(c['nome'])}</span></h1>
    <p class="sub">Arcano Menor · naipe de {NOME_N[c['naipe']]} · {E(", ".join(c['palavras']))}</p>{AM.get("TOPO", {}).get(c["slug"], "")}
  </section>
  <section class="cartao texto">
    {corpo_c}
    <p style="color:var(--suave)">{E(NAI[c['naipe']])}</p>
  </section>
  <section class="cartao" style="text-align:center">
    <h2>Tire as suas cartas</h2><p>Faça uma tiragem no <a href="/tarot-gratis">Tarot Grátis</a> ou peça uma leitura ao Mestre Alberto.</p>
    <a class="cta" href="{WA}">Falar com o Mestre Alberto</a>
    <h2 style="margin-top:1.4rem">Outras cartas de {NOME_N[c['naipe']]}</h2><div class="ligas">{"".join(f'<a href="/{x["slug"]}">{E(x["nome"])}</a>' for x in mesmo)}<a href="/arcanos-menores">Todos os Arcanos Menores</a><a href="/arcanos">Os 22 Arcanos Maiores</a></div>
  </section>
"""
        open(f"{c['slug']}.html", "w", encoding="utf-8").write(cabeca(c["titulo"], c["desc"], url, img, ld, APROVADO) + corpo + RODAPE)
    url = SITE + "/arcanos-menores"; titulo = "Os 56 Arcanos Menores do Tarot: significado de cada carta"
    desc = "O significado das 56 cartas dos Arcanos Menores do Tarot — Paus, Copas, Espadas e Ouros — no amor, no trabalho e invertidas, com o baralho do Mestre Alberto."
    ld = {"@context": "https://schema.org", "@graph": [{"@type": "CollectionPage", "name": titulo, "description": desc, "url": url, "inLanguage": "pt", "author": AUTOR, "publisher": EDITOR},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Arcanos Menores", "item": url}]}]}
    blocos = "".join(f'<section class="cartao" style="margin-bottom:1rem"><h2>{NOME_N[n]}</h2><p style="text-align:center;color:var(--suave)">{E(NAI[n])}</p><div class="doze">'
                     + "".join(f'<a href="/{x["slug"]}"><img src="/cartas/menores/{x["img"]}" alt="" width="46" style="width:2.9rem;height:auto;border-radius:.3rem" loading="lazy"><span><b>{E(x["nome"])}</b><small>{E(", ".join(x["palavras"][:3]))}</small></span></a>' for x in MEN if x["naipe"] == n)
                     + "</div></section>" for n in ("paus", "copas", "espadas", "ouros"))
    corpo = f"""  <section class="heroi"><h1><span class="az">Os 56 Arcanos Menores</span></h1>
    <p class="sub">As cartas do dia a dia: os quatro naipes do Tarot e o que cada carta diz no amor, no trabalho e invertida.</p></section>
  {blocos}
  <section class="cartao" style="text-align:center"><div class="ligas"><a href="/arcanos">Os 22 Arcanos Maiores</a><a href="/tarot-gratis">🃏 Tarot Grátis</a><a href="/tarot-por-tema">Tarot por tema</a><a href="/combinacoes-de-tarot">Combinações de Tarot</a></div></section>
"""
    open("arcanos-menores.html", "w", encoding="utf-8").write(cabeca(titulo, desc, url, SITE + "/og-image.jpg", ld, APROVADO) + corpo + RODAPE)
    print(len(MEN), "arcanos menores + /arcanos-menores")

# ── Ascendente e Lua em cada signo (24) — ascendente-lua-textos.py: /ascendente-em-<signo>, /lua-em-<signo>.
if os.path.exists("ascendente-lua-textos.py"):
    AL = {}; exec(open("ascendente-lua-textos.py", encoding="utf-8").read(), AL)
    nm = lambda x: x["pt"] if x["pt"] == x["br"] else f"{x['pt']} ({x['br']})"
    for tipo, lista, campos, liga, nome_t in (
            ("ascendente-em", AL["ASCENDENTE"], [("A primeira impressão", "aparencia"), ("A personalidade", "personalidade"), ("No amor", "amor"), ("O caminho", "caminho")], ("/ascendente", "Calcular o seu Ascendente"), "Ascendente"),
            ("lua-em", AL["LUA"], [("Como sente", "emocoes"), ("No amor", "amor"), ("O que a acalma", "acalma"), ("O desafio", "desafio")], ("/mapa-astral", "Ver o seu Mapa Astral"), "Lua")):
        for i, t in enumerate(lista):
            s0 = S[i]; slug = f"{tipo}-{s0['slug']}"; url = f"{SITE}/{slug}"; h1 = f"{nome_t} em {nm(s0)}"
            ld = {"@context": "https://schema.org", "@graph": [
                {"@type": "Article", "headline": t["titulo"], "description": t["desc"], "image": f"{SITE}/signos/{SIGIMG[i]}", "inLanguage": "pt", "author": AUTOR, "publisher": EDITOR, "mainEntityOfPage": url},
                {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
                    {"@type": "ListItem", "position": 2, "name": "Os 12 Signos", "item": SITE + "/signos-do-zodiaco"}, {"@type": "ListItem", "position": 3, "name": h1, "item": url}]}]}
            secs = "".join(f"<h2>{E(h)}</h2><p>{E(t[c])}</p>" for h, c in campos)
            if tipo == "lua-em":  # ronda SEO 08/12: ligações no texto à Lua Nova e à Lua Cheia
                secs += (f'<p>A Lua fica em {E(s0["pt"])} cerca de dois dias e meio de cada vez e volta a este signo todos os meses. '
                         f'Uma vez por ano é aqui que acontece a <a href="/lua-nova">Lua Nova</a> (quando o Sol também está em {E(s0["pt"])}) e, '
                         f'cerca de seis meses depois, a <a href="/lua-cheia">Lua Cheia</a>, com o Sol no signo oposto.</p>')
            corpo = f"""  <section class="heroi">
    <img class="foto-mestre" src="/signos/{SIGIMG[i]}" alt="{E(h1)}" width="120" height="120" />
    <h1><span class="az">{GLIFO[i]}︎ {E(h1)}</span></h1>
  </section>
  <section class="cartao texto"><p>{E(t['intro'])}</p>{secs}</section>
  <section class="cartao" style="text-align:center">
    <div class="ligas"><a href="{liga[0]}">{liga[1]}</a><a href="/signo/{s0['slug']}">O signo {E(s0['pt'])}</a><a href="/horoscopo-de-amanha/{s0['slug']}">{E(s0['pt'])} amanhã: o horóscopo</a><a href="/{'lua-em' if tipo == 'ascendente-em' else 'ascendente-em'}-{s0['slug']}">{'Lua' if tipo == 'ascendente-em' else 'Ascendente'} em {E(s0['pt'])}</a>{'<a href="/venus-em-caranguejo">Vénus em Caranguejo</a>' if tipo == 'lua-em' and s0['slug'] == 'caranguejo' else ''}</div>
    <h2>{nome_t} nos outros signos</h2><div class="ligas">{"".join(f'<a href="/{tipo}-{x["slug"]}">{GLIFO[j]}︎ {E(x["pt"])}</a>' for j, x in enumerate(S) if j != i)}</div>
  </section>
"""
            open(f"{slug}.html", "w", encoding="utf-8").write(cabeca(t["titulo"], t["desc"], url, f"{SITE}/signos/{SIGIMG[i]}", ld, APROVADO) + corpo + RODAPE)
    # as páginas dos signos ganham as ligações ao Ascendente e à Lua
    for i, s0 in enumerate(S):
        f = f"signo/{s0['slug']}.html"; x = open(f, encoding="utf-8").read()
        if "ascendente-em-" not in x:
            x = x.replace('<div class="ligas"><a href="/horoscopo-do-dia#s', f'<div class="ligas"><a href="/ascendente-em-{s0["slug"]}">Ascendente em {E(s0["pt"])}</a><a href="/lua-em-{s0["slug"]}">Lua em {E(s0["pt"])}</a><a href="/horoscopo-do-dia#s', 1)
            open(f, "w", encoding="utf-8").write(x)
    print("24 páginas de Ascendente e Lua")

# ── Ronda 4 (31/10/2026, «mais variantes para os signos e o tarot»): compatibilidades (78 pares), Vénus e Marte (24),
#    horóscopo chinês (12, com os anos REAIS do horoscopo-chines-dados.js), signo no Tarot (12), tiragens (6).
nm = lambda x: x["pt"] if x["pt"] == x["br"] else f"{x['pt']} ({x['br']})"
ARC_SLUG = {}   # nome do arcano maior → slug da página dele
import glob as _g
for f in sorted(_g.glob("arcano-*.html")):
    m = re.search(r"<h1[^>]*>(.*?)</h1>", open(f, encoding="utf-8").read(), re.S)
    if m: ARC_SLUG[re.sub(r"<[^>]+>", "", m.group(1)).strip()] = f[:-5]
# 01/11/2026 (ele, SEO passo 2): «Perguntas frequentes» próprias de cada página — dão o texto que faltava (o Google prefere
# 300+ palavras) e o Google pode mostrá-las como respostas. Vivem em faq-textos*.py: FAQ = {slug: [(pergunta, resposta), ...]}.
FAQ = {}
for _f in sorted(glob.glob("faq-textos*.py")):
    _d = {}
    try: exec(open(_f, encoding="utf-8").read(), _d)
    except Exception as _e: print("⚠️ ficou de fora (ainda a ser escrito ou com erro):", _f, _e); continue
    FAQ.update(_d.get("FAQ", {}))

PAR_ESPECIAL = {   # 01/12/2026 (O-769, ordem dele pelo painel): 21 apar., 0 cliques, pos. 8,2 — a nota 2/5 no título afastava; fica na página
    "compatibilidade-balanca-e-capricornio": ("Balança e Capricórnio combinam? Amor, desafios e conselho",
        "Libra e Capricórnio admiram-se: o charme de um, a ambição do outro. Como se dão no amor e na amizade, onde vão discutir e o conselho para o casal durar.")}
def pagina(slug, titulo, desc, img, migalhas, corpo):
    url = f"{SITE}/{slug}"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": titulo, "description": desc, "image": img, "inLanguage": "pt", "author": AUTOR, "publisher": EDITOR, "mainEntityOfPage": url},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate([("Início", "/")] + migalhas + [(titulo.split(":")[0], "/" + slug)])]}]}
    if FAQ.get(slug):
        corpo += '  <section class="cartao texto"><h2>Perguntas frequentes</h2>\n' + "".join(f"    <h3>{E(q)}</h3><p>{E(r)}</p>\n" for q, r in FAQ[slug]) + "  </section>\n"
        ld["@graph"].append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in FAQ[slug]]})
    open(f"{slug}.html", "w", encoding="utf-8").write(cabeca(titulo, desc, url, img, ld, APROVADO) + corpo + RODAPE)

if os.path.exists("compat-textos-a.py") and os.path.exists("compat-textos-b.py"):
    CA = {}; exec(open("compat-textos-a.py", encoding="utf-8").read(), CA); CB = {}; exec(open("compat-textos-b.py", encoding="utf-8").read(), CB)
    COMP = {(c["i"], c["j"]): c for c in CA["COMPAT_A"] + CB["COMPAT_B"]}
    cslug = lambda i, j: f"compatibilidade-{S[min(i,j)]['slug']}-e-{S[max(i,j)]['slug']}"
    for (i, j), c in COMP.items():
        a, b = S[i], S[j]; nome = f"{a['pt']} e {b['pt']}"
        corpo = f"""  <section class="heroi">
    <div style="display:flex;gap:.8rem;justify-content:center"><img class="foto-mestre" src="/signos/{SIGIMG[i]}" alt="{E(a['pt'])}" width="100" height="100" /><img class="foto-mestre" src="/signos/{SIGIMG[j]}" alt="{E(b['pt'])}" width="100" height="100" /></div>
    <h1><span class="az">{E(nome)}</span></h1>
    <p class="sub">Compatibilidade no amor e na amizade · afinidade <span style="color:var(--ouro)">{"♥" * c['nota']}{"♡" * (5 - c['nota'])}</span></p>
  </section>
  <section class="cartao texto"><p>{E(c['resumo'])}</p>
    <h2>{E(nome)} no amor</h2><p>{E(c['amor'])}</p><h2>{E(nome)} na amizade</h2><p>{E(c['amizade'])}</p>
    <h2>Os desafios</h2><p>{E(c['desafios'])}</p><h2>O conselho</h2><p>{E(c['conselho'])}</p>
    <p style="color:var(--suave);font-size:.95rem">O signo solar é só uma parte do mapa. Para ver a relação a sério, compare os dois mapas no <a href="/mapa-do-casal">Mapa do Casal</a> ou na <a href="/compatibilidade">Compatibilidade</a> com as datas de nascimento.</p>
  </section>
  <section class="cartao" style="text-align:center">
    <h2>{E(a['pt'])} com os outros signos</h2><div class="ligas">{"".join(f'<a href="/{cslug(i, k)}">{GLIFO[k]}︎ {E(S[k]["pt"])}</a>' for k in range(12) if k != j)}</div>
    {"" if i == j else f'<h2>{E(b["pt"])} com os outros signos</h2><div class="ligas">' + "".join(f'<a href="/{cslug(j, k)}">{GLIFO[k]}︎ {E(S[k]["pt"])}</a>' for k in range(12) if k != i) + "</div>"}
    <p>Tem dúvidas sobre a sua relação? <a href="/tarot-do-amor">Tarot do Amor</a> · <a href="{WA}">Falar com o Mestre Alberto</a></p>
  </section>
"""
        # 19/11/2026 (pedido dele, aba Google «aparecem mas quase ninguém entra»): título com a pergunta da pesquisa e a nota
        # de afinidade que a página mostra (♥ 1–5); descrição a prometer o que a página tem. O titulos-brasil.py junta (Áries) etc.
        _br = lambda x: {"Carneiro": "Carneiro (Áries)", "Gémeos": "Gémeos (Gêmeos)", "Caranguejo": "Caranguejo (Câncer)", "Balança": "Balança (Libra)"}.get(x, x)
        _tit = (f"{a['pt']} com {a['pt']} combina? Nota {c['nota']}/5 no amor" if i == j else f"{a['pt']} e {b['pt']} combinam? Nota {c['nota']}/5 no amor")
        _par = f"{_br(a['pt'])} com {a['pt']}" if i == j else f"{_br(a['pt'])} e {_br(b['pt'])}"
        _des = f"{_par}: afinidade {c['nota']} em 5. Como se dão no amor e na amizade, onde vão discutir e o conselho do Mestre Alberto para ficarem bem."
        if len(_des) > 158: _des = f"{_par}: afinidade {c['nota']} em 5. O amor, a amizade, onde vão discutir e o conselho do Mestre Alberto."
        if cslug(i, j) in PAR_ESPECIAL: _tit, _des = PAR_ESPECIAL[cslug(i, j)]   # 01/12/2026 (O-769): pares com aparições e 0 cliques
        pagina(cslug(i, j), _tit, _des, f"{SITE}/signos/{SIGIMG[i]}", [("Compatibilidade entre signos", "/compatibilidade-entre-signos")], corpo)
    grelha = "".join(f'<section class="cartao" style="margin-bottom:1rem"><h2>{GLIFO[i]}︎ {E(nm(S[i]))}</h2><div class="ligas">' + "".join(f'<a href="/{cslug(i, k)}">{E(S[i]["pt"])} e {E(S[k]["pt"])}</a>' for k in range(12)) + "</div></section>" for i in range(12))
    corpo = f"""  <section class="heroi"><h1><span class="az">Compatibilidade entre Signos</span></h1>
    <p class="sub">Os 78 pares do zodíaco: como se dão no amor e na amizade, os desafios e o conselho para cada casal.</p></section>
  {grelha}
  <section class="cartao" style="text-align:center"><div class="ligas"><a href="/compatibilidade">Calcular com as datas de nascimento</a><a href="/mapa-do-casal">Mapa do Casal</a><a href="/signos-do-zodiaco">Os 12 Signos</a></div></section>
"""
    pagina("compatibilidade-entre-signos", "Compatibilidade entre Signos: os 78 pares no amor", "A compatibilidade entre os 12 signos do zodíaco no amor e na amizade: os 78 pares, os desafios e o conselho do Mestre Alberto para cada casal.", SITE + "/og-image.jpg", [], corpo)
    for i, s0 in enumerate(S):
        f = f"signo/{s0['slug']}.html"; x = open(f, encoding="utf-8").read()
        if "compatibilidade-" + s0["slug"] not in x and "-e-" + s0["slug"] not in x:
            bloco = f'<h2>Compatibilidade de {E(s0["pt"])} com cada signo</h2><div class="ligas">' + "".join(f'<a href="/{cslug(i, k)}">{GLIFO[k]}︎ {E(S[k]["pt"])}</a>' for k in range(12)) + "</div>\n"
            x = x.replace("  <section class=\"cartao\" style=\"text-align:center\">\n    <h2>Quer saber o que as cartas dizem para si?</h2>", "  <section class=\"cartao\" style=\"text-align:center\">" + bloco + "  </section>\n  <section class=\"cartao\" style=\"text-align:center\">\n    <h2>Quer saber o que as cartas dizem para si?</h2>", 1)
            open(f, "w", encoding="utf-8").write(x)
    print(len(COMP), "compatibilidades + /compatibilidade-entre-signos")

if os.path.exists("venus-marte-textos.py"):
    VM = {}; exec(open("venus-marte-textos.py", encoding="utf-8").read(), VM)
    for tipo, lista, campos, nome_t in (("venus-em", VM["VENUS"], [("Como ama", "ama"), ("O que a atrai", "atrai"), ("A sedução", "seduz"), ("O desafio", "desafio")], "Vénus"),
                                        ("marte-em", VM["MARTE"], [("A energia", "energia"), ("O desejo", "desejo"), ("Trabalho e ambição", "trabalho"), ("O desafio", "desafio")], "Marte")):
        for i, t in enumerate(lista):
            s0 = S[i]; outro = "marte-em" if tipo == "venus-em" else "venus-em"
            corpo = f"""  <section class="heroi"><img class="foto-mestre" src="/signos/{SIGIMG[i]}" alt="" width="120" height="120" />
    <h1><span class="az">{E(nome_t)} em {E(nm(s0))}</span></h1></section>
  <section class="cartao texto"><p>{E(t['intro'])}</p>{"".join(f"<h2>{E(h)}</h2><p>{E(t[c])}</p>" for h, c in campos)}{VM.get("EXTRA", {}).get(f"{tipo}-{s0['slug']}", "")}</section>
  <section class="cartao" style="text-align:center"><div class="ligas"><a href="/mapa-amor">Descobrir a sua Vénus e o seu Marte</a><a href="/{outro}-{s0['slug']}">{'Marte' if tipo == 'venus-em' else 'Vénus'} em {E(s0['pt'])}</a><a href="/signo/{s0['slug']}">O signo {E(s0['pt'])}</a></div>
    <h2>{nome_t} nos outros signos</h2><div class="ligas">{"".join(f'<a href="/{tipo}-{x["slug"]}">{GLIFO[j]}︎ {E(x["pt"])}</a>' for j, x in enumerate(S) if j != i)}</div></section>
"""
            pagina(f"{tipo}-{s0['slug']}", t["titulo"], t["desc"], f"{SITE}/signos/{SIGIMG[i]}", [("Os 12 Signos", "/signos-do-zodiaco")], corpo)
    print("24 páginas de Vénus e Marte")

if os.path.exists("chines-tarot-textos.py"):
    CT = {}; exec(open("chines-tarot-textos.py", encoding="utf-8").read(), CT)
    dados = json.loads(re.search(r"window\.ANO_CHINES = (\{.*\});?", open("horoscopo-chines-dados.js", encoding="utf-8").read(), re.S).group(1))
    anos = dados["anos"]; ELEM_C = ["Madeira", "Madeira", "Fogo", "Fogo", "Terra", "Terra", "Metal", "Metal", "Água", "Água"]
    MESES_C = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
    fmt = lambda d: f"{int(d[8:10])} {MESES_C[int(d[5:7]) - 1]} {d[:4]}"
    for k, t in enumerate(CT["CHINES"]):
        linhas = []
        for n, y in enumerate(anos[:-1]):
            if (y["a"] - 4) % 12 == k and 1924 <= y["a"] <= 2031:
                import datetime as _dt
                fim = (_dt.date.fromisoformat(anos[n + 1]["d"]) - _dt.timedelta(days=1)).isoformat()
                linhas.append(f'<li><b>{y["a"]}</b> · {ELEM_C[(y["a"] - 4) % 10]} — de {fmt(y["d"])} a {fmt(fim)}</li>')
        corpo = f"""  <section class="heroi"><h1><span class="az">{E(t['nome'])}</span></h1>
    <p class="sub">Horóscopo Chinês · elemento fixo: {E(t['elemento_fixo'])}</p></section>
  <section class="cartao texto"><h2>A personalidade</h2><p>{E(t['personalidade'])}</p><h2>No amor</h2><p>{E(t['amor'])}</p>
    <h2>No trabalho</h2><p>{E(t['trabalho'])}</p><h2>Afinidades</h2><p>{E(t['afinidades'])}</p><h2>O conselho</h2><p>{E(t['conselho'])}</p>
    <h2>Os anos do {E(t['nome'])}</h2><p style="color:var(--suave);font-size:.95rem">O ano chinês começa na Lua Nova de fim de janeiro ou de fevereiro: quem nasceu antes dessa data pertence ao animal do ano anterior. Datas calculadas com o Swiss Ephemeris.</p><ul>{"".join(linhas)}</ul></section>
  <section class="cartao" style="text-align:center"><div class="ligas"><a href="/horoscopo-chines">Descobrir o seu animal</a>{"".join(f'<a href="/horoscopo-chines-{x["slug"]}">{E(x["nome"])}</a>' for x in CT["CHINES"] if x is not t)}</div></section>
"""
        pagina(f"horoscopo-chines-{t['slug']}", t["titulo"], t["desc"], SITE + "/og-image.jpg", [("Horóscopo Chinês", "/horoscopo-chines")], corpo)
    # 21/11/2026 (O-634): «<signo> amanhã: o horóscopo» nas ligações de /ascendente-em, /lua-em, /<signo>-no-tarot e /decanatos-
    # (ao vivo só nas de Carneiro, mexidas à mão; as dos outros signos entram quando o gerador correr)
    for i, t in enumerate(CT["SIGNO_TAROT"]):
        s0 = S[i]; arc = ARC_SLUG.get(t["arcano"]); img = f"{SITE}/cartas/partilha/" + (arc[7:] + ".jpg" if arc else "") if arc else SITE + "/og-image.jpg"
        corpo = f"""  <section class="heroi"><img class="foto-mestre" src="/signos/{SIGIMG[i]}" alt="" width="110" height="110" />
    <h1><span class="az">{E(nm(s0))} no Tarot</span></h1><p class="sub">A carta do signo: <b>{E(t['arcano'])}</b></p></section>
  <section class="cartao texto"><h2>Porque é a carta de {E(s0['pt'])}</h2><p>{E(t['ligacao'])}</p><h2>A lição da carta</h2><p>{E(t['licao'])}</p><h2>O conselho</h2><p>{E(t['conselho'])}</p></section>
  <section class="cartao" style="text-align:center"><div class="ligas">{f'<a href="/{arc}">O significado de {E(t["arcano"])}</a>' if arc else ""}<a href="/signo/{s0['slug']}">O signo {E(s0['pt'])}</a><a href="/horoscopo-de-amanha/{s0['slug']}">{E(s0['pt'])} amanhã: o horóscopo</a><a href="/carta-de-tarot">A sua carta de nascimento</a></div>
    <h2>Os outros signos no Tarot</h2><div class="ligas">{"".join(f'<a href="/{x["slug"]}-no-tarot">{GLIFO[j]}︎ {E(x["pt"])}</a>' for j, x in enumerate(S) if j != i)}</div></section>
"""
        pagina(f"{s0['slug']}-no-tarot", t["titulo"], t["desc"], img, [("Os 12 Signos", "/signos-do-zodiaco")], corpo)
    for t in CT["TIRAGENS"]:
        pos = "".join(f"<li><b>{E(a)}</b> — {E(b)}</li>" for a, b in t["posicoes"])
        corpo = f"""  <section class="heroi"><h1><span class="az">{E(t['nome'])}</span></h1></section>
  <section class="cartao texto"><p>{E(t['intro'])}</p><h2>As posições</h2><ul>{pos}</ul><h2>Como se faz</h2><p>{E(t['como'])}</p>
    <h2>Quando usar</h2><p>{E(t['quando'])}</p><h2>Um exemplo</h2><p>{E(t['exemplo'])}</p></section>
  <section class="cartao" style="text-align:center"><a class="cta" href="/tarot-gratis">Fazer uma tiragem grátis</a>
    <h2 style="margin-top:1.2rem">Outras tiragens</h2><div class="ligas">{"".join(f'<a href="/{x["slug"]}">{E(x["nome"])}</a>' for x in CT["TIRAGENS"] if x is not t)}<a href="/arcanos">Os Arcanos Maiores</a><a href="/arcanos-menores">Os Arcanos Menores</a><a href="/combinacoes-de-tarot">Combinações de Tarot</a></div></section>
"""
        pagina(t["slug"], t["titulo"], t["desc"], SITE + "/og-image.jpg", [("Tarot por tema", "/tarot-por-tema")], corpo)
    print("12 animais chineses + 12 signos no Tarot +", len(CT["TIRAGENS"]), "tiragens")

# ── Rezas, lote 3 (das transcrições dos vídeos dele) — rezas-textos-3.py, mesmo molde.
if os.path.exists("rezas-textos-3.py"):
    R3 = {}; exec(open("rezas-textos-3.py", encoding="utf-8").read(), R3); REZAS3 = R3["REZAS3"]
    tudo = REZAS + (REZAS2 if os.path.exists("rezas-textos-2.py") else []) + REZAS3
    for r in REZAS3:
        secs = "".join(f"<h2>{E(h)}</h2><p>{p}</p>" for h, p in r["seccoes"]) + (EXCERTO(r["reza"]) if r.get("reza") else "")
        aviso = f'<p style="font-size:.9rem;color:var(--suave)">⚠️ {E(r.get("aviso") or REZ["CUIDADO"])}</p>'
        outras = "".join(f'<a href="/{x["slug"]}">{E(x["menu"])}</a>' for x in REZAS3 if x is not r) + '<a href="/rezas-e-oracoes">🙏 Todas as rezas</a><a href="/benzimentos">✝️ Benzimentos</a>'
        corpo = f"""  <section class="heroi">
    <img class="foto-mestre" src="/mestre-roda.jpg" alt="Mestre Alberto" width="120" height="120" />
    <h1><span class="az">{E(r['h1'])}</span></h1>
    <p class="sub">{E(r['sub'])}</p>
    <a class="cta" href="{WA}">Pedir esta reza ao Mestre Alberto</a>
  </section>
  <section class="cartao texto">{secs}{aviso}</section>
  <section class="cartao" style="text-align:center">
    <h2>O Mestre Alberto faz esta reza</h2>
    <p>No <a href="/tarologo-fafe">consultório em Fafe</a> ou à distância, para Portugal, Brasil e todo o mundo.</p>
    <a class="cta" href="{WA}">Marcar pelo WhatsApp</a>
    <h2 style="margin-top:1.4rem">Outras rezas</h2><div class="ligas">{outras}</div>
  </section>
"""
        pagina(r["slug"], r["titulo"], r["desc"], SITE + "/og-image.jpg", [("Rezas e Orações", "/rezas-e-oracoes")], corpo)
    s = open("rezas-e-oracoes.html", encoding="utf-8").read()
    if REZAS3[0]["slug"] not in s:
        extra = "".join(f'<a href="/{r["slug"]}"><span><b>🙏 {E(r["h1"])}</b><small>{E(r["sub"])}</small></span></a>' for r in REZAS3)
        s = s.replace("</div></section>\n  <section class=\"cartao texto\">", extra + "</div></section>\n  <section class=\"cartao texto\">", 1); open("rezas-e-oracoes.html", "w", encoding="utf-8").write(s)
    print(len(REZAS3), "rezas (lote 3)")

# ── Histórias e Lendas — historias-textos.py (Fátima, São Bentinho, lendas portuguesas, a Justiça de Fafe). Montra /historias-e-lendas.
if os.path.exists("historias-textos.py"):
    HI = {}; exec(open("historias-textos.py", encoding="utf-8").read(), HI); HIS = HI["HISTORIAS"]
    for k, p in enumerate(HIS):
        viz = [HIS[(k + d) % len(HIS)] for d in (1, 2, -1)]
        corpo = f"""  <section class="heroi">
    <h1><span class="az">{E(p['titulo_curto'])}</span></h1>
    <p class="sub">{E(p['tipo'])} · contada pelo Mestre Alberto</p>
  </section>
  <section class="cartao texto">{"".join(f"<p>{E(x)}</p>" for x in p["historia"])}
    <h2>{E(p.get('h2_ensina', 'O que nos ensina'))}</h2><blockquote style="font-family:var(--serifa);font-size:1.3rem;font-style:italic;color:var(--ouro);border-left:3px solid var(--ouro);margin:0;padding:.3rem 0 .3rem 1rem">{E(p['moral'])}</blockquote>
    <h2>{E(p.get('h2_vida', 'Para a sua vida'))}</h2><p>{E(p['reflexao'])}</p>
  </section>
  <section class="cartao" style="text-align:center">
    <h2>Outras histórias</h2><div class="ligas">{"".join(f'<a href="/{v["slug"]}">{E(v["titulo_curto"])}</a>' for v in viz)}<a href="/historias-e-lendas">📜 Histórias e Lendas</a><a href="/parabolas">📖 Parábolas</a></div>
    <a class="cta" href="{WA}">Falar com o Mestre Alberto</a>
  </section>
"""
        pagina(p["slug"], p["titulo"], p["desc"], SITE + "/og-image.jpg", [("Histórias e Lendas", "/historias-e-lendas")], corpo)
    grelha = "".join(f'<a href="/{p["slug"]}"><span><b>📜 {E(p["titulo_curto"])}</b><small>{E(p["tipo"])} · {E(p["moral"][:100])}</small></span></a>' for p in HIS)
    corpo = f"""  <section class="heroi"><h1><span class="az">Histórias e Lendas</span></h1>
    <p class="sub">As lendas de Portugal e as histórias de fé que passam de geração em geração, contadas pelo Mestre Alberto.</p></section>
  <section><div class="doze">{grelha}</div></section>
  <section class="cartao" style="text-align:center"><div class="ligas"><a href="/lendas-de-lisboa">🏰 Lendas de Lisboa</a><a href="/lendas-de-coimbra">⛲ Lendas de Coimbra</a><a href="/lendas-brasileiras">🇧🇷 Lendas Brasileiras</a><a href="/lendas-urbanas">👻 Lendas Urbanas</a><a href="/lendas-historicas">⚔️ Lendas Históricas</a><a href="/sexta-feira-13">🔢 Sexta-feira 13</a><a href="/parabolas">📖 Parábolas</a><a href="/rezas-e-oracoes">🙏 Rezas e Orações</a><a href="/tarologo-fafe">📍 Fafe</a></div></section>
"""
    pagina("historias-e-lendas", "Mitos e Lendas de Portugal: histórias de fé e tradição", "Mitos e lendas de Portugal contados pelo Mestre Alberto: a Justiça de Fafe, o Galo de Barcelos, o Milagre das Rosas e a diferença entre mito e lenda.", SITE + "/og-image.jpg", [], corpo)
    s = open("parabolas.html", encoding="utf-8").read()
    if "historias-e-lendas" not in s:
        s = s.replace('<a href="/rezas-e-oracoes">🙏 Rezas e Orações</a>', '<a href="/historias-e-lendas">📜 Histórias e Lendas</a><a href="/rezas-e-oracoes">🙏 Rezas e Orações</a>', 1); open("parabolas.html", "w", encoding="utf-8").write(s)
    print(len(HIS), "histórias e lendas + /historias-e-lendas")

# ── Casas, planetas, elementos, modalidades e «cartas do Tarot para…» — astro-tarot-extra-textos.py.
if os.path.exists("astro-tarot-extra-textos.py"):
    AX = {}; exec(open("astro-tarot-extra-textos.py", encoding="utf-8").read(), AX)
    PT2SLUG = {s0["pt"]: s0["slug"] for s0 in S}
    sig_lig = lambda nomes: "".join(f'<a href="/signo/{PT2SLUG[n]}">{E(n)}</a>' for n in nomes if n in PT2SLUG)
    def grupo(lista, campos, migalha, extra=lambda t: ""):
        for t in lista:
            corpo = f"""  <section class="heroi"><h1><span class="az">{E(t['nome'])}</span></h1>{f'<p class="sub">{E(t["tema"])}</p>' if t.get("tema") else ""}</section>
  <section class="cartao texto">{"".join(f"<h2>{E(h)}</h2><p>{E(t[c])}</p>" for h, c in campos)}{extra(t)}</section>
  <section class="cartao" style="text-align:center"><div class="ligas">{"".join(f'<a href="/{x["slug"]}">{E(x["nome"])}</a>' for x in lista if x is not t)}<a href="/mapa-astral">O seu Mapa Astral</a><a href="/signos-do-zodiaco">Os 12 Signos</a></div></section>
"""
            pagina(t["slug"], t["titulo"], t["desc"], SITE + "/og-image.jpg", migalha, corpo)
    grupo(AX["CASAS"], [("O significado", "significado"), ("Na sua vida", "na_vida"), ("Planetas nesta casa", "planetas"), ("O signo natural", "signo_natural")], [("Mapa Astral", "/mapa-astral")], lambda t: t.get("extra", ""))
    grupo(AX["PLANETAS"], [("O que representa", "simbolo"), ("No mapa natal", "no_mapa"), ("O que rege", "rege"), ("O ciclo", "ciclo")], [("Mapa Astral", "/mapa-astral")], lambda t: t.get("extra", ""))
    grupo(AX["ELEMENTOS"], [("A natureza", "natureza"), ("No amor", "amor"), ("Excesso e falta", "equilibrio")], [("Os 12 Signos", "/signos-do-zodiaco")], lambda t: '<h2>Os signos</h2><div class="ligas">' + sig_lig(t["signos"]) + "</div>")
    grupo(AX["MODALIDADES"], [("A natureza", "natureza"), ("Na sua vida", "na_vida")], [("Os 12 Signos", "/signos-do-zodiaco")], lambda t: '<h2>Os signos</h2><div class="ligas">' + sig_lig(t["signos"]) + "</div>")
    TODAS_C = {**ARC_SLUG}
    if os.path.exists("arcanos-menores-textos.py"): TODAS_C.update({c["nome"]: c["slug"] for c in MEN})
    for t in AX["CARTAS_TEMA"]:
        itens = "".join(f'<li><b>{f"<a href=\"/{TODAS_C[n]}\">{E(n)}</a>" if n in TODAS_C else E(n)}</b> — {E(d)}</li>' for n, d in t["cartas"])
        corpo = f"""  <section class="heroi"><h1><span class="az">{E(t['nome'])}</span></h1></section>
  <section class="cartao texto"><p>{E(t['intro'])}</p><ul>{itens}</ul><p style="color:var(--suave)">{E(t['nota'])}</p></section>
  <section class="cartao" style="text-align:center"><a class="cta" href="/tarot-gratis">Tirar as suas cartas grátis</a>
    <div class="ligas">{"".join(f'<a href="/{x["slug"]}">{E(x["nome"])}</a>' for x in AX["CARTAS_TEMA"] if x is not t)}<a href="/arcanos">Arcanos Maiores</a><a href="/arcanos-menores">Arcanos Menores</a></div></section>
"""
        pagina(t["slug"], t["titulo"], t["desc"], SITE + "/og-image.jpg", [("Tarot por tema", "/tarot-por-tema")], corpo)
    print("casas, planetas, elementos, modalidades e cartas por tema:", sum(len(AX[k]) for k in ("CASAS", "PLANETAS", "ELEMENTOS", "MODALIDADES", "CARTAS_TEMA")))

# ── As montras ganham as ligações às variantes novas (para nenhuma página ficar órfã).
def junta(f, marca, bloco):
    s = open(f, encoding="utf-8").read()
    if marca not in s:
        s = s.replace("</div>\n<script src=\"/vip-faixa.js\"", "", 0)
        s = s.replace("<footer>", bloco + "\n<footer>", 1); open(f, "w", encoding="utf-8").write(s)
L = lambda pares: "".join(f'<a href="/{a}">{E(b)}</a>' for a, b in pares if os.path.exists(a + ".html"))
junta("signos-do-zodiaco.html", "compatibilidade-entre-signos", '<section class="cartao" style="text-align:center"><h2>Mais astrologia</h2><div class="ligas">' + L([("compatibilidade-entre-signos", "Compatibilidade entre signos"), ("signos-que-combinam", "Signos que combinam"), ("datas-dos-signos", "Datas dos signos"), ("simbolos-dos-signos", "Símbolos dos signos"), ("aniversarios", "Quem faz anos hoje"), ("horoscopo-semanal", "Horóscopo semanal"), ("alinhamento-dos-planetas", "Alinhamento dos planetas"), ("astrologia-vedica", "Astrologia Védica"), ("signos-2026", "Signos 2026"), ("melhores-signos-2027", "Melhores signos 2027"), ("astrologia", "Astrologia hoje"), ("lua-azul", "Lua Azul"), ("cor-do-ano-2027", "Cor do Ano 2027"), ("horoscopo-chines", "Horóscopo Chinês"), ("elemento-fogo", "Os 4 elementos"), ("signos-cardinais", "Cardinais, fixos e mutáveis"), ("casa-1", "As 12 casas"), ("planeta-sol", "Os planetas"), ("astrologia-sideral", "Astrologia sideral"), ("astrologia-horaria", "Astrologia horária"), ("stellium-astrologia", "Stellium"), ("quiron-astrologia", "Quíron"), ("astrologia-sistemica", "Astrologia sistémica")]) + "".join(f'<a href="/{x}-no-tarot">{GLIFO[j]}︎ {E(S[j]["pt"])} no Tarot</a>' for j, x in enumerate(s0["slug"] for s0 in S) if os.path.exists(f"{x}-no-tarot.html")) + "</div></section>")
junta("tarot-por-tema.html", "tiragem-", '<section class="cartao" style="text-align:center"><h2>Mais Tarot</h2><div class="ligas">' + L([("arcanos", "Os 22 Arcanos Maiores"), ("arcanos-menores", "Os 56 Arcanos Menores"), ("combinacoes-de-tarot", "Combinações de Tarot"), ("tiragem-tres-cartas", "Tiragem de 3 cartas"), ("cartas-do-tarot-amor", "As cartas do amor"), ("cartas-do-tarot-sim-ou-nao", "Sim ou não"), ("historias-e-lendas", "Histórias e Lendas"), ("parabolas", "Parábolas")]) + "</div></section>")
print("montras ligadas")

# ── Ronda 5 (31/10/2026): Parábolas de Jesus, Fábulas de Esopo, Contos tradicionais (mesmo molde das histórias)
#    e Santos populares + Glossário das benzeduras.
def historias_grupo(lista, hub_slug, hub_nome, hub_titulo, hub_desc, hub_sub, icone):
    for k, p in enumerate(lista):
        viz = [lista[(k + d) % len(lista)] for d in (1, 2, -1)]
        corpo = f"""  <section class="heroi">
    <h1><span class="az">{E(p['titulo_curto'])}</span></h1>
    <p class="sub">{E(p['tipo'])} · contada pelo Mestre Alberto</p>
  </section>
  <section class="cartao texto">{"".join(f"<p>{E(x)}</p>" for x in p["historia"])}
    <h2>O que nos ensina</h2><blockquote style="font-family:var(--serifa);font-size:1.3rem;font-style:italic;color:var(--ouro);border-left:3px solid var(--ouro);margin:0;padding:.3rem 0 .3rem 1rem">{E(p['moral'])}</blockquote>
    <h2>Para a sua vida</h2><p>{E(p['reflexao'])}</p>
  </section>
  <section class="cartao" style="text-align:center">
    <h2>Outras</h2><div class="ligas">{"".join(f'<a href="/{v["slug"]}">{E(v["titulo_curto"])}</a>' for v in viz)}<a href="/{hub_slug}">{icone} {E(hub_nome)}</a><a href="/parabolas">📖 Parábolas</a><a href="/historias-e-lendas">📜 Histórias e Lendas</a></div>
    <a class="cta" href="{WA}">Falar com o Mestre Alberto</a>
  </section>
"""
        pagina(p["slug"], p["titulo"], p["desc"], SITE + "/og-image.jpg", [(hub_nome, "/" + hub_slug)], corpo)
    grelha = "".join(f'<a href="/{p["slug"]}"><span><b>{icone} {E(p["titulo_curto"])}</b><small>{E(p["moral"][:110])}</small></span></a>' for p in lista)
    corpo = f"""  <section class="heroi"><h1><span class="az">{E(hub_nome)}</span></h1><p class="sub">{E(hub_sub)}</p></section>
  <section><div class="doze">{grelha}</div></section>
  <section class="cartao" style="text-align:center"><div class="ligas"><a href="/parabolas">📖 Parábolas</a><a href="/historias-e-lendas">📜 Histórias e Lendas</a><a href="/rezas-e-oracoes">🙏 Rezas e Orações</a></div></section>
"""
    pagina(hub_slug, hub_titulo, hub_desc, SITE + "/og-image.jpg", [], corpo)
    for f in ("parabolas.html", "historias-e-lendas.html"):
        if os.path.exists(f):
            s = open(f, encoding="utf-8").read()
            if f'href="/{hub_slug}"' not in s:
                s = s.replace('<a href="/rezas-e-oracoes">🙏 Rezas e Orações</a>', f'<a href="/{hub_slug}">{icone} {E(hub_nome)}</a><a href="/rezas-e-oracoes">🙏 Rezas e Orações</a>', 1); open(f, "w", encoding="utf-8").write(s)
    return len(lista)
if os.path.exists("parabolas-classicas-textos.py"):
    PC = {}; exec(open("parabolas-classicas-textos.py", encoding="utf-8").read(), PC); PC = PC["CLASSICAS"]
    j = [p for p in PC if "Jesus" in p["tipo"]]; f_ = [p for p in PC if "Esopo" in p["tipo"]]
    print(historias_grupo(j, "parabolas-de-jesus", "Parábolas de Jesus", "Parábolas de Jesus: o significado e a lição de cada uma", "As parábolas de Jesus contadas de forma simples — o Filho Pródigo, o Bom Samaritano, o Semeador, os Talentos — e a lição de cada uma para a sua vida.", "As histórias do Evangelho que atravessam os séculos, contadas de forma simples.", "✝️"), "parábolas de Jesus",
          historias_grupo(f_, "fabulas-de-esopo", "Fábulas de Esopo", "Fábulas de Esopo: as histórias e a moral de cada uma", "As fábulas de Esopo recontadas — a Cigarra e a Formiga, a Lebre e a Tartaruga, o Leão e o Rato — e a moral de cada uma, para miúdos e graúdos.", "Animais que falam e lições que ficam para a vida.", "🦊"), "fábulas")
if os.path.exists("contos-textos.py"):
    CO = {}; exec(open("contos-textos.py", encoding="utf-8").read(), CO)
    print(historias_grupo(CO["CONTOS"], "contos-tradicionais", "Contos Tradicionais Portugueses", "Contos Tradicionais Portugueses: a Sopa de Pedra e outros", "Os contos tradicionais portugueses contados à lareira — a Sopa de Pedra e outros — com a lição de cada um, pelo Mestre Alberto.", "As histórias que os nossos avós contavam à lareira.", "🔥"), "contos tradicionais")
if os.path.exists("santos-textos.py"):
    SA = {}; exec(open("santos-textos.py", encoding="utf-8").read(), SA)
    NOMEREZA = {}
    for f in _g.glob("reza-*.html") + _g.glob("oracao-*.html") + _g.glob("responso-*.html") + _g.glob("talhar-*.html"):
        m = re.search(r"<h1[^>]*>(.*?)</h1>", open(f, encoding="utf-8").read(), re.S)
        if m: NOMEREZA[f[:-5]] = re.sub(r"<[^>]+>", "", m.group(1)).strip()
    for t in SA["SANTOS"]:
        rz = "".join(f'<a href="/{x}">{E(NOMEREZA.get(x, x))}</a>' for x in t.get("rezas", []) if os.path.exists(x + ".html"))
        corpo = f"""  <section class="heroi"><h1><span class="az">{E(t['nome'])}</span></h1><p class="sub">Santos populares de Portugal</p></section>
  <section class="cartao texto"><h2>Quem foi</h2><p>{E(t['vida'])}</p><h2>O que o povo lhe pede</h2><p>{E(t['devocao'])}</p><h2>A festa</h2><p>{E(t['festa'])}</p>
    {f'<h2>Rezas relacionadas</h2><div class="ligas">{rz}</div>' if rz else ""}</section>
  <section class="cartao" style="text-align:center"><div class="ligas">{"".join(f'<a href="/{x["slug"]}">{E(x["nome"])}</a>' for x in SA["SANTOS"] if x is not t)}<a href="/rezas-e-oracoes">🙏 Rezas e Orações</a></div>
    <a class="cta" href="{WA}">Falar com o Mestre Alberto</a></section>
"""
        pagina(t["slug"], t["titulo"], t["desc"], SITE + "/og-image.jpg", [("Santos populares", "/santos-populares")], corpo)
    grelha = "".join(f'<a href="/{t["slug"]}"><span><b>🕯️ {E(t["nome"])}</b><small>{E(t["desc"][:100])}</small></span></a>' for t in SA["SANTOS"])
    pagina("santos-populares", "Santos Populares: a que santo rezar para cada aflição", "A que santo se reza para quê na tradição portuguesa: Santo António, São Brás, Santa Luzia, Santa Bárbara, São Bento e outros, com o Mestre Alberto.", SITE + "/og-image.jpg", [],
           f"""  <section class="heroi"><h1><span class="az">Santos Populares</span></h1><p class="sub">A que santo se reza para cada aflição, segundo a tradição portuguesa.</p></section>
  <section><div class="doze">{grelha}</div></section>
  <section class="cartao" style="text-align:center"><div class="ligas"><a href="/rezas-e-oracoes">🙏 Rezas e Orações</a><a href="/glossario-benzeduras">📚 Glossário das benzeduras</a><a href="/benzimentos">✝️ Benzimentos</a></div></section>
""")
    G = SA["GLOSSARIO"]
    termos = "".join(f'<li id="{SLUG_T(a.lower())}"><b>{f"<a href=\"/{c}\">{E(a)}</a>" if c and os.path.exists(c + ".html") else E(a)}</b> — {E(b)}</li>' for a, b, c in sorted(G["termos"], key=lambda x: x[0].lower()))
    pagina("glossario-benzeduras", G["titulo"], G["desc"], SITE + "/og-image.jpg", [("Rezas e Orações", "/rezas-e-oracoes")],
           f"""  <section class="heroi"><h1><span class="az">Glossário das Benzeduras</span></h1></section>
  <section class="cartao texto"><p>{E(G['intro'])}</p><ul>{termos}</ul><p style="font-size:.9rem;color:var(--suave)">⚠️ {E(REZ["CUIDADO"])}</p></section>
  <section class="cartao" style="text-align:center"><div class="ligas"><a href="/rezas-e-oracoes">🙏 Rezas e Orações</a><a href="/santos-populares">🕯️ Santos populares</a><a href="/benzimentos">✝️ Benzimentos</a></div></section>
""")
    s = open("rezas-e-oracoes.html", encoding="utf-8").read()
    if "santos-populares" not in s:
        s = s.replace('<a href="/benzimentos">✝️ Benzimentos</a><a href="/rituais">', '<a href="/santos-populares">🕯️ Santos populares</a><a href="/glossario-benzeduras">📚 Glossário</a><a href="/benzimentos">✝️ Benzimentos</a><a href="/rituais">', 1)
        open("rezas-e-oracoes.html", "w", encoding="utf-8").write(s)
    print(len(SA["SANTOS"]), "santos + glossário com", len(G["termos"]), "termos")

# ── Horóscopo 2027 por signo (céu calculado com o Swiss Ephemeris — ceu2027.py) + decanatos + páginas de 2027.
if os.path.exists("horoscopo-2027-textos.py"):
    H7 = {}; exec(open("horoscopo-2027-textos.py", encoding="utf-8").read(), H7); H7 = H7["H2027"]
    for i, t in enumerate(H7):
        s0 = S[i]
        datas = "".join(f"<li><b>{E(a)}</b> — {E(b)}</li>" for a, b in t["datas"])
        corpo = f"""  <section class="heroi"><img class="foto-mestre" src="/signos/{SIGIMG[i]}" alt="" width="120" height="120" />
    <h1><span class="az">Horóscopo 2027 · {E(nm(s0))}</span></h1><p class="sub">{E(t['resumo'])}</p></section>
  <section class="cartao texto"><h2>Amor</h2><p>{E(t['amor'])}</p><h2>Dinheiro</h2><p>{E(t['dinheiro'])}</p><h2>Trabalho</h2><p>{E(t['trabalho'])}</p>
    <h2>Bem-estar</h2><p>{E(t['saude_bemestar'])}</p><h2>As datas que contam para {E(s0['pt'])} em 2027</h2><ul>{datas}</ul><h2>O conselho do ano</h2><p>{E(t['conselho'])}</p>
    <p style="color:var(--suave);font-size:.9rem">O céu de 2027 foi calculado com o Swiss Ephemeris. As casas contam-se a partir do signo solar; para uma leitura feita ao seu mapa, peça a Previsão Anual ou o Mapa Astral.</p></section>
  <section class="cartao" style="text-align:center"><div class="ligas"><a href="/loja">Previsão Anual personalizada</a><a href="/melhores-signos-2027">Melhores signos de 2027</a><a href="/numerologia-2027">Numerologia 2027</a><a href="/eclipses-2027">Eclipses de 2027</a><a href="/mercurio-retrogrado-2027">Mercúrio retrógrado 2027</a></div>
    <h2>Mais sobre {E(s0['pt'])}</h2><div class="ligas"><a href="/signo/{s0['slug']}">O signo de {E(s0['pt'])}</a><a href="/decanatos-{s0['slug']}">Decanatos de {E(s0['pt'])}</a><a href="/horoscopo-de-amanha/{s0['slug']}">{E(s0['pt'])} amanhã</a></div>
    <h2>2027 nos outros signos</h2><div class="ligas">{"".join(f'<a href="/horoscopo-2027-{x["slug"]}">{GLIFO[j]}︎ {E(x["pt"])}</a>' for j, x in enumerate(S) if j != i)}</div>
    <a class="cta" href="{WA}">Falar com o Mestre Alberto</a></section>
"""
        # 19/11/2026 (pedido dele): «amor, dinheiro e trabalho» não dava motivo para clicar; o número de datas-chave é o da lista da página
        # 23/11/2026 (O-661): «carneiro 2027» pos. 9,1 (32 apar.), «previsoes carneiro 2027» 10,7 → título começa pela pesquisa
        TIT_2027 = {"carneiro": "Carneiro 2027: horóscopo e previsões de Carneiro (Áries), 6 datas",
                    # 27/11/2026 (ronda SEO): «balança 2027» pos. 9,2 (18 apar., 0 cliques), «horoscopo balança 2027» 8,7, «libra para 2027» 8,5
                    "balanca": "Balança 2027: horóscopo e previsões de Balança (Libra), 5 datas"}
        pagina(f"horoscopo-2027-{s0['slug']}", TIT_2027.get(s0["slug"]) or next(x for x in (f"Horóscopo 2027 {nm(s0)}: amor, dinheiro e {len(t['datas'])} datas-chave", f"Horóscopo 2027 {nm(s0)}: amor, dinheiro e datas-chave", f"Horóscopo 2027 {s0['pt']}: amor, dinheiro e {len(t['datas'])} datas-chave") if len(x) <= 65), t["desc"], f"{SITE}/signos/{SIGIMG[i]}", [("Horóscopo 2027", "/horoscopo-2027")], corpo)
    grelha = "".join(f'<a href="/horoscopo-2027-{x["slug"]}"><img src="/signos/{SIGIMG[j]}" alt="" width="58" height="58" loading="lazy"><span><b>{GLIFO[j]}︎ {E(nm(x))}</b><small>{E(H7[j]["resumo"][:90])}</small></span></a>' for j, x in enumerate(S))
    pagina("horoscopo-2027", "Horóscopo 2027: as previsões para os 12 signos", "O horóscopo de 2027 para os 12 signos — amor, dinheiro e trabalho — com o céu real do ano: Júpiter em Virgem, Saturno em Carneiro e o grande eclipse de agosto.", SITE + "/og-image.jpg", [],
           f"""  <section class="heroi"><h1><span class="az">Horóscopo 2027</span></h1><p class="sub">O ano de cada signo, com o céu real de 2027: Júpiter de Leão para Virgem, Saturno em Carneiro e o eclipse total do Sol de 2 de agosto.</p></section>
  <section><div class="doze">{grelha}</div></section>
  <section class="cartao" style="text-align:center"><div class="ligas"><a href="/eclipses-2027">Eclipses de 2027</a><a href="/mercurio-retrogrado-2027">Mercúrio retrógrado 2027</a><a href="/retrogrados-2027">Retrógrados 2027</a><a href="/numerologia-2027">Numerologia 2027</a></div></section>
""")
    for s0 in S:
        f = f"signo/{s0['slug']}.html"; x = open(f, encoding="utf-8").read()
        if "horoscopo-2027-" not in x:
            x = x.replace('<div class="ligas"><a href="/ascendente-em-', f'<div class="ligas"><a href="/horoscopo-2027-{s0["slug"]}">Horóscopo 2027</a><a href="/ascendente-em-', 1); open(f, "w", encoding="utf-8").write(x)
    print("12 horóscopos 2027 + /horoscopo-2027")
if os.path.exists("decanatos-2027-textos.py"):
    D7 = {}; exec(open("decanatos-2027-textos.py", encoding="utf-8").read(), D7)
    for i, t in enumerate(D7["DECANATOS"]):
        s0 = S[i]
        decs = "".join(f"<h2>{ {'1': 'Primeiro', '2': 'Segundo', '3': 'Terceiro'}[a[0]]} decanato de {E(s0['pt'])} ({E(a.split()[0])}) · {E(b)}</h2><p><b>{E(c)}</b></p><p>{E(d)}</p>" for a, b, c, d in t["decs"])
        corpo = f"""  <section class="heroi"><img class="foto-mestre" src="/signos/{SIGIMG[i]}" alt="" width="120" height="120" />
    <h1><span class="az">Decanatos de {E(nm(s0))}</span></h1></section>
  <section class="cartao texto"><p>{E(t['intro'])}</p>{decs}</section>
  <section class="cartao" style="text-align:center"><div class="ligas"><a href="/signo/{s0['slug']}">O signo {E(s0['pt'])}</a><a href="/horoscopo-de-amanha/{s0['slug']}">{E(s0['pt'])} amanhã: o horóscopo</a>{"".join(f'<a href="/decanatos-{x["slug"]}">{GLIFO[j]}︎ {E(x["pt"])}</a>' for j, x in enumerate(S) if j != i)}</div></section>
"""
        pagina(f"decanatos-{s0['slug']}", t["titulo"], t["desc"], f"{SITE}/signos/{SIGIMG[i]}", [("Os 12 Signos", "/signos-do-zodiaco")], corpo)
    for t in D7["PAGINAS_2027"]:
        # 26/12/2026 (ele, GT·0674): página com fotos e caixas montadas à mão; não a reescrever
        if os.path.exists(t["slug"] + ".html") and 'class="gx-foto' in open(t["slug"] + ".html", encoding="utf-8").read(): continue
        per = "".join(f"<h2>{E(a)}</h2><p><b>{E(b)}</b></p><p>{E(c)}</p>" for a, b, c in t["periodos"])
        cons = "".join(f"<li>{E(c)}</li>" for c in t.get("conselhos", []))
        corpo = f"""  <section class="heroi"><h1><span class="az">{E(t['titulo'].split(':')[0])}</span></h1></section>
  <section class="cartao texto"><p>{E(t['intro'])}</p>{per}{f"<h2>Conselhos</h2><ul>{cons}</ul>" if cons else ""}<p style="color:var(--suave);font-size:.9rem">Datas calculadas com o Swiss Ephemeris (hora de Portugal pode mudar o dia em eventos perto da meia-noite).</p></section>
  <section class="cartao" style="text-align:center"><div class="ligas"><a href="/noticias-do-ceu">Notícias do Céu: as próximas semanas</a><a href="/alinhamento-dos-planetas">Alinhamento dos planetas</a><a href="/horoscopo-2027">Horóscopo 2027</a><a href="/melhores-signos-2027">Melhores signos de 2027</a>{"".join(f'<a href="/{x["slug"]}">{E(x["titulo"].split(":")[0])}</a>' for x in D7["PAGINAS_2027"] if x is not t)}<a href="/retrogrados">Os retrógrados agora</a></div></section>
"""
        pagina(t["slug"], t["titulo"], t["desc"], SITE + "/og-image.jpg", [("Horóscopo 2027", "/horoscopo-2027")], corpo)
    print("12 decanatos + 3 páginas de 2027")

# ── /mapa-do-site (01/11/2026, ele: «onde vejo todas essas páginas?»): todas as páginas públicas, por secção, com o título.
def _tit(f):
    m = re.search(r"<title>(.*?)</title>", open(f, encoding="utf-8").read(), re.S)
    return html.unescape(m.group(1)).split(" | ")[0].strip() if m else f
GRUPOS = [("✨ Principais", lambda f: "/" not in f and not any(f.startswith(x) for x in ("arcano-", "carta-", "compatibilidade-", "venus-em-", "marte-em-", "ascendente-em-", "lua-em-", "horoscopo-2027", "horoscopo-chines-", "decanatos-", "casa-", "planeta-", "elemento-", "signos-", "tiragem-", "cartas-do-tarot-", "reza-", "oracao-", "responso-", "talhar-", "rezas-", "parabola", "historia-", "lenda-", "fabula-", "conto-", "santo-", "santa-", "sao-", "nossa-")) and not f.endswith("-no-tarot.html")),
          ("♈ Os signos", lambda f: f.startswith("signo/") or f.startswith(("signos-", "ascendente-em-", "lua-em-", "venus-em-", "marte-em-", "decanatos-", "elemento-", "casa-", "planeta-")) or f.endswith("-no-tarot.html")),
          ("📅 2027", lambda f: f.startswith("horoscopo-2027") or "-2027" in f),
          ("💞 Compatibilidade", lambda f: f.startswith("compatibilidade-")),
          ("🐉 Horóscopo Chinês", lambda f: f.startswith("horoscopo-chines-")),
          ("🃏 Tarot", lambda f: f.startswith(("arcano-", "carta-", "tiragem-", "cartas-do-tarot-"))),
          ("🙏 Rezas, orações e santos", lambda f: f.startswith(("reza-", "oracao-", "responso-", "talhar-", "rezas-", "santo-", "santa-", "sao-", "nossa-", "glossario"))),
          ("📖 Parábolas, histórias, fábulas e contos", lambda f: f.startswith(("parabola", "historia-", "lenda-", "fabula-", "conto-", "contos-", "historias-"))),
          ("🌙 Sonhos", lambda f: f.startswith("sonho/")),
          ("😇 Anjos", lambda f: f.startswith("anjo/") or f == "os-72-anjos.html")]
sm = open("sitemap.xml", encoding="utf-8").read() if os.path.exists("sitemap.xml") else ""
fich = sorted(set(("index.html" if u == "/" else u.lstrip("/") + ".html") for u in re.findall(r"<loc>https://genialtarot\.com(/[^<]*)</loc>", sm)))
fich = [f for f in fich if os.path.exists(f) and f != "mapa-do-site.html"]
usados, blocos = set(), []
for nome, teste in GRUPOS[1:] + GRUPOS[:1]:
    fs = [f for f in fich if f not in usados and teste(f)]; usados.update(fs)
    if fs: blocos.append((nome, fs))
blocos.sort(key=lambda b: [g[0] for g in GRUPOS].index(b[0]))
corpo = '  <section class="heroi"><h1><span class="az">Mapa do site</span></h1><p class="sub">Todas as páginas do Genial Tarot, por secção (' + str(len(fich)) + ' páginas).</p></section>\n' + "".join(
    f'  <section class="cartao" style="margin-bottom:1rem"><h2>{nome} ({len(fs)})</h2><div class="ligas">' + "".join(f'<a href="/{"" if f == "index.html" else f[:-5]}">{E(_tit(f))}</a>' for f in fs) + "</div></section>\n" for nome, fs in blocos)
pagina("mapa-do-site", "Mapa do site: todas as páginas do Genial Tarot", "Todas as páginas do Genial Tarot numa só página: signos, horóscopo, compatibilidade, Tarot, rezas, parábolas, histórias e sonhos.", SITE + "/og-image.jpg", [], corpo)
print("mapa do site:", len(fich), "páginas em", len(blocos), "secções")

# ── 01/11/2026 (ele, SEO): as Perguntas frequentes também nas páginas que NÃO são feitas por este gerador (as feitas à mão,
# os arcanos, as ferramentas). Entram antes do rodapé, com o cartão FAQPage no <head>. Idempotente: se já lá estão, não mexe.
# 03/11/2026: os grandes trânsitos lentos (gerar-transitos.py)
if os.path.exists("gerar-transitos.py"): exec(open("gerar-transitos.py", encoding="utf-8").read())

for _slug, _faq in FAQ.items():
    _f = _slug + ".html"
    if not os.path.exists(_f): continue
    _s = open(_f, encoding="utf-8").read()
    if "FAQPage" in _s: continue
    _sec = ('<section class="faq-genial" style="max-width:760px;margin:2rem auto;padding:1.2rem 1.4rem;border:1px solid rgba(212,175,55,.35);border-radius:16px;background:rgba(255,255,255,.04);line-height:1.6">'
            '<h2 style="margin-top:0">Perguntas frequentes</h2>' + "".join(f'<h3 style="font-size:1.05rem;margin:1rem 0 .3rem">{E(q)}</h3><p style="margin:0">{E(r)}</p>' for q, r in _faq) + "</section>\n")
    _ld = '<script type="application/ld+json">\n' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in _faq]}, ensure_ascii=False) + "\n</script>\n"
    _i = _s.rfind("<footer")
    if _i < 0: _i = _s.rfind("</body>")
    if _i < 0: continue
    _s = _s[:_i] + _sec + _s[_i:]
    _s = _s.replace("</head>", _ld + "</head>", 1) if "</head>" in _s else _s.replace("</title>", "</title>\n" + _ld.rstrip("\n"), 1)
    open(_f, "w", encoding="utf-8").write(_s)

# 01/11/2026: as caixas do ecossistema (lista por email + «Tudo sobre») voltam a entrar depois de refazer as páginas
import subprocess as _sp; _sp.run(["python3", "ecossistema-signos.py"], check=False)

# 01/11/2026: o texto a mais das páginas que estavam abaixo das 300 palavras (SEO)
_sp.run(["python3", "seo-texto-extra.py"], check=False)
_sp.run(["python3", "seo-descricoes.py"], check=False)
_sp.run(["python3", "titulos-brasil.py"], check=False)   # 07/11/2026: nomes do Brasil nos títulos
_sp.run(["python3", "datas-artigos.py"], check=False)
_sp.run(["python3", "retratos.py"], check=False)    # 29/11/2026 (ele): retrato dos santos e salmos no topo    # 07/11/2026: datas reais nos artigos
_sp.run(["python3", "montra-rezas.py"], check=False)    # 29/11/2026 (ele, GT·0705): cartões das rezas com imagem e por temas
_sp.run(["python3", "signos-dia-a-dia.py"], check=False)    # 30/11/2026 (ele, aba Google): o signo de cada dia por extenso
_sp.run(["python3", "respostas-do-dia.py"], check=False)
_sp.run(["/home/ricardo/.venv-astro/bin/python", "signo-por-mes.py"], check=False)    # 09/12/2026 (ele): 12 páginas «Signo de quem nasce em <mês>»    # 30/11/2026: título/resposta com a data em /aniversarios e /horoscopo-de-amanha
_sp.run(["python3", "qual-signo-combina.py"], check=False)    # 09/12/2026 (ele): 12 páginas «Qual signo combina com <signo>?» + cartões
_sp.run(["/home/ricardo/.venv-astro/bin/python", "lua-cabelo.py"], check=False)    # 09/12/2026 (ele): /lua-para-cortar-o-cabelo + cartões em /lua e /ceu-de-hoje
_sp.run(["python3", "cartas-ciganas-gerar.py"], check=False)    # 09/12/2026 (ele): 36 páginas das cartas do Baralho Cigano GT + cartão em /tarot-cigano
_sp.run(["/home/ricardo/.venv-astro/bin/python", "simpatias-ano-novo.py"], check=False)    # 09/12/2026 (ele): /simpatias-de-ano-novo + cartões em /rituais e /cor-do-ano-2027
_sp.run(["python3", "limpeza-ovo.py"], check=False)    # 09/12/2026 (ele): /limpeza-com-ovo + cartões em /benzimentos e /rituais
_sp.run(["python3", "cigano-iniciantes.py"], check=False)    # 09/12/2026 (ele): /baralho-cigano-para-iniciantes + cartões em /tarot-cigano e /curso-baralho-cigano
_sp.run(["python3", "banho-ervas.py"], check=False)    # 10/12/2026 (ele): /banho-de-ervas + cartões em /rituais e /limpeza-com-ovo (depois do limpeza-ovo.py, que reescreve essa página)
_sp.run(["python3", "ovomancia.py"], check=False)    # 12/12/2026 (ele): /ovomancia + cartões em /limpeza-com-ovo e /benzimentos (depois do limpeza-ovo.py e do banho-ervas.py)

# 02/11/2026: as imagens de destaque voltam a entrar nas páginas que este gerador reescreveu (imagens-destaque.py)
import subprocess as _sp
_sp.run(["python3", os.path.join(AQUI, "imagens-destaque.py")])   # 03/11: pela pasta deste guião (numa cópia/worktree não mexe na pasta principal)
# 04/11/2026: os vídeos do canal nas páginas (videos-paginas.py) voltam a entrar nas que este gerador reescreveu
_sp.run(["python3", os.path.join(AQUI, "videos-paginas.py")])
# 12/12/2026 (pedido dele): fotos e rebordo dourado das páginas mais vistas (paginas-bonitas.py) voltam a entrar nos signos reescritos
_sp.run(["python3", os.path.join(AQUI, "paginas-bonitas.py")])

# 03/11/2026: repor os blocos «Veja também» que a reescrita tirou
for _f, _bs in _GUARDA.items():
    try: _h = open(_f, encoding="utf-8").read()
    except OSError: continue
    _falta = [b for b in _bs if b.strip() not in _h]
    if _falta and "<footer" in _h:
        _i = _h.index("<footer"); _h = _h[:_i] + "".join(b if b.endswith("\n") else b + "\n" for b in _falta) + _h[_i:]
        open(_f, "w", encoding="utf-8").write(_h)
# 13/12/2026 (ele): as listas «5 motivos / qualidades / defeitos» (signos-listas.py) voltam a entrar se este gerador reescrever as páginas
import subprocess as _sp; _sp.run(["python3", os.path.join(AQUI, "signos-listas.py")])
_sp.run(["python3", os.path.join(AQUI, "termos-topo.py")])   # 13/12/2026 (ele, HA-0090 «os mais procurados»): o bloco dos termos volta a entrar na /signos-do-zodiaco
