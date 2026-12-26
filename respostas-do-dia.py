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
resp = (f"Quem faz anos hoje, {data}, é do signo de <b>{sg[2]}︎ {html.escape(nome(sg))}</b>"
        + (f" (ou de {html.escape(nome(viz))}, conforme a hora do nascimento, porque hoje o Sol muda de signo)" if viz else "") + "." + ' <a href="/datas-dos-signos" style="font-size:.9rem">Ver o signo de cada dia do ano</a>')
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
