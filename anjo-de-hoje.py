#!/usr/bin/env python3
"""anjo-de-hoje.py — 13/12/2026, pedido dele («faz o que sugeres e aplica ao nosso site», ideia vista na Banda B):
página /anjo-de-hoje: o anjo da guarda do dia, pelo MESMO sistema das 72 páginas /anjo/<nome> (gerar-anjos.py):
cada anjo governa 5 graus do Sol (72 × 5 = 360), o anjo muda a cada 5 dias e a página diz qual é hoje, de quando a quando,
e os próximos. Liga às 72 páginas, à carta do anjo, ao anjo da guarda pela data de nascimento e à consulta.

1.ª vez: cria a página inteira (aparência das páginas dos anjos). Depois: só troca o que está entre
<!-- anjo-hoje:inicio --> e <!-- anjo-hoje:fim --> e a data do dateModified, para nunca apagar os blocos que outros
guiões acrescentam (frescura, FAQ, casa). Corre todos os dias às 00:07 (anjo-de-hoje.timer) e publica se mudou.
   python3 anjo-de-hoje.py            # escreve a página
   python3 anjo-de-hoje.py --publicar # escreve, faz commit e push só deste ficheiro (com pull antes)
"""
import datetime, html, importlib.util, json, math, os, re, subprocess, sys
from zoneinfo import ZoneInfo
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
_s = importlib.util.spec_from_file_location("t", "anjos-textos.py"); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
_s2 = importlib.util.spec_from_file_location("t2", "anjos-mais-textos.py"); _m2 = importlib.util.module_from_spec(_s2); _s2.loader.exec_module(_m2)
ANJOS, MAIS = _m.ANJOS, _m2.MAIS
E = lambda x: html.escape(str(x), quote=True)
SITE = "https://genialtarot.com"; CAM = "/anjo-de-hoje"; F = "anjo-de-hoje.html"
COROS = ["Serafins", "Querubins", "Tronos", "Dominações", "Potestades", "Virtudes", "Principados", "Arcanjos", "Anjos"]
SIG = [("Carneiro", "carneiro"), ("Touro", "touro"), ("Gémeos", "gemeos"), ("Caranguejo", "caranguejo"), ("Leão", "leao"), ("Virgem", "virgem"),
       ("Balança", "balanca"), ("Escorpião", "escorpiao"), ("Sagitário", "sagitario"), ("Capricórnio", "capricornio"), ("Aquário", "aquario"), ("Peixes", "peixes")]
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
DSEM = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo"]

def sol(d):   # igual ao gerar-anjos.py, para os dois dizerem sempre o mesmo anjo
    n = (datetime.datetime(d.year, d.month, d.day, 12) - datetime.datetime(2000, 1, 1, 12)).days
    g = math.radians(357.528 + .9856003 * n); L = 280.46 + .9856474 * n
    return (L + 1.915 * math.sin(g) + .02 * math.sin(2 * g)) % 360
anjo_de = lambda d: int(sol(d) // 5)
def faixa(d):   # o primeiro e o último dia do anjo que governa o dia d
    i = anjo_de(d); a = b = d
    while anjo_de(a - datetime.timedelta(days=1)) == i: a -= datetime.timedelta(days=1)
    while anjo_de(b + datetime.timedelta(days=1)) == i: b += datetime.timedelta(days=1)
    return i, a, b
dt = lambda d: f"{d.day} de {MESES[d.month - 1]}"
def periodo(a, b): return f"{a.day} a {dt(b)}" if a.month == b.month else f"{dt(a)} a {dt(b)}"

hoje = datetime.datetime.now(ZoneInfo("Europe/Lisbon")).date()
i, a, b = faixa(hoje)
nome, palavra, ajuda, quem = ANJOS[i][:4]
s = nome.lower(); coro = COROS[i // 8]; sig, sigs = SIG[i // 6]; g0 = (i % 6) * 5
m = MAIS.get(nome, {}); salmo = f"{m.get('livro', 'Salmos')} {m.get('cv', '')}".strip()
faltam = (b - hoje).days
prox = []; d = b + datetime.timedelta(days=1)
for _ in range(6):
    j, x, y = faixa(d); prox.append((ANJOS[j][0], ANJOS[j][1], x, y)); d = y + datetime.timedelta(days=1)
retrato = (f'<img class="anjo-retrato" src="/anjos/{s}.webp" width="640" height="640" alt="{E(f"Anjo {nome}, o anjo de hoje, anjo de {palavra.lower()} (imagem do Genial Tarot)")}" '
           'fetchpriority="high" decoding="async" style="display:block;width:min(17rem,78%);height:auto;aspect-ratio:1;margin:0 auto 1rem;border-radius:1.2rem;'
           'border:1px solid #f2c96b;box-shadow:0 10px 28px #0009">') if os.path.exists(f"anjos/{s}.webp") else ""
quando = ("Hoje é o último dia dele; amanhã começa " + E(prox[0][0]) + "." if faltam == 0 else f"Fica connosco mais {faltam} dia{'s' if faltam > 1 else ''}, até {dt(b)}.")
VIVO = f"""<!-- anjo-hoje:inicio -->
  <section class="heroi">{retrato}<h1><span class="az">O Anjo de Hoje</span></h1>
    <p class="sub">Hoje, {DSEM[hoje.weekday()]}, {dt(hoje)} de {hoje.year}, o anjo da guarda do dia é <b>{E(nome)}</b>, o anjo de {E(palavra.lower())}.</p></section>
  <section class="cartao texto"><h2>{E(nome)}, o anjo de {periodo(a, b)}</h2>
    <p>{E(quem)}</p>
    <p>É o anjo a quem a tradição pede ajuda para {E(ajuda)}. {quando}</p>
    <div class="fic"><div><b>Coro</b>{E(coro)}</div><div><b>Signo</b><a href="/signo/{sigs}">{E(sig)}</a>, {g0}° a {g0 + 5}°</div><div><b>Salmo</b>{E(salmo)}</div><div><b>Dias</b>{periodo(a, b)}</div></div>
    <div class="ah-passos"><a href="/anjo/{s}">Oração ao anjo {E(nome)} e o salmo completo</a></div></section>
  <section class="cartao texto"><h2>Os próximos anjos</h2>
    <ul class="ah-prox">{"".join(f'<li><a href="/anjo/{n.lower()}"><b>{E(n)}</b></a>, o anjo de {E(p.lower())}: {periodo(x, y)}</li>' for n, p, x, y in prox)}</ul>
    <p>Veja os 72 de uma vez, com as datas de cada um, na <a href="/os-72-anjos">lista dos 72 anjos</a>.</p></section>
<!-- anjo-hoje:fim -->"""

tit = "Anjo de hoje: qual é o anjo da guarda do dia"
des = "Qual é o anjo da guarda de hoje? Veja o anjo do dia pelos 72 anjos da Cabala, o salmo, a oração, até quando fica e quais são os próximos."
FAQ = [("Qual é o anjo da guarda de hoje?", "Os 72 anjos da Cabala repartem o ano entre si: cada um governa cerca de 5 dias, conforme o grau do Sol. Esta página diz todos os dias qual é o anjo de hoje, até quando fica e quem vem a seguir."),
       ("Porque é que o anjo de hoje fica vários dias?", "Porque cada anjo governa 5 graus do Sol, e o Sol anda cerca de um grau por dia. Há calendários que mudam de anjo todos os dias; aqui seguimos o do grau do Sol, o mesmo das páginas de cada um dos 72 anjos."),
       ("O anjo de hoje é o meu anjo da guarda?", "Não necessariamente. O seu anjo da guarda é o que governava o dia em que nasceu. O anjo de hoje é o que acompanha estes dias para toda a gente."),
       ("Como peço ajuda ao anjo de hoje?", "Leia o salmo dele com calma, de preferência de manhã, e faça o pedido com as suas palavras. Na página de cada anjo está a oração e o salmo completo.")]
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "Article", "headline": tit, "description": des, "inLanguage": "pt-PT", "mainEntityOfPage": SITE + CAM, "image": SITE + "/anjo-de-hoje-1.webp",
     "author": {"@type": "Person", "name": "Mestre Alberto", "url": SITE + "/sobre"}, "publisher": {"@type": "Organization", "name": "Genial Tarot", "url": SITE},
     "dateModified": hoje.isoformat()},
    {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Anjo da Guarda", "item": SITE + "/anjo-da-guarda"}, {"@type": "ListItem", "position": 3, "name": "O Anjo de Hoje", "item": SITE + CAM}]},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in FAQ]}]}

if os.path.exists(F):
    t = open(F, encoding="utf-8").read()
    t2 = re.sub(r"<!-- anjo-hoje:inicio -->.*?<!-- anjo-hoje:fim -->", lambda _: VIVO, t, count=1, flags=re.S)
    t2 = re.sub(r'"dateModified": "\d{4}-\d\d-\d\d"', f'"dateModified": "{hoje.isoformat()}"', t2)
else:
    BASE = open("anjo-da-guarda.html", encoding="utf-8").read()
    HEAD = BASE.split("</head>")[0]
    EST = "\n".join(re.findall(r"(?s)<style>.*?</style>", HEAD))
    TOPO = re.search(r'(?s)<body.*?(?=<section class="heroi">)', BASE).group(0)
    CASA = re.search(r"(?s)<!-- gt-casa:inicio -->.*?<!-- gt-casa:fim -->", BASE).group(0)
    fig = lambda n, alt, leg: f'<figure class="ah-fig"><img src="/anjo-de-hoje-{n}.webp" alt="{E(alt)}" width="1536" height="1024" loading="lazy" decoding="async"><figcaption>{E(leg)}</figcaption></figure>'
    WA = "https://wa.me/351914920427?text=" + "Ol%C3%A1%20Mestre%20Alberto%2C%20vi%20o%20anjo%20de%20hoje%20no%20site%20e%20gostava%20de%20uma%20consulta."
    corpo = f"""{VIVO}
  <section class="cartao texto"><h2>Como se sabe qual é o anjo de hoje</h2>
    {fig(1, "Uma pena branca a flutuar num raio de luz dourada sobre veludo roxo, junto de uma vela acesa e de um livro de orações aberto", "Cada anjo acompanha uns cinco dias do ano.")}
    <p>Na tradição da Cabala, os 72 anjos repartem entre si o caminho do Sol pelo zodíaco. São 360 graus, e cada anjo fica com 5: o primeiro, Vehuiah, começa no primeiro grau de Carneiro, no início da primavera, e o último, Mumiah, fecha Peixes.</p>
    <p>Como o Sol anda cerca de um grau por dia, cada anjo governa uns cinco dias. Há calendários que mudam de anjo todos os dias. Aqui seguimos o do grau do Sol, o mesmo das páginas de cada um dos <a href="/os-72-anjos">72 anjos</a>, e esta página muda sozinha quando o Sol passa para o anjo seguinte.</p></section>
  <section class="cartao texto"><h2>O anjo de hoje e o seu anjo da guarda</h2>
    {fig(2, "Um par de asas de anjo em traço dourado, vistas de costas, dentro de um círculo de 72 estrelas", "72 anjos, um para cada pedaço do céu.")}
    <p>O anjo de hoje acompanha estes dias para toda a gente. O seu anjo da guarda é outro: é o que governava o céu no dia em que nasceu, e fica consigo a vida inteira.</p>
    <p>Descubra o seu na página do <a href="/anjo-da-guarda">anjo da guarda pela data de nascimento</a>, e tire a <a href="/carta-do-anjo">carta do anjo</a> de hoje para receber uma mensagem só para si.</p>
    <div class="ah-passos"><a href="/anjo-da-guarda">Descobrir o meu anjo da guarda</a><a class="sec" href="/carta-do-anjo">Tirar a carta do anjo</a></div></section>
  <section class="cartao texto"><h2>Quando o pedido pesa mais</h2>
    <p>Há pedidos que não cabem numa oração rápida: um amor que não se decide, um trabalho que não aparece, uma tristeza que não passa. Nesses dias, uma consulta ajuda a ver o caminho com mais clareza. O Mestre Alberto lê as cartas consigo, e pode falar com ele pelo WhatsApp.</p>
    <div class="ah-passos"><a href="/consulta-de-tarot">Marcar uma consulta</a><a class="sec" href="{WA}" target="_blank" rel="noopener">Falar com o Mestre no WhatsApp</a><a class="sec" href="/loja">Loja Mística</a></div></section>
  <section class="cartao texto"><h2>Perguntas frequentes</h2>{"".join(f"<h3>{E(q)}</h3><p>{E(r)}</p>" for q, r in FAQ)}</section>
  <section class="cartao" style="text-align:center"><h2>Continue o caminho</h2><div class="ligas"><a href="/os-72-anjos">👼 Os 72 anjos</a><a href="/anjo-da-guarda">🕊️ Anjo da guarda</a><a href="/carta-do-anjo">🃏 Carta do anjo</a><a href="/salmos">📖 Salmo do dia</a><a href="/dia-do-anjo-da-guarda">🗓️ Dia do anjo da guarda</a></div></section>
"""
    EXTRA = """<style>
.fic{display:grid;grid-template-columns:repeat(auto-fit,minmax(10rem,1fr));gap:.7rem;margin:1rem 0}.fic div{padding:.8rem;border-radius:.9rem;background:var(--vidro);border:1px solid var(--borda);text-align:center}.fic b{display:block;color:var(--ouro);font-family:var(--titulo);font-size:.9rem;margin-bottom:.2rem}
.ah-prox{margin:.4rem 0 0 1.1rem;padding:0}.ah-prox li{margin:.45rem 0}
.ah-fig{margin:1.2rem auto;max-width:920px;border-radius:1.2rem;overflow:hidden;border:1px solid oklch(0.82 0.12 85 / .6);box-shadow:0 10px 28px oklch(0.08 0.05 270 / .6)}
.ah-fig img{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover}
.ah-fig figcaption{padding:.6rem 1rem;font-style:italic;text-align:center;opacity:.85}
.ah-passos{display:flex;flex-wrap:wrap;gap:.6rem;justify-content:center;margin-top:1rem}
.ah-passos a{background:linear-gradient(135deg,#ffe2a0,#d9a441);color:#2a1245;font-weight:700;text-decoration:none;border-radius:999px;padding:.6rem 1.1rem}
.ah-passos a.sec{background:transparent;color:#f2c96b;border:1px solid #f2c96b}
</style>"""
    t2 = f"""<!doctype html>
<html lang="pt">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{E(tit)}</title>
<meta name="description" content="{E(des)}" />

<meta name="theme-color" content="#1d2350" />
<link rel="icon" href="/favicon.ico" />
<link rel="canonical" href="{SITE}{CAM}" />
<meta property="og:title" content="{E(tit)}" />
<meta property="og:description" content="{E(des)}" />
<meta property="og:type" content="article" />
<meta property="og:url" content="{SITE}{CAM}" />
<meta property="og:image" content="{SITE}/anjo-de-hoje-og.jpg" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&family=Cinzel:wght@500;600;700&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False)}
</script>
{EST}
{EXTRA}
</head>
{TOPO}{corpo}
{CASA}
<footer>
  Genial Tarot · Mestre Alberto · Leituras simbólicas, não substituem aconselhamento profissional.<br>
  <a href="/privacidade">Política de Privacidade</a> · <a href="/termos">Termos de Serviço</a>
</footer>
</div>
<script src="/vip-faixa.js" defer></script>
<script src="/vivo.js" defer></script>
</body>
</html>
"""
    t = ""
if t2 != t:
    open(F, "w", encoding="utf-8").write(t2); print(f"{F}: {nome} ({periodo(a, b)})")
    if "--publicar" in sys.argv:
        g = lambda *x: subprocess.run(["git", *x], capture_output=True, text=True, timeout=480)   # 25/12/2026: o pre-commit passa dos 120 s com o cerebro carregado; morto a meio deixava o index.lock e prendia as rotinas
        if g("pull", "-q", "--rebase", "--autostash").returncode: g("rebase", "--abort")   # 16/12/2026: sem isto, um conflito deixava a pasta do site presa
        g("add", "--", F)
        r = g("commit", "-q", "-m", f"Anjo de hoje: {nome} ({periodo(a, b)}), {hoje.strftime('%d/%m/%Y')}", "--", F)
        print(r.stderr.strip() or "commit ok"); p = g("push", "-q"); print(p.stderr.strip() or "push ok")
else:
    print(f"{F}: sem mudanças ({nome})")
