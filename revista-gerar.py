#!/usr/bin/env python3
"""A Revista do mês — «Genial · <Mês> <Ano>» (27/11/2026, pedido dele: ideia da análise do myzenmoment.com, que era
uma revista e morreu; e «se se pode auto alimentar com o conteúdo do site»). SE ALIMENTA SOZINHA:
  • o céu do mês ........ efemerides/<ano>.json (Swiss Ephemeris, o mesmo ficheiro da página das Efemérides)
  • as luas ............. idem (fases + o signo da Lua calculado na hora)
  • os 12 signos ........ o que acontece em cada signo no mês, tirado dos acontecimentos (nada inventado)
  • o Mês Pessoal ....... a conta da calculadora (numerologia-2027-textos.js, as palavras dos meses)
  • famosos do mês ...... famosos-ceu-dados.js (Wikidata), quem faz anos no mês, sem política
  • notícias do mês ..... noticias/lista.json (as notícias do céu publicadas nesse mês)
  • novo no site ........ novidades.html (as primeiras da lista)
  • da loja ............. produtos.js (os que têm destaque: true)
  • a carta do mês e o vídeo: revista-cartas.json, preenchido DEPOIS do directo do dia 1 (sem ele, a revista diz que
    a carta sai no directo — nunca se inventa uma tiragem).
Uso: python3 revista-gerar.py 2026-12   → revista-dezembro-2026.html  (molde: eclipses-2027.html)"""
import os, re, sys, json, html, datetime, calendar, glob
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
SITE = "https://genialtarot.com"; e = html.escape
ANO, MES = map(int, (sys.argv[1] if len(sys.argv) > 1 else "2026-12").split("-"))
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
NOME_MES = MESES[MES - 1]; SLUG = f"revista-{NOME_MES.replace('ç', 'c')}-{ANO}"; URL = f"{SITE}/{SLUG}"
EDICAO = (ANO - 2026) * 12 + MES - 11          # Dezembro de 2026 = n.º 1

CORPOS = ["Sol", "Lua", "Mercúrio", "Vénus", "Marte", "Júpiter", "Saturno", "Urano", "Neptuno", "Plutão", "Nodo Norte", "Quíron", "Lilith"]
SIG = ["Carneiro", "Touro", "Gémeos", "Caranguejo", "Leão", "Virgem", "Balança", "Escorpião", "Sagitário", "Capricórnio", "Aquário", "Peixes"]
SIG_BR = {"Carneiro": "Áries", "Gémeos": "Gêmeos", "Caranguejo": "Câncer", "Balança": "Libra"}
SLUGS = ["carneiro", "touro", "gemeos", "caranguejo", "leao", "virgem", "balanca", "escorpiao", "sagitario", "capricornio", "aquario", "peixes"]
GLIFO = "♈♉♊♋♌♍♎♏♐♑♒♓"
nomeS = lambda s: SIG[s] + (f" ({SIG_BR[SIG[s]]})" if SIG[s] in SIG_BR else "")
FASES = [("🌑", "Lua Nova"), ("🌓", "Quarto Crescente"), ("🌕", "Lua Cheia"), ("🌗", "Quarto Minguante")]
ASP = {0: "conjunção", 60: "sextil", 90: "quadratura", 120: "trígono", 180: "oposição"}
LENTOS = {5, 6, 7, 8, 9}                        # Júpiter…Plutão: os aspectos que contam para o mês

# ---------- o céu (efemérides do próprio site) ----------
EF = json.load(open(f"efemerides/{ANO}.json"))
B = datetime.datetime(ANO, 1, 1)
quando = lambda m: B + datetime.timedelta(minutes=m)
G = []                                          # longitudes por dia (graus), reconstruídas das diferenças
for a in EF["g"]:
    o, v = [], 0
    for k, x in enumerate(a): v = x if k == 0 else v + x; o.append((v % 1296000) / 3600)
    G.append(o)
def lon(i, m):                                  # longitude do corpo i no minuto m (interpolação diária)
    k, f = divmod(m, 1440); k = int(k); a = G[i][k]; b = G[i][min(k + 1, len(G[i]) - 1)]
    d = (b - a + 540) % 360 - 180; return (a + d * f / 1440) % 360
def hora(t):                                    # Portugal (UTC no inverno, UTC+1 no verão aprox.) e Brasília (UTC-3)
    pt = t + datetime.timedelta(hours=1 if 4 <= t.month <= 10 else 0); br = t - datetime.timedelta(hours=3)
    return f"{pt:%d/%m às %H:%M} em Portugal · {br:%H:%M} no Brasil"
ev = [x for x in EF["ev"] if quando(x[1]).month == MES]
luas, ingressos, estacoes, aspectos, eclipses = [], [], [], [], []
for x in ev:
    t = quando(x[1])
    if x[0] == "f": luas.append((t, x[2], int(lon(1, x[1]) // 30)))
    elif x[0] == "i" and x[2] not in (1, 10, 12): ingressos.append((t, x[2], x[3]))
    elif x[0] == "s": estacoes.append((t, x[2], x[3], int(lon(x[2], x[1]) // 30)))
    elif x[0] == "a" and (x[2] in LENTOS or x[3] in LENTOS) and x[4] in (0, 90, 120, 180): aspectos.append((t, x[2], x[3], x[4]))
    elif x[0] in ("es", "el"): eclipses.append((t, x[0], int(lon(1, x[1]) // 30)))
dia1 = (datetime.datetime(ANO, MES, 1) - B).days
retro = [CORPOS[i] for i in range(2, 10) if (EF["r"][dia1] >> i) & 1]
sol_ini = int(G[0][dia1] // 30)

# ---------- os 12 signos: o que o céu do mês toca em cada um ----------
porSigno = {s: [] for s in range(12)}
for t, f, s in luas: porSigno[s].append(f"{FASES[f][1]} no seu signo a {t:%d/%m}")
for t, c, s in ingressos: porSigno[s].append(f"{CORPOS[c]} entra no seu signo a {t:%d/%m}")
for t, c, d, s in estacoes: porSigno[s].append(f"{CORPOS[c]} fica {'retrógrado' if d == 'R' else 'directo'} no seu signo a {t:%d/%m}")
for t, k, s in eclipses: porSigno[s].append(f"eclipse no seu signo a {t:%d/%m}")
_sol_sai = next((t for t, c, s in ingressos if c == 0), None)
sol_txt = {sol_ini: "o Sol está no seu signo" + (f" até {_sol_sai - datetime.timedelta(days=1):%d/%m}" if _sol_sai else "") + ": é o mês dos seus aniversários"}
porSigno = {s: [x if not x.startswith("Sol entra") else x + ": começa o mês dos seus aniversários" for x in v] for s, v in porSigno.items()}

# ---------- numerologia: o Mês Pessoal ----------
js = open("numerologia-2027-textos.js", encoding="utf-8").read()
PAL = [None] + re.findall(r'"([^"]*)"', re.search(r"const MES = \[(.*?)\];", js, re.S).group(1))
reduz = lambda n: n if n <= 9 else reduz(sum(map(int, str(n))))
mes_pessoal = [(n, reduz(n + reduz(MES))) for n in range(1, 10)]

# ---------- famosos que fazem anos no mês ----------
_f = open("famosos-ceu-dados.js", encoding="utf-8").read(); FAM = json.loads(_f[_f.index("["):_f.rindex("]") + 1])
fam, por = [], {"PT": 0, "BR": 0}
for p in FAM:
    if p[2] == MES and p[7] != "politica" and por.get(p[5], 9) < 6: fam.append(p); por[p[5]] += 1
fam.sort(key=lambda p: p[3])

# ---------- notícias do mês, novidades e loja ----------
noticias = [n for n in json.load(open("noticias/lista.json")) if n.get("pub", "").startswith(f"{ANO}-{MES:02d}")][:8]
nov = re.findall(r'<a class="nova" href="(/[^"]+)"><span class="eti">[^<]*</span><span class="ico">([^<]*)</span><span><b>([^<]+)</b><small>([^<]*)</small>', open("novidades.html", encoding="utf-8").read())[:8]
loja = []
for bloco in re.findall(r"\{[^{}]*?destaque:\s*true[^{}]*?\}", open("produtos.js", encoding="utf-8").read(), re.S):
    g = lambda k: (re.search(k + r':\s*"([^"]*)"', bloco) or [None, ""])[1]
    loja.append((g("nome"), g("preco"), g("pagina") or "/loja", g("foto")))   # sem preço = pedirInfo (os rituais, decisão dele): mostra «Pedir informações»
loja = loja[:4]

# ---------- a carta do mês (só depois do directo) ----------
cartas = json.load(open("revista-cartas.json")) if os.path.exists("revista-cartas.json") else {}
cm = cartas.get(f"{ANO}-{MES:02d}")
# 02/12/2026 (ele): «a carta do mês deve sair logo que a revista é lançada, independentemente da data».
# Se a edição ainda não tem carta, tira-se UMA das 22 do baralho dele (ao acaso, secrets) e grava-se em revista-cartas.json
# — fica fixa para sempre, nunca se volta a tirar. O texto NÃO se inventa: é o «Em pé» da página do arcano no site.
# Se ele disser outra carta (a do directo), escreve-se por cima no revista-cartas.json e manda essa.
if not cm:
    import secrets
    arc = sorted(glob.glob("arcano-[0-2][0-9]-*.html"))
    if len(arc) == 22:
        f = arc[secrets.randbelow(22)]; a = open(f, encoding="utf-8").read()
        limpa = lambda x: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x))).strip()
        _l = limpa; limpa = lambda x: re.sub(r"\s+([,.;:!?)»])", r"\1", re.sub(r"([(«])\s+", r"\1", _l(x)))
        nome = limpa(re.search(r"<h1[^>]*>(.*?)</h1>", a, re.S).group(1))
        i = a.find("Em pé</h2>"); par = re.findall(r"<p[^>]*>(.*?)</p>", a[i:i + 6000], re.S)
        texto = next((limpa(x) for x in par if len(limpa(x)) > 120), "")
        ch = re.search(r'<div class="chaves">(.*?)</div>', a, re.S)
        if nome and texto:
            cm = {"carta": nome, "texto": texto, "pagina": f[:-5], "imagem": f"/cartas/{f[7:-5]}.webp",
                  "chaves": limpa(re.sub(r"</[^>]+>", " · ", ch.group(1))).strip(" ·") if ch else "",
                  "origem": f"tirada ao acaso ao lançar a revista ({datetime.date.today().isoformat()})"}
            cartas[f"{ANO}-{MES:02d}"] = cm
            json.dump(cartas, open("revista-cartas.json", "w"), ensure_ascii=False, indent=1)

# ================= a página: uma REVISTA que se folheia (27/11, ele: «capa e as pessoas poderem andar pelas páginas
# como se fosse mesmo uma revista») =================
# Todo o texto está no HTML (o Google lê tudo); o revista-folhear.js só esconde as outras páginas e dá o virar.
# Sem JavaScript, as páginas aparecem umas por baixo das outras.
mes_t = NOME_MES.capitalize()
TITULO = f"Revista Genial · {mes_t} {ANO}: o céu, as luas e os signos"  # 30/11 O-754: ≤65 car.
DESC = f"A revista de {NOME_MES} do Genial Tarot: as luas com hora de Portugal e do Brasil, o céu calculado, os 12 signos e o seu Mês Pessoal."  # 30/11 O-754: ≤160
partes = lambda L, n: [L[i:i + n] for i in range(0, len(L), n)] or [[]]
PAGS = []                                       # (id, título da página, título no índice ou None, html)
def pag(id_, tit, html_, indice=True): PAGS.append((id_, tit, tit if indice else None, html_))

# --- as rubricas ---
carta_h = ((f'<div class="verso"><a href="/{e(cm["pagina"])}"><img src="{e(cm["imagem"])}" alt="{e(cm["carta"])}, a carta de {NOME_MES}" loading="lazy"></a></div>' if cm.get("imagem") else "") +
            f'<p class="chave">{e(cm["carta"])}</p>' + (f'<p><b>{e(cm["chaves"])}</b></p>' if cm.get("chaves") else "") + f'<p>{e(cm.get("texto", ""))}</p>' +
            (f'<p><a href="/{e(cm["pagina"])}">Tudo sobre {e(cm["carta"])} →</a></p>' if cm.get("pagina") else "") + (f'<p class="pergunta"><b>A pergunta para levar o mês inteiro</b>{e(cm["pergunta"])}</p>' if cm.get("pergunta") else "")
           if cm else f'<p class="chave">Revelada no directo de 1 de {NOME_MES}</p><p>No primeiro directo do mês, o Mestre Alberto tira a carta que dá o tom a {NOME_MES} para todos. A carta, a leitura e uma pergunta de <a href="/tarot-terapeutico">Tarot terapêutico</a> para levar o mês inteiro entram nesta página logo a seguir.</p><div class="verso"><img src="/cartas/verso-gt.webp" alt="O verso do baralho do Mestre Alberto: a carta do mês ainda por revelar" loading="lazy"></div>')
video_h = f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{e(cm["video"])}" title="O vídeo do mês" allowfullscreen loading="lazy"></iframe></div>' if cm and cm.get("video") else ""
# 17/12/2026 (ele: «coloca o lançamento da Rádio Genial na revista, em destaque na capa e com um artigo»): só na edição de dezembro de 2026, o mês em que nasceu
RADIO = (ANO, MES) == (2026, 12)
if RADIO:
    pag("radio", "🎙️ Nasceu a Rádio Genial", '<a href="/radio"><img src="/radio-som/estudio.jpg" alt="O estúdio da Rádio Genial, com o microfone dourado e o letreiro no ar" loading="lazy" style="display:block;width:100%;max-height:15rem;object-fit:cover;object-position:center 12%;border-radius:10px;margin-bottom:.8rem"></a>'
        '<p>A 16 de dezembro de 2026, o Genial Tarot ganhou voz própria. A <b>Rádio Genial</b> está no ar 24 horas por dia, de graça, aqui no site: não precisa de instalar nada, basta carregar no botão.</p>'
        '<p>Cada signo tem a sua meia hora, com o horóscopo do dia e as mensagens do Mestre Alberto. Pelo meio há sonhos explicados, o Almanaque, conselhos, histórias para rir e pouca música.</p>'
        '<p>Pode continuar a ler o site enquanto ouve: a rádio acompanha-o de página em página.</p><p style="text-align:center"><a class="cta" href="/radio">▶ Ouvir a Rádio Genial</a></p>')
    pag("radio2", "🎙️ O que ouvir, e a que horas", '<ul class="ceu-mes">' + "".join(f"<li><b>{h}</b>{t}</li>" for h, t in [
        ("7h · 11h · 15h · 19h · 23h", "Horóscopo completo dos 12 signos"), ("6h45 · 12h15 · 17h15", "Despertar o cérebro"), ("8h15 · 15h45 · 22h15", "Relaxamento profundo"),
        ("De meia em meia hora", "Um signo novo, do Carneiro aos Peixes"), ("Das 3h às 5h", "Só música calma, para descansar")]) + '</ul>'
        '<p>Está a ouvir? No cartão da rádio, na página principal, pode deixar o seu nome e dizer olá ao Mestre Alberto.</p><p class="fonte">Horas de Lisboa. A programação de hoje está sempre na <a href="/radio">página da rádio</a>.</p>', indice=False)
pag("carta", "🃏 A carta do mês", carta_h + video_h)
# 11/12/2026 (ele: «coloca a novela dentro da revista de dezembro … no site e destaca na capa»): as novelas do Tarot com
# episódios neste mês. Lê o NOVELA de cada novelas/<slug>.html; o enredo só aparece quando o episódio já saiu (tem youtube),
# como na página da novela (sem estragar a surpresa). Entra também como manchete da capa.
NOVELAS_MES = []
for _f in sorted(glob.glob("novelas/*.html")):
    _t = open(_f, encoding="utf-8").read()
    _eps = [dict(ep=int(m.group(1)), yt=m.group(2), data=m.group(3), hora=m.group(4), capa=m.group(5), enredo=m.group(6))
            for m in re.finditer(r'\{ ep: (\d+), youtube: "([^"]*)", data: "([\d-]+)", hora: "([\d:]+)" , capa: "([^"]*)", enredo: "((?:[^"\\]|\\.)*)" \}', _t)]
    _eps = [x for x in _eps if x["data"].startswith(f"{ANO}-{MES:02d}")]
    if not _eps: continue
    _nome = re.search(r'"@type": "CreativeWorkSeries", "name": "([^"]+)", "description": "([^"]+)"', _t)
    NOVELAS_MES.append((_f[:-5], _nome.group(1) if _nome else _f, _nome.group(2) if _nome else "", _eps))
for _url, _nome, _desc, _eps in NOVELAS_MES:
    _sl = _url.split("/")[-1]
    _img = next((x["capa"] for x in _eps if x["capa"]), "")
    _li = "".join(
        (f'<li><a href="/{_url}#ep{x["ep"]}"><b>Episódio {x["ep"]}</b></a>' + (f' <small>{e(x["enredo"])}</small>' if x["yt"] else f' <small>Estreia a {x["data"][8:10]}/{x["data"][5:7]} às {x["hora"]} (Lisboa)</small>') + '</li>')
        for x in _eps)
    pag("novela", f"🎭 Novela: {_nome}",
        (f'<a href="/{_url}"><img class="novela-capa" src="{_img}" alt="{e(_nome)}, a novela do Tarot" loading="lazy" style="display:block;width:100%;max-height:15rem;object-fit:cover;object-position:center 35%;border-radius:10px"></a>' if _img else "")
        + f'<p>{e(_desc)}</p><ul class="ceu-mes novela">{_li}</ul>'
        + f'<p style="text-align:center"><a class="cta" href="/{_url}?de=revista">Ver a novela</a></p><p class="fonte">Ficção. O Mestre Alberto e as cartas são reais. <a href="/novelas">Todas as novelas</a></p>')
pag("luas", f"🌙 As luas de {NOME_MES}", '<div class="cx luas">' + "".join(f'<div><span class="ic">{FASES[f][0]}</span><b>{FASES[f][1]} em {e(nomeS(s))}</b><small>{hora(t)}</small></div>' for t, f, s in luas) + '</div><p class="fonte">Calculadas com a Swiss Ephemeris. A de hoje: <a href="/lua">Calendário Lunar</a>.</p>')
ceu = sorted([(t, f"{CORPOS[c]} entra em {e(nomeS(s))}") for t, c, s in ingressos]
             + [(t, f"{CORPOS[c]} fica {'retrógrado' if d == 'R' else 'directo'} em {e(nomeS(s))}") for t, c, d, s in estacoes]
             + [(t, f"{CORPOS[a]} em {ASP[g]} com {CORPOS[b]}") for t, a, b, g in aspectos]
             + [(t, f"eclipse {'do Sol' if k == 'es' else 'da Lua'} em {e(nomeS(s))}") for t, k, s in eclipses])
for k, bloco in enumerate(partes(ceu, 10)):
    intro = f'<p>Retrógrados no dia 1: <b>{", ".join(retro) or "nenhum"}</b>. O Sol começa o mês em {e(nomeS(sol_ini))}.</p>' if k == 0 else ""
    pag(f"ceu{k + 1}", "🪐 O céu do mês" + (f" ({k + 1})" if len(ceu) > 10 else ""), intro + '<ul class="ceu-mes">' + "".join(f"<li><b>{t:%d/%m}</b>{x}</li>" for t, x in bloco) + '</ul>' + ('<p class="fonte">Tudo ao minuto nas <a href="/efemerides">Efemérides</a>.</p>' if k == len(partes(ceu, 10)) - 1 else ""), indice=k == 0)
for k, bloco in enumerate(partes(list(range(12)), 6)):
    pag(f"signos{k + 1}", f"♈ Os 12 signos em {NOME_MES}" + (" (1)" if k == 0 else " (2)"), '<div class="sgs">' + "".join(
        f'<a href="/signo/{SLUGS[s]}"><span class="gl">{GLIFO[s]}</span><span><b>{e(nomeS(s))}</b><small>{e("; ".join(([sol_txt[s]] if s in sol_txt else []) + porSigno[s]) or "um mês sem acontecimentos no seu signo: é o céu dos outros que o(a) move")}.</small></span></a>' for s in bloco) + '</div>', indice=k == 0)
pag("numeros", "🔢 O seu Mês Pessoal", f'<p>Em {NOME_MES}, a vibração muda de pessoa para pessoa: soma-se o seu Ano Pessoal de {ANO} ao número do mês. Não sabe o seu? <a href="/numerologia-2027">Calcule aqui</a>.</p><div class="cx num">'
    + "".join(f'<div><b>Ano {n}</b><span class="big">{m}</span><small>{e(PAL[m])}</small></div>' for n, m in mes_pessoal) + '</div>'
    + (('<p class="fonte">E 2027? O seu Ano Pessoal: ' + " · ".join(f'<a href="/ano-pessoal-{n}-2027">{n}</a>' for n in range(1, 10)) + '</p>') if ANO == 2026 else ""))
for k, bloco in enumerate(partes(fam, 6)):
    pag(f"famosos{k + 1}", f"🎂 Fazem anos em {NOME_MES}" + (f" ({k + 1})" if len(fam) > 6 else ""), '<ul class="famosos">' + "".join(f'<li><b>{"🇵🇹" if p[5] == "PT" else "🇧🇷"} {e(p[0])}</b><small>{p[3]:02d}/{p[2]:02d}/{p[1]} · {e(p[4])}</small></li>' for p in bloco) + '</ul>' + ('<p class="fonte">Com quem partilha o seu céu? <a href="/famosos-ceu">Famosos com o seu céu</a>.</p>' if k == len(partes(fam, 6)) - 1 else ""), indice=k == 0)
pag("noticias", "📰 Notícias do céu", ('<ul class="ceu-mes noticias">' + "".join(f'<li><a href="/noticias/{e(n["slug"])}">{e(n["titulo"])}</a></li>' for n in noticias) + "</ul>") if noticias else f'<p>As notícias do céu de {NOME_MES} entram nesta página à medida que saem, de manhã e à tarde.</p><p>Até lá, veja as últimas em <a href="/noticias-do-ceu">Notícias do Céu</a>.</p>')
# 27/11 (ele): «mais novidades do site na revista» — 8 novidades em 2 páginas, as ferramentas grátis e a loja com fotos
for k, bloco in enumerate(partes(nov, 4)):
    pag(f"novo{k + 1}", "✨ Novo no site" + (f" ({k + 1})" if len(nov) > 4 else ""), '<div class="cx novas">' + "".join(f'<a class="nv" href="{h}"><span class="ic">{i}</span><b>{e(t)}</b><small>{e(d)}</small></a>' for h, i, t, d in bloco) + '</div>' + ('<p class="fonte"><a href="/novidades">Todas as novidades</a></p>' if k == len(partes(nov, 4)) - 1 else ""), indice=k == 0)
GRATIS = [("/tarot-gratis", "🃏", "Tarot grátis", "Tire as suas cartas agora"), ("/o-meu-dia", "☀️", "O meu dia", "O seu signo, a sua carta e a Lua de hoje"),
          ("/horoscopo-de-amanha", "🌙", "A antevisão do Mestre", "O céu de amanhã para os 12 signos"), ("/numerologia-2027", "🔢", "O seu Ano 2027", "A calculadora da numerologia"),
          ("/ascendente", "✨", "O seu Ascendente", "Sol, Lua e Ascendente ao minuto"), ("/carta-da-semana", "✉️", "A Carta da Semana", "Todos os domingos")]
pag("gratis", "🎁 Grátis no site", '<div class="cx novas">' + "".join(f'<a class="nv" href="{h}"><span class="ic">{i}</span><b>{e(t)}</b><small>{e(d)}</small></a>' for h, i, t, d in GRATIS) + '</div>')
pag("loja", "🛍️ Da loja", '<div class="cx lojas">' + "".join(f'<a class="lj" href="{pg}">' + (f'<img src="/{e(ft)}" alt="" loading="lazy">' if ft else "") + f'<b>{e(n)}</b>' + (f'<span class="preco">{e(pr)}</span>' if pr.strip() else '<span class="info">💬 Pedir informações</span>') + '</a>' for n, pr, pg, ft in loja) + '</div><p style="text-align:center"><a class="cta" href="/loja">Ver a loja</a></p>')
pag("fim", "📩 Até ao próximo mês", f'<p>A revista do mês seguinte sai três dias antes de o mês acabar e vai-se completando ao longo do mês, com as notícias do céu e a carta do directo. As edições anteriores ficam todas guardadas.</p><p style="text-align:center"><a class="cta" href="/vip">Receber a revista no email</a></p><p style="text-align:center"><a class="cta azul" href="/consulta-de-tarot-online">Marcar uma consulta</a></p><p class="fonte">Genial Tarot · Mestre Alberto · Leituras simbólicas, não substituem aconselhamento profissional.</p>', indice=False)

# --- a capa e o índice ---
chamadas = (["Nasceu a Rádio Genial"] if RADIO else []) + [f"Novela do Tarot: {n[1]}" for n in NOVELAS_MES]   # 11/12 (ele): a novela em destaque na capa
nova = next(((t, s) for t, f, s in luas if f == 0), None); cheia = next(((t, s) for t, f, s in luas if f == 2), None)
if nova: chamadas.append(f"Lua Nova em {nomeS(nova[1])} a {nova[0]:%d/%m}")
if cheia: chamadas.append(f"Lua Cheia em {nomeS(cheia[1])} a {cheia[0]:%d/%m}")
for t, c, d, s in estacoes:
    if c in (5, 6) or d == "R": chamadas.append(f"{CORPOS[c]} {'retrógrado' if d == 'R' else 'directo'} em {SIG[s]}"); break
chamadas.append("O seu Mês Pessoal"); chamadas.append("Fazem anos: " + ", ".join(p[0] for p in fam[:3] if len(p[0]) < 20)[:60])
capa = f"""<div class="capa-in"><div class="topo-capa"><span>N.º {EDICAO}</span><span>{mes_t} {ANO}</span><span>Grátis</span></div>
  <div class="sub-mast">a revista do Tarot, dos astros e dos números</div>
  {'<a class="capa-radio" href="/radio"><img src="/radio-som/estudio-mini.jpg" alt="" width="960" height="640"><span><i></i>No ar · 24 horas</span></a>' if RADIO else '<span class="carimbo">A carta<br>do mês</span>'}
  <div class="meio-capa"><div class="chamadas-cx"><div class="manchete">{e(chamadas[0]) if chamadas else ""}</div><ul class="chamadas">{"".join(f"<li>{e(c)}</li>" for c in chamadas[1:])}</ul></div>
  <figure class="foto-arco"><img src="/revista-mestre.webp" alt="Mestre Alberto com a carta do Sol" width="540" height="720"><figcaption>Mestre Alberto</figcaption></figure></div>
  <div class="pe-capa"><b>Mestre Alberto</b> · genialtarot.com</div></div>"""
indice = '<ol class="indice">' + "".join(f'<li><a href="#{i}" data-ir="{i}">{e(t)}</a><span>{n + 3}</span></li>' for n, (i, _t, t, _h) in enumerate(PAGS) if t) + '</ol>'
folhas = [("capa", None, capa), ("indice", "Nesta edição", indice + f'<p class="fonte">Toque nas setas, deslize com o dedo ou use as teclas ← →.</p>')] + [(i, t, h) for i, t, _ix, h in PAGS]
livro = "".join(f'<article class="folha{ {"capa": " capa", "fim": " contracapa"}.get(i, "") }" id="{i}" data-n="{n + 1}">' + (f'<h2>{e(t)}</h2>' if t else "") + (f'<div class="corpo">{h}</div>' if i == "capa" else f'<div class="corpo vidro">{h}</div>') + (f'<div class="rodape-pag"><span><b>Genial</b> · {mes_t} {ANO}</span><span>{n + 1} / {len(folhas)}</span></div>' if i != "capa" else "") + ('<button class="vira" type="button" aria-label="Virar a página"></button>' if n < len(folhas) - 1 else "") + '</article>' for n, (i, t, h) in enumerate(folhas))
corpo = f"""<h1 class="so-leitores">Revista Genial · {mes_t} {ANO}</h1>
  <div class="leitura-barra"><a href="/" id="voltar-site">← <b>Voltar ao site</b></a><span><button type="button" id="musica" aria-pressed="true" aria-label="Música">🎵 Música</button> <button type="button" id="som-folha" aria-pressed="true" aria-label="Som das páginas">🔊 Som</button></span></div>
  <div class="revista" id="revista" data-total="{len(folhas)}">{livro}</div>
  <nav class="comandos" aria-label="Folhear a revista"><button id="ant" aria-label="Página anterior">‹</button><span id="pagnum">1 / {len(folhas)}</span><button id="seg" aria-label="Página seguinte">›</button></nav>
  <p class="arquivo"><a href="/revista">Todas as edições</a></p>"""

ld = {"@context": "https://schema.org", "@type": "Article", "headline": TITULO, "description": DESC, "image": f"{SITE}/og-image.jpg", "inLanguage": "pt",
      "author": {"@type": "Person", "name": "Mestre Alberto", "url": f"{SITE}/sobre"}, "publisher": {"@type": "Organization", "name": "Genial Tarot", "url": SITE},
      "datePublished": f"{ANO}-{MES:02d}-01", "dateModified": datetime.date.today().isoformat(), "mainEntityOfPage": URL}
molde = open("eclipses-2027.html", encoding="utf-8").read()
ESTILO = re.search(r"<style>.*?</style>", molde, re.S).group(0)
FIM = molde[molde.index("<!-- gt-casa:inicio -->" if "<!-- gt-casa:inicio -->" in molde else "<footer>"):]   # 17/12: o bloco da casa passou para antes do rodapé e perdia-se
extra = open("revista.css", encoding="utf-8").read()
pagina = f"""<!doctype html>
<html lang="pt">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{e(TITULO)}</title>
<meta name="description" content="{e(DESC)}" />

<meta name="theme-color" content="#1d2350" />
<link rel="icon" href="/favicon.ico" />
<link rel="canonical" href="{URL}" />
<meta property="og:title" content="{e(TITULO)}" />
<meta property="og:description" content="{e(DESC)}" />
<meta property="og:type" content="article" />
<meta property="og:url" content="{URL}" />
<meta property="og:image" content="{SITE}/og-image.jpg" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&family=Cinzel:wght@500;600;700;900&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False)}
</script>
{ESTILO}
<style>
{extra}
</style>
</head>
<body class="pag-revista leitura">
<div class="estrelas" aria-hidden="true"></div>
<div class="caixa">
  <header class="topo">
    <a class="backlink" href="/"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m15 18-6-6 6-6"/></svg>genialtarot.com</a>
  </header>
  {corpo}
{FIM.replace('<script src="/vip-faixa.js" defer></script>', '<script src="/revista-folhear.js" defer></script>\n<script src="/vip-faixa.js" defer></script>')}"""
saida = sys.argv[2] if len(sys.argv) > 2 else f"{SLUG}.html"
open(saida, "w", encoding="utf-8").write(pagina)
print(saida, f"· {len(folhas)} páginas · {len(luas)} luas, {len(ceu)} no céu, {len(fam)} famosos, {len(noticias)} notícias, {len(nov)} novidades, {len(loja)} da loja, carta={'sim' if cm else 'por revelar'}")

# ---------- o arquivo: /revista com todas as edições (a mais nova primeiro) ----------
eds = []
for f in glob.glob("revista-*-*.html"):
    m = re.match(r"revista-([a-z]+)-(\d{4})\.html$", f)
    if not m: continue
    nm = [x.replace("ç", "c") for x in MESES].index(m.group(1)) + 1 if m.group(1) in [x.replace("ç", "c") for x in MESES] else 0
    if nm: eds.append((int(m.group(2)), nm, f[:-5]))
eds.sort(reverse=True)
lista = "".join(f'<a class="ed" href="/{s_}" target="_blank" rel="noopener"><span class="mini"><span class="mn">N.º {(a_ - 2026) * 12 + m_ - 11} · {MESES[m_ - 1].capitalize()} {a_}</span><img src="/revista-mestre.webp" alt="" class="mf" loading="lazy"></span><span class="n">N.º {(a_ - 2026) * 12 + m_ - 11}</span><b>{MESES[m_ - 1].capitalize()} {a_}</b><small>Folhear a revista →</small></a>' for a_, m_, s_ in eds)
arq = pagina.split("<body")[0]
arq = re.sub(r"<title>.*?</title>", "<title>Revista Genial — todas as edições · Mestre Alberto</title>", arq, flags=re.S)
arq = re.sub(r'<meta name="description" content="[^"]*"', '<meta name="description" content="Todas as edições da Revista Genial, a revista do mês do Genial Tarot: o céu, as luas, os signos e os números de cada mês."', arq)
arq = arq.replace(f'href="{URL}"', f'href="{SITE}/revista"').replace(f'content="{URL}"', f'content="{SITE}/revista"')
arq = re.sub(r'<script type="application/ld\+json">.*?</script>', "", arq, flags=re.S)
# 30/11/2026 (O-757): o arquivo ficava sem dados estruturados → CollectionPage com a lista das edições
_ld_arq = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Revista Genial — todas as edições", "url": f"{SITE}/revista", "inLanguage": "pt",
           "description": "Todas as edições da Revista Genial, a revista do mês do Genial Tarot: o céu, as luas, os signos e os números de cada mês.",
           "publisher": {"@type": "Organization", "name": "Genial Tarot", "url": SITE},
           "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/{s_}", "name": f"Revista Genial · {MESES[m_ - 1].capitalize()} {a_}"} for i, (a_, m_, s_) in enumerate(eds)]}}
arq = arq.replace("</head>", '<script type="application/ld+json">' + json.dumps(_ld_arq, ensure_ascii=False) + "</script>\n</head>", 1)
arq += f"""<body><div class="estrelas" aria-hidden="true"></div><div class="caixa"><header class="topo"><a class="backlink" href="/">genialtarot.com</a></header>
<section class="heroi"><span class="selo">Revista do mês</span><h1><span class="az">Revista Genial</span></h1><p class="sub">Uma edição por mês, três dias antes de o mês começar: o céu, as luas, os 12 signos, os números e a carta do Mestre Alberto. Abre num separador só para ela.</p></section>
<section class="cartao"><div class="eds">{lista}</div></section>
<section class="cartao" id="almanaque" style="text-align:center"><a href="/almanaque" style="display:inline-block;text-decoration:none;color:inherit"><img src="/almanaque-capa.webp" width="180" height="270" alt="Almanaque 2027 do Mestre Alberto" loading="lazy" style="width:180px;height:auto;border-radius:.3rem .8rem .8rem .3rem;box-shadow:0 10px 24px #000a"><br><b style="font-size:1.3rem;color:#ffe2a0">Almanaque 2027</b><br><small>Uma página para cada dia do ano: folhear →</small></a></section>
<style>.eds{{display:grid;gap:1.4rem;grid-template-columns:repeat(auto-fit,minmax(13rem,15rem));justify-content:center}}
.ed{{display:flex;flex-direction:column;gap:.25rem;text-decoration:none;color:var(--texto);padding:.8rem;border-radius:1rem;border:1px solid #f2c96b99;background:linear-gradient(160deg,#2a1245,#160a2c);box-shadow:0 14px 30px #0008;transition:transform .25s}}
.ed:hover{{transform:translateY(-4px) rotate(-1deg)}}
.ed .mini{{position:relative;display:block;aspect-ratio:1094/1438;border-radius:.3rem .8rem .8rem .3rem;overflow:hidden;border:2px solid #f2c96b;margin-bottom:.5rem;
 background:url(/revista-capa-mini.webp) center top/100% auto no-repeat #1a0a33;box-shadow:inset 8px 0 10px -8px #000c,0 10px 24px #000a}}
.ed .mn{{position:absolute;left:6%;right:6%;top:3%;font:800 .55rem/1 Inter,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#ffe2a0;text-align:center;text-shadow:0 1px 3px #000}}
.ed .mf{{position:absolute;right:7%;bottom:9%;width:36%;aspect-ratio:3/4;height:auto;object-fit:cover;border-radius:999px 999px .4rem .4rem;border:2px solid #f2c96b;box-shadow:0 6px 14px #000c}}
.ed .n{{font-size:.72rem;letter-spacing:.2em;color:var(--ouro);font-weight:800}}.ed b{{font-family:var(--titulo);font-size:1.3rem;color:#ffe2a0}}.ed small{{color:var(--suave)}}</style>
{FIM}"""
open("revista.html", "w", encoding="utf-8").write(arq)
print("revista.html ·", len(eds), "edição(ões)")

# ---------- a página inicial: a revista SEMPRE em destaque (27/11, ele: «Ler a nossa revista mensal»), pequena ----------
if eds:
    a_, m_, s_ = eds[0]
    bloco = f"""<!-- revista-casa:inicio --><section class="rv-casa" aria-label="A revista do mês"><style>
.rv-casa{{max-width:46rem;margin:0 auto 1.4rem;padding:0}}.rv-casa a.rv{{display:flex;gap:1rem;align-items:center;text-decoration:none;color:#f7f0fb;padding:.9rem;border-radius:1.2rem;
background:linear-gradient(135deg,#2a1245,#170830);border:1px solid #f2c96b99;box-shadow:0 14px 40px #0008}}
.rv-casa .rv-capa{{flex:none;width:6.4rem;aspect-ratio:1094/1438;border-radius:.3rem .7rem .7rem .3rem;background:url(/revista-capa-mini.webp) center/cover;box-shadow:inset 6px 0 8px -6px #000a,0 8px 18px #000a;transform:rotate(-3deg);border:1px solid #f2c96b}}
.rv-casa small{{display:block;font-size:.72rem;letter-spacing:.2em;text-transform:uppercase;color:#f2c96b;font-weight:800}}.rv-casa b{{display:block;font-family:Cinzel,Georgia,serif;font-size:clamp(1.15rem,4.5vw,1.5rem);color:#ffe2a0;margin:.2rem 0}}
.rv-casa span.t{{display:block;font-size:.92rem;color:#d9cbe9;line-height:1.4}}.rv-casa .rv-bt{{display:inline-block;margin-top:.6rem;padding:.55rem 1.1rem;border-radius:999px;font-weight:800;color:#2a1245;background:linear-gradient(135deg,#ffe2a0,#f2c96b 55%,#d9a441)}}
.rv-casa .rv-ant{{display:block;text-align:right;margin-top:.4rem;font-size:.85rem;color:#d9cbe9}}.rv-casa .rv-ant a{{color:#d9cbe9}}</style>
<a class="rv" href="/{s_}" target="_blank" rel="noopener"><span class="rv-capa" role="img" aria-label="Capa da Revista Genial"></span><span><small>📖 Revista do mês · N.º {(a_ - 2026) * 12 + m_ - 11}</small><b>Revista Genial · {MESES[m_ - 1].capitalize()} {a_}</b>
<span class="t">As luas, o céu do mês, os 12 signos, o seu Mês Pessoal e a carta do Mestre.{" Em destaque: nasceu a Rádio Genial." if (a_, m_) == (2026, 12) else ""} Folheie como uma revista.</span><span class="rv-bt">Ler a nossa revista mensal →</span></span></a>
<span class="rv-ant"><a href="/carta-da-semana">✉️ A Carta da Semana</a> · <a href="/revista">Edições anteriores →</a></span></section><!-- revista-casa:fim -->"""
    ih = open("index.html", encoding="utf-8").read()
    novo = re.sub(r"<!-- revista-casa:inicio -->.*?<!-- revista-casa:fim -->", lambda _m: bloco, ih, count=1, flags=re.S)
    if novo != ih: open("index.html", "w", encoding="utf-8").write(novo); print("index.html · a revista em destaque:", s_)
