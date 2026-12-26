#!/usr/bin/env python3
"""respostas-do-dia.py — 30/11/2026, pedido dele (aba Google «o que se pode melhorar»).

/aniversarios aparece no Google na posição 4–10 para «quem faz anos hoje é de que signo» / «aniversário hoje qual signo»,
mas quase ninguém clica: o título não dava a RESPOSTA. Agora, todos os dias à meia-noite (hora de Lisboa):
  - /aniversarios: título e descrição com a data e o signo de hoje + uma frase-resposta logo por baixo do título;
  - /horoscopo-de-amanha: título e descrição com a data de amanhã («horóscopo amanhã» estava na posição 9,6 e 17,7).
Uma pequena linha de JS acerta a frase no navegador se a página estiver em cache de outro dia.
Idempotente. Uso: python3 respostas-do-dia.py [--publicar]"""
import os, re, sys, html, datetime, subprocess
from zoneinfo import ZoneInfo

AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
DIAS = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo"]
# (nome PT, nome BR ou None, glifo, mês-início, dia-início) — as datas que a própria página usa
SIG = [("Capricórnio", None, "♑", 12, 22), ("Aquário", None, "♒", 1, 20), ("Peixes", None, "♓", 2, 19), ("Carneiro", "Áries", "♈", 3, 21),
       ("Touro", None, "♉", 4, 20), ("Gémeos", None, "♊", 5, 21), ("Caranguejo", "Câncer", "♋", 6, 21), ("Leão", None, "♌", 7, 23),
       ("Virgem", None, "♍", 8, 23), ("Balança", "Libra", "♎", 9, 23), ("Escorpião", None, "♏", 10, 23), ("Sagitário", None, "♐", 11, 22)]


def signo(d):
    melhor = SIG[0]
    for s in SIG:
        if (d.month, d.day) >= (s[3], s[4]): melhor = s
    # 26/12/2026: Capricórnio atravessa o ano; sem o «>= 22/12» a página dizia Sagitário de 22 a 31 de dezembro
    if (d.month, d.day) < (1, 20) or (d.month, d.day) >= (12, 22): melhor = SIG[0]
    return melhor


def nome(s): return s[0] + (f" ({s[1]})" if s[1] else "")


def cuspide(d):
    """Dia em que o signo começa ou acaba: pode ser o vizinho, conforme a hora."""
    s = signo(d); amanha = signo(d + datetime.timedelta(days=1)); ontem = signo(d - datetime.timedelta(days=1))
    return amanha if amanha != s else (ontem if ontem != s else None)


# 26/12/2026 (O-979): «Como é quem nasce a <dia>» + ontem/amanhã + a carta do signo. (elemento, regentes, endereço, carta, texto)
CARTAS = {4: ("04-o-imperador", "O Imperador"), 5: ("05-o-hierofante", "O Hierofante"), 6: ("06-os-enamorados", "Os Enamorados"), 7: ("07-o-carro", "O Carro"),
          8: ("08-a-forca", "A Força"), 9: ("09-o-eremita", "O Eremita"), 11: ("11-a-justica", "A Justiça"), 13: ("13-a-morte", "A Morte"),
          14: ("14-a-temperanca", "A Temperança"), 15: ("15-o-diabo", "O Diabo"), 17: ("17-a-estrela", "A Estrela"), 18: ("18-a-lua", "A Lua")}
PERFIL = {
 "Carneiro": ("Fogo", [("Marte", "marte")], "carneiro", 4, "Gosta de começar. Decide depressa, diz o que pensa e prefere tentar a ficar à espera. A pressa também lhe traz sarilhos, sobretudo quando responde antes de ouvir até ao fim."),
 "Touro": ("Terra", [("Vénus", "venus")], "touro", 5, "Faz as coisas ao seu ritmo e gosta de as ver bem feitas. Dá valor à boa mesa, à casa arrumada e às pessoas de sempre. Quando se agarra a uma ideia, custa-lhe largá-la."),
 "Gémeos": ("Ar", [("Mercúrio", "mercurio")], "gemeos", 6, "Faz perguntas, conta histórias e tem sempre duas conversas abertas. Aprende depressa e cansa-se do que é sempre igual. Precisa de gente à volta e de assunto novo."),
 "Caranguejo": ("Água", [("Lua", "lua")], "caranguejo", 7, "Guarda datas, fotografias e mágoas antigas. Cuida de quem ama com gestos pequenos, como uma sopa feita ou uma chamada a saber se chegou bem. Só se abre com quem já provou ser de confiança."),
 "Leão": ("Fogo", [("Sol", "sol")], "leao", 8, "Gosta que reparem em si e de ver os outros felizes. É generoso com o tempo e com os elogios, e nota quando ninguém agradece. Numa festa, costuma ser quem puxa pelos outros."),
 "Virgem": ("Terra", [("Mercúrio", "mercurio")], "virgem", 9, "Repara no que falta e trata de o resolver. É de confiança e gosta de ser útil. Costuma exigir mais de si do que dos outros, e custa-lhe descansar com coisas por fazer."),
 "Balança": ("Ar", [("Vénus", "venus")], "balanca", 11, "Procura o acordo e ouve os dois lados. Gosta de coisas bonitas e de boa companhia. Decidir pode levar-lhe tempo, porque encontra razões em toda a gente."),
 "Escorpião": ("Água", [("Marte", "marte"), ("Plutão", "plutao")], "escorpiao", 13, "Sente muito e diz pouco. Percebe o que os outros tentam esconder e é leal a quem o merece. Uma traição fica-lhe na memória durante anos."),
 "Sagitário": ("Fogo", [("Júpiter", "jupiter")], "sagitario", 14, "Precisa de horizonte: uma viagem, um curso, uma conversa até tarde. Diz a verdade com boa disposição, às vezes sem medir o efeito. Custa-lhe viver preso a rotinas."),
 "Capricórnio": ("Terra", [("Saturno", "saturno")], "capricornio", 15, "Pensa a longo prazo e cumpre o que promete. Sobe devagar, com trabalho, e não gosta de pedir ajuda. Por trás do ar sério há um humor seco que só os amigos conhecem."),
 "Aquário": ("Ar", [("Saturno", "saturno"), ("Urano", "urano")], "aquario", 17, "Pensa pela própria cabeça e gosta de grupos, desde que não lhe digam como ser. Interessa-se pelo que ainda está para vir. Nos afetos pode parecer distante, mesmo quando gosta muito."),
 "Peixes": ("Água", [("Júpiter", "jupiter"), ("Neptuno", "neptuno")], "peixes", 18, "Apanha o ambiente de uma sala sem ninguém falar. Tem imaginação e compaixão, e uma certa dificuldade em dizer que não. Precisa de momentos a sós para recuperar."),
}
CALMA = {13: " Não fala de morte física: fala de mudar de fase.", 15: " Não é uma carta má: fala de ambição, de desejo e do que nos prende."}
POR = {"Lua": "pela ", "Sol": "pelo "}   # «regido pela Lua», «pelo Sol», «por Marte»


def datas(s):
    """«22 de dezembro a 19 de janeiro»"""
    i = [x for x in SIG].index(s); p = SIG[(i + 1) % 12]
    fim = datetime.date(2027, p[3], p[4]) - datetime.timedelta(days=1)
    return f"{s[4]} de {MESES[s[3] - 1]} a {fim.day} de {MESES[fim.month - 1]}"


def dia(d): return f"{d.day} de {MESES[d.month - 1]}"


def bloco_dia(h):
    s = signo(h); el, reg, sl, n, txt = PERFIL[s[0]]; img, carta = CARTAS[n]; viz = cuspide(h)
    um = datetime.timedelta(days=1); so, sa = signo(h - um), signo(h + um); A = 'style="color:#f2c96b"'
    regs = POR.get(reg[0][0], "por ") + " e ".join(f'<a href="/planeta-{e}" {A}>{p}</a>' for p, e in reg)
    lua = f" Como hoje o Sol muda de signo, quem nasceu a esta data pode ser de {nome(viz)}: a <a href=\"/datas-dos-signos\" {A}>hora da mudança</a> decide." if viz else ""
    # O Diabo e A Morte ficam só no texto, com a nota de CALMA: em grande, assustavam quem vem ver o aniversário
    foto = "" if n in CALMA else f"""<figure style="margin:0"><a href="/arcano-{img}"><img src="/cartas/{img}.webp" alt="{carta}, a carta de Tarot de {nome(s)}, no baralho do Mestre Alberto" width="480" height="804" loading="lazy" decoding="async"></a><figcaption style="font-size:.85rem;text-align:center;margin-top:.4rem;opacity:.85">A carta do signo: {carta}</figcaption></figure>"""
    cls = ' class="dsg"' if foto else ""
    return f"""<!-- dia-signo:inicio (respostas-do-dia.py) -->
<style>.dsg{{display:grid;grid-template-columns:minmax(8rem,11rem) 1fr;gap:1.3rem;align-items:start;text-align:left}}.dsg img{{width:100%;height:auto;border-radius:.8rem}}#quem-nasce-hoje p{{margin:0 0 .8rem}}@media(max-width:560px){{.dsg{{grid-template-columns:1fr}}.dsg figure{{max-width:10rem;margin:0 auto!important}}}}</style>
<section class="cartao" id="quem-nasce-hoje" style="max-width:760px;margin:1.5rem auto"><h2>Como é quem nasce a {dia(h)}</h2>
<div{cls}>{foto}
<div><p>Quem nasce a {dia(h)} tem o Sol em <a href="/signo/{sl}" {A}>{nome(s)}</a>, o signo de {datas(s)}.{lua} É um signo de <a href="/elemento-{el.lower().replace("á", "a")}" {A}>{el}</a>, regido {regs}.</p>
<p>{txt}</p>
<p>No Tarot, a carta deste signo é <a href="/arcano-{img}" {A}>{carta}</a>.{CALMA.get(n, "")} Veja <a href="/{sl}-no-tarot" {A}>porque é a carta de {s[0]}</a>, ou descubra a sua <a href="/carta-de-tarot" {A}>carta de nascimento</a>.</p>
<p>O signo é só o Sol. Para conhecer também a sua Lua e o seu Ascendente, faça o <a href="/mapa-astral" {A}>mapa astral grátis</a>. Se tiver uma pergunta sobre o novo ano de vida, pode pô-la ao Mestre numa <a href="/consultas-a-distancia" {A}>consulta à distância</a>.</p></div></div>
<h3 style="font-size:1.05rem;margin:1rem 0 .3rem">E quem fez anos ontem ou faz amanhã?</h3>
<p style="margin:0">Ontem, {dia(h - um)}, fez anos quem é de {nome(so)}. Amanhã, {dia(h + um)}, é a vez de {"mais gente de " if sa == s else ""}{nome(sa)}. Com as setas da <a href="#famosos" {A}>lista de famosos</a> pode andar para trás e para a frente.</p>
<p style="margin:1rem 0 0;font-size:.85rem;opacity:.75">Atualizado a {dia(h)} de {h.year}.</p></section>
<!-- dia-signo:fim -->"""


def meta(s, attr, val):
    v = html.escape(val, quote=True)
    return re.sub(r'(<meta\s+' + attr + r'\s+content=")[^"]*(")', lambda m: m.group(1) + v + m.group(2), s, count=1)


def titulo(s, t):
    s = re.sub(r"<title>.*?</title>", lambda m: f"<title>{html.escape(t)}</title>", s, count=1, flags=re.S)
    s = meta(s, 'property="og:title"', t); s = meta(s, 'name="twitter:title"', t)
    return s


def desc(s, d):
    for a in ('name="description"', 'property="og:description"', 'name="twitter:description"'): s = meta(s, a, d)
    return s


hoje = datetime.datetime.now(ZoneInfo("Europe/Lisbon")).date()
mudou = []

# ── /aniversarios
f = "aniversarios.html"; s = open(f, encoding="utf-8").read(); a = s
sg = signo(hoje); viz = cuspide(hoje); data = f"{hoje.day} de {MESES[hoje.month - 1]}"
resp = (f"Quem faz anos hoje, {data}, é do signo de <b>{sg[2]}︎ {html.escape(nome(sg))}</b> ({datas(sg)})"
        + (f", ou de {html.escape(nome(viz))}, conforme a hora do nascimento, porque hoje o Sol muda de signo" if viz else "") + "." + ' <a href="/datas-dos-signos" style="font-size:.9rem">Ver o signo de cada dia do ano</a>')
bloco = (f'<p class="resposta-hoje" id="resposta-hoje" style="font-size:1.15rem;margin:.6rem auto 0;max-width:40rem;'
         f'color:var(--ouro,#f2c96b)">{resp}</p>')
if 'id="resposta-hoje"' in s:
    s = re.sub(r'<p class="resposta-hoje" id="resposta-hoje"[^>]*>.*?</p>', lambda m: bloco, s, count=1, flags=re.S)
else:
    s = re.sub(r'(<h1>Quem faz aniversário <span class="lil">hoje</span>\?</h1>\s*<p class="sub">.*?</p>)', lambda m: m.group(1) + "\n    " + bloco, s, count=1, flags=re.S)
JS = """<script id="resposta-hoje-js">(function(){var M=%s,S=%s,d=new Date(),k=(d.getMonth()+1)*100+d.getDate(),r=S[0];
S.forEach(function(x){if(k>=x[3]*100+x[4])r=x});if(k<120||k>=1222)r=S[0];var e=document.getElementById('resposta-hoje');
if(e&&e.dataset.d!=k){e.innerHTML='Quem faz anos hoje, '+d.getDate()+' de '+M[d.getMonth()]+', é do signo de <b>'+r[2]+'\\uFE0E '+r[0]+(r[1]?' ('+r[1]+')':'')+'</b>.'}})();</script>"""
import json
s = re.sub(r"<!-- dia-signo:inicio.*?dia-signo:fim -->", lambda m: bloco_dia(hoje), s, count=1, flags=re.S)
s = re.sub(r'("@type": "WebPage", )(?:"dateModified": "[^"]*", )?', lambda m: f'{m.group(1)}"dateModified": "{hoje.isoformat()}", ', s, count=1)
js = JS % (json.dumps(MESES, ensure_ascii=False), json.dumps([list(x) for x in SIG], ensure_ascii=False))
s = s.replace('id="resposta-hoje" style', f'id="resposta-hoje" data-d="{hoje.month * 100 + hoje.day}" style', 1) if 'data-d=' not in s else re.sub(r'(id="resposta-hoje" )data-d="\d+"', lambda m: m.group(1) + f'data-d="{hoje.month * 100 + hoje.day}"', s, count=1)
s = re.sub(r'<script id="resposta-hoje-js">.*?</script>\n?', '', s, flags=re.S)
s = s.replace("</body>", js + "\n</body>", 1)
br = f" ({sg[1]})" if sg[1] else ""
s = titulo(s, f"Quem faz aniversário hoje ({hoje.day}/{hoje.month}) é de qual signo? {sg[0]}{br} {sg[2]} e os famosos")
s = desc(s, f"Quem faz aniversário hoje, {data}, é de {nome(sg)}. Veja os famosos de Portugal e do Brasil que fazem anos hoje, a idade e o signo de cada um.")
if s != a: open(f, "w", encoding="utf-8").write(s); mudou.append(f)

# ── /horoscopo-de-amanha
am = hoje + datetime.timedelta(days=1); dam = f"{DIAS[am.weekday()]}, {am.day} de {MESES[am.month - 1]}"
f = "horoscopo-de-amanha.html"; s = open(f, encoding="utf-8").read(); a = s
# 05/12 (ele aprovou): título e descrição FIXOS outra vez, como antes de 27/11 (estava no top 10). Trocar o título todos os dias
# coincidiu com a queda 10 → 44 (medido 05/12). A data continua no texto da página, não no título.
# ⚠️ 09/12/2026 (medido): o título que o Google VÊ é o do worker.js (com a data, desde 13/11) — este, do ficheiro, nunca chega
# ao ar. A queda 10 → 44 não veio do título. Decisão dele a 09/12 («aplica o mais eficaz»): fica o do worker, com a data
# (20 % de cliques em «horóscopo de amanhã» na posição 20).
s = titulo(s, "Horóscopo de Amanhã: os 12 signos para amanhã | Mestre Alberto")
s = desc(s, "O horóscopo de amanhã para os 12 signos, calculado a partir do céu real: a Lua, os aspetos dos planetas, o melhor momento do dia e uma dica. Grátis.")
if s != a: open(f, "w", encoding="utf-8").write(s); mudou.append(f)

print("respostas-do-dia:", ", ".join(mudou) or "nada mudou")

if "--publicar" in sys.argv and mudou:
    g = lambda *x: subprocess.run(["git", *x], capture_output=True, text=True, timeout=300)
    g("add", *mudou)
    g("commit", "-q", "-m", f"Respostas do dia {hoje:%d/%m}: aniversários e horóscopo de amanhã\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>")
    for _ in range(3):
        if g("push", "-q").returncode == 0: break
        r = g("pull", "--rebase", "-q")
        if r.returncode: g("rebase", "--abort")
    else:
        subprocess.run(["bash", "/home/ricardo/.claude/telegram-service/notify.sh", "⚠️ respostas-do-dia: o push falhou"])
