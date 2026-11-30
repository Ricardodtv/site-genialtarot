#!/usr/bin/env python3
"""signos-dia-a-dia.py — 30/11/2026, pedido dele (aba Google: /signo/leao, /signo/touro, /signo/gemeos e /datas-dos-signos
vistas na posição 30+ para pesquisas como «19 de agosto signo», «27 de janeiro qual é o signo», «data do signo de câncer»).

Põe a resposta DIA A DIA, escrita por extenso, onde as pessoas a procuram:
  - em cada /signo/<s>: «Que dias são de Leão?» com todas as datas do signo (23 de julho … 22 de agosto);
  - em /datas-dos-signos: o calendário completo, mês a mês, com o signo de cada dia e ligação ao signo.
Datas = as da página /datas-dos-signos (o dia de mudança pode ser o vizinho conforme a hora — dito no texto).
Idempotente (marcadores <!-- dia-a-dia -->). Corre no fim do gerar-signos.py."""
import os, re, datetime
os.chdir(os.path.dirname(os.path.abspath(__file__)))
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
SIG = [("capricornio", "Capricórnio", None, "♑", (12, 22), (1, 19)), ("aquario", "Aquário", None, "♒", (1, 20), (2, 18)),
       ("peixes", "Peixes", None, "♓", (2, 19), (3, 20)), ("carneiro", "Carneiro", "Áries", "♈", (3, 21), (4, 19)),
       ("touro", "Touro", None, "♉", (4, 20), (5, 20)), ("gemeos", "Gémeos", "Gêmeos", "♊", (5, 21), (6, 20)),
       ("caranguejo", "Caranguejo", "Câncer", "♋", (6, 21), (7, 22)), ("leao", "Leão", None, "♌", (7, 23), (8, 22)),
       ("virgem", "Virgem", None, "♍", (8, 23), (9, 22)), ("balanca", "Balança", "Libra", "♎", (9, 23), (10, 22)),
       ("escorpiao", "Escorpião", None, "♏", (10, 23), (11, 21)), ("sagitario", "Sagitário", None, "♐", (11, 22), (12, 21))]
ANO = 2028  # ano bissexto: inclui o 29 de fevereiro


def de(m, d):
    r = SIG[0]
    for s in SIG:
        if (m, d) >= s[4]: r = s
    return SIG[0] if (m, d) < (1, 20) else r


def nome(s): return s[1] + (f" ({s[2]})" if s[2] else "")


def dias_do(s):
    d = datetime.date(ANO if s[4][0] != 12 else ANO - 1, *s[4]); fim = datetime.date(ANO, *s[5]); out = []
    while d <= fim: out.append(d); d += datetime.timedelta(days=1)
    return out


def troca(s, ini, fim, bloco, antes_de):
    s = re.sub(re.escape(ini) + r".*?" + re.escape(fim) + r"\n?", "", s, flags=re.S)
    i = s.find(antes_de)
    if i < 0: return None
    return s[:i] + ini + bloco + fim + "\n" + s[i:]


I, F = "<!-- dia-a-dia -->", "<!-- /dia-a-dia -->"
mud = 0
for s in SIG:
    f = f"signo/{s[0]}.html"
    if not os.path.exists(f): continue
    h = open(f, encoding="utf-8").read()
    ds = dias_do(s); grupos = {}
    for d in ds: grupos.setdefault(d.month, []).append(d.day)
    frase = " e ".join(f"de {g[0]} a {g[-1]} de {MESES[m - 1]}" for m, g in grupos.items())
    lista = " · ".join(f"{d.day} de {MESES[d.month - 1]}" for d in ds)
    bloco = (f'<section class="cartao texto" id="dias-do-signo"><h2>{s[3]}︎ Que dias são de {s[1]}?</h2>'
             f'<p>É de <b>{nome(s)}</b> quem nasce {frase}. Quem faz anos num destes dias é de {s[1]}:</p>'
             f'<p style="font-size:.92rem;color:var(--suave);line-height:1.8">{lista}.</p>'
             f'<p style="font-size:.9rem;color:var(--suave)">No primeiro e no último dia o Sol pode já estar no signo vizinho, conforme a hora e o ano do nascimento: '
             f'o <a href="/mapa-astral">mapa astral</a> tira a dúvida. Veja as <a href="/datas-dos-signos">datas de todos os signos, dia a dia</a>.</p></section>\n')
    n = troca(h, I, F, bloco, '<section class="cartao" id="lista-signo"') or troca(h, I, F, bloco, "<footer")
    if n and n != h: open(f, "w", encoding="utf-8").write(n); mud += 1

f = "datas-dos-signos.html"
if os.path.exists(f):
    h = open(f, encoding="utf-8").read(); meses = []
    for m in range(1, 13):
        n_dias = (datetime.date(ANO + (m == 12), m % 12 + 1, 1) - datetime.timedelta(days=1)).day
        partes, ini = [], 1
        for d in range(1, n_dias + 1):
            if d == n_dias or de(m, d + 1) != de(m, d):
                s = de(m, d)
                partes.append(f'<li>{ini} a {d} de {MESES[m - 1]}: <a href="/signo/{s[0]}">{s[3]}︎ {nome(s)}</a></li>'); ini = d + 1
        meses.append(f'<div><h3 style="margin:.2rem 0 .3rem;text-transform:capitalize">{MESES[m - 1]}</h3><ul style="margin:0;padding-left:1.1rem">{"".join(partes)}</ul></div>')
    bloco = ('<section class="cartao texto" id="signo-de-cada-dia"><h2>Qual é o signo de cada dia do ano?</h2>'
             '<p>Procure o mês e o dia em que nasceu: o signo é o do Sol nesse dia. Por exemplo, quem nasce a 27 de janeiro é de Aquário e quem nasce a 19 de agosto é de Leão.</p>'
             f'<div style="display:grid;gap:1rem;grid-template-columns:repeat(auto-fill,minmax(15rem,1fr))">{"".join(meses)}</div>'
             '<p style="font-size:.9rem;color:var(--suave)">Nos dias de mudança (o primeiro e o último de cada signo) pode ser o signo vizinho, conforme a hora e o ano: '
             'a tabela de cima dá a hora exata da mudança em 2026 e 2027.</p></section>\n')
    n = troca(h, I, F, bloco, '<section class="faq-genial"') or troca(h, I, F, bloco, "<footer")
    if n and n != h: open(f, "w", encoding="utf-8").write(n); mud += 1
print(f"signos-dia-a-dia: {mud} páginas")
