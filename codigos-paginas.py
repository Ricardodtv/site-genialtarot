#!/usr/bin/env python3
"""Código fixo de cada página (29/11/2026, pedido dele): «GT·0417» discreto no fundo da página, para ele tirar uma foto
e eu saber logo qual é a página. O número NUNCA muda nem se reaproveita: as páginas novas recebem o seguinte.
Registo: codigos-paginas.json {"caminho": n} (caminho sem .html; "" = início; "anjo/lehahiah"). Lido pelo id-pagina.js.
Corre no pre-commit; imprime o ficheiro só se acrescentou páginas.
    python3 codigos-paginas.py          → regista as novas
    python3 codigos-paginas.py 417      → diz qual é a página 417
"""
import json, os, sys, glob
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
REG = "codigos-paginas.json"
def caminho(f):
    c = f[:-5]
    if c == "index": return ""
    return c[:-6] if c.endswith("/index") else c
R = json.load(open(REG, encoding="utf-8")) if os.path.exists(REG) else {}
if len(sys.argv) > 1:
    q = sys.argv[1].upper().replace("GT", "").strip("·. ")
    inv = {v: k for k, v in R.items()}
    for x in q.split(","):
        n = int(x); print(f"GT·{n:04d} → https://www.genialtarot.com/{inv.get(n, '???')}")
    sys.exit()
fs = sorted(glob.glob("*.html") + glob.glob("*/*.html") + glob.glob("*/*/*.html"))
fs = [f for f in fs if not f.startswith(("__", "node_modules"))]
novos = [caminho(f) for f in (["index.html"] if "index.html" in fs else []) + [f for f in fs if f != "index.html"] if caminho(f) not in R]
if novos:
    n = max(R.values(), default=0)
    for c in novos: n += 1; R[c] = n
    json.dump(R, open(REG, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(REG)
