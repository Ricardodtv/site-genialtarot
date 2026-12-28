#!/usr/bin/env python3
"""27/12/2026 (decisão dele 11/12: «publica depois de 26/12 como entenderes»): em cada /signo/<slug> entra, antes do
bloco gt-casa, um cartão pequeno «Este signo no céu antigo» com o poster e ligação a /signos-no-ceu-antigo#<slug>.
Os símbolos/imagens dos signos NÃO mudam (regra dele). Idempotente (marca <!-- ceu-antigo -->).
  python3 signos-ceu-antigo-blocos.py ver | aplicar   (aplicar = edita, commit, push e avisa no Telegram)"""
import datetime, os, subprocess, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = [("01","carneiro","Carneiro"),("02","touro","Touro"),("03","gemeos","Gémeos"),("04","caranguejo","Caranguejo"),("05","leao","Leão"),("06","virgem","Virgem"),
     ("07","balanca","Balança"),("08","escorpiao","Escorpião"),("09","sagitario","Sagitário"),("10","capricornio","Capricórnio"),("11","aquario","Aquário"),("12","peixes","Peixes")]
def bloco(n, slug, nome):
    return (f'<!-- ceu-antigo -->\n<section style="max-width:760px;margin:2rem auto;padding:1.1rem 1.2rem;border:1px solid rgba(212,175,55,.4);border-radius:16px;'
            f'background:rgba(255,255,255,.04);display:flex;gap:1.1rem;align-items:center;flex-wrap:wrap">'
            f'<a href="/signos-no-ceu-antigo#{slug}" style="flex:0 0 7.5rem"><img src="/signos-ceu-antigo/{n}-{slug}.webp" alt="{nome} na gravura do Urania\'s Mirror, 1824" width="640" height="904" loading="lazy" decoding="async" style="width:7.5rem;height:auto;border-radius:8px;box-shadow:0 6px 18px rgba(0,0,0,.45)"></a>'
            f'<div style="flex:1 1 14rem;line-height:1.55"><h2 style="margin:0 0 .35rem;font-size:1.25rem">{nome} no céu antigo</h2>'
            f'<p style="margin:0 0 .5rem">Como se desenhava a constelação de {nome} há duzentos anos, a estrela principal, o mito que lhe deu forma e quando o Sol passa hoje nela.</p>'
            f'<a href="/signos-no-ceu-antigo#{slug}" style="font-weight:700">Ver {nome} no céu antigo →</a></div></section>\n')
def main():
    modo = sys.argv[1] if len(sys.argv) > 1 else "ver"
    if modo == "aplicar" and datetime.date.today() < datetime.date(2026, 12, 27): raise SystemExit("ainda no congelamento SEO (até 26/12)")
    # 28/12/2026: o pull era feito depois de editar os ficheiros e o git recusa-o com a pasta mexida → vem antes
    if modo == "aplicar": subprocess.run(["git", "pull", "--rebase", "-q"], check=True)
    mud = []
    for n, slug, nome in S:
        f = f"signo/{slug}.html"; t = open(f, encoding="utf-8").read()
        if "<!-- ceu-antigo -->" in t or "<!-- gt-casa:inicio -->" not in t: continue
        t = t.replace("<!-- gt-casa:inicio -->", bloco(n, slug, nome) + "<!-- gt-casa:inicio -->", 1)
        mud.append(f)
        if modo == "aplicar": open(f, "w", encoding="utf-8").write(t)
    print("a mudar:", mud)
    if modo != "aplicar" or not mud: return
    subprocess.run(["git", "add", *mud], check=True)
    subprocess.run(["git", "commit", "-q", "-m", "Signos: bloco «no céu antigo» nas 12 páginas (decisão dele 11/12, depois do congelamento)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"], check=True)
    r = subprocess.run(["git", "push", "-q"])
    subprocess.run(["bash", "/home/ricardo/lembrete-telegram.sh",
                    ("✅" if r.returncode == 0 else "⚠️ FALHOU o push —") + f" Páginas dos signos: entrou o bloco «… no céu antigo» com o poster e a ligação para /signos-no-ceu-antigo ({len(mud)} páginas)."], timeout=60)
main()
