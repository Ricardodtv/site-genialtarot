#!/usr/bin/env python3
"""Retrato no topo das páginas dos SANTOS e dos SALMOS (29/11/2026, pedido dele: «faz o mesmo que nos anjos para os santos e os
Salmos»). Imagens feitas pela OpenAI em ~/imagens-diretorios/santos-salmos → /retratos/<chave>.webp (640 px, na página) e
/retratos/<chave>.jpg (800 px, og:image quando a página ainda tem a genérica).
Idempotente: a asa (svg.asa) é trocada pelo retrato; nos santos, que não tinham símbolo, entra antes do <h1>.
Chamado no fim do gerar-salmos.py e do bloco dos santos do gerar-signos.py, para uma geração nova não o apagar.
    python3 retratos.py
"""
import glob, html, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
ESTILO = ('style="display:block;width:min(17rem,78%);height:auto;aspect-ratio:1;margin:0 auto 1rem;border-radius:1.2rem;'
          'border:2px solid #f2c96b;box-shadow:0 0 26px rgba(242,201,107,.4),0 12px 30px #0009;object-fit:cover"')
SIG = {"aquario": "Aquário", "balanca": "Balança", "capricornio": "Capricórnio", "caranguejo": "Caranguejo", "carneiro": "Carneiro", "escorpiao": "Escorpião",
       "gemeos": "Gémeos", "leao": "Leão", "peixes": "Peixes", "sagitario": "Sagitário", "touro": "Touro", "virgem": "Virgem"}

def paginas():
    for f in glob.glob("santo-*.html") + glob.glob("santa-*.html") + glob.glob("sao-*.html") + glob.glob("nossa-senhora-*.html"):
        yield f, f[:-5]
    for f in glob.glob("salmos/salmo-*.html"): yield f, f[7:-5]
    for s in SIG:
        if os.path.exists(f"salmos/{s}.html"): yield f"salmos/{s}.html", f"salmos-{s}"
    if os.path.exists("salmos.html"): yield "salmos.html", "salmos"
    # 29/11/2026 (ele, GT·0684): as REZAS também podem ter imagem no topo — só as que têm /retratos/<nome-da-página>.webp
    for f in glob.glob("reza-*.html") + glob.glob("oracao-*.html") + glob.glob("responso-*.html") + glob.glob("talhar-*.html"):
        yield f, f[:-5]

def alt(f, chave, s):
    h = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    nome = html.unescape(re.sub(r"<[^>]+>", "", h.group(1))).strip() if h else chave
    return html.escape(f"{nome}, imagem do Genial Tarot", quote=True)

n = 0
for f, chave in paginas():
    if not os.path.exists(f"retratos/{chave}.webp"): continue
    s = open(f, encoding="utf-8").read(); s0 = s
    if 'class="retrato"' not in s:
        img = f'<img class="retrato" src="/retratos/{chave}.webp" width="640" height="640" alt="{alt(f, chave, s)}" fetchpriority="high" decoding="async" {ESTILO}>'
        if re.search(r'<section class="heroi">\s*<svg class="asa"', s):
            s = re.sub(r'(<section class="heroi">\s*)<svg class="asa".*?</svg>', lambda m: m.group(1) + img, s, count=1, flags=re.S)
        else:
            s = re.sub(r'(<section class="heroi[^"]*">\s*(?:<img class="foto-mestre"[^>]*>\s*)?)(<h1)', lambda m: m.group(1) + img + m.group(2), s, count=1)   # 29/11: nas rezas há a foto do Mestre antes do título
    if os.path.exists(f"retratos/{chave}.jpg"):
        s = re.sub(r'(<meta (?:property|name)="(?:og|twitter):image" content=")[^"]*/og-image\.jpg"', r'\g<1>https://genialtarot.com/retratos/' + chave + '.jpg"', s)
    if s != s0: open(f, "w", encoding="utf-8").write(s); n += 1
print("retratos:", n, "páginas")
