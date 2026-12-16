#!/usr/bin/env python3
"""O destaque do site principal dentro de TODAS as páginas (03/11/2026, pedido dele: «todas as páginas devem ter um destaque
dentro delas para o site principal; as páginas devem ser cativantes e bonitas, que as pessoas se sintam atraídas»).

Um cartão com a foto do Mestre Alberto, uma frase, quatro portas (Tarot Grátis, Horóscopo de Hoje, os 12 Signos, Sonhos)
e dois botões (página inicial e marcar consulta), posto antes do rodapé de cada página. Idempotente: tira o bloco antigo
(entre <!-- gt-casa:inicio --> e <!-- gt-casa:fim -->) e põe o atual. Corre no pre-commit (como o imagens-destaque.py),
por isso volta a entrar sozinho quando um gerador reescreve uma página. Imprime as páginas que mudou.
  python3 destaque-casa.py            # todas
  python3 destaque-casa.py --tirar    # tira de todas
"""
import glob, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
FORA = {"index.html", "404.html", "pagar.html", "30-dias.html", "30-dias-autorizacao.html", "privacidade.html", "termos.html",
        "sair.html", "obrigado.html", "mapa-do-site.html"}
FORA_PREFIXO = ("o-teu-ceu", "google", "yandex", "bing", "teste", "rascunho")
INI, FIM = "<!-- gt-casa:inicio -->", "<!-- gt-casa:fim -->"
PORTAS = [("/tarot-gratis", "🃏", "Tarot Grátis", "Tire as suas cartas agora"),
          ("/horoscopo-do-dia", "🔮", "Horóscopo de Hoje", "O seu signo, com o céu real"),
          ("/signos-do-zodiaco", "♈︎", "Os 12 Signos", "Personalidade, amor e datas"),
          ("/sonhos", "🌙", "Sonhos", "O que o seu sonho quer dizer"),
          ("/horoscopo-semanal", "📅", "Horóscopo Semanal", "A semana de cada signo")]
CSS = """<style>
.gt-casa{max-width:900px;margin:2.6rem auto 1.6rem;padding:0 14px;font-family:inherit}
.gt-casa .gc-cx{position:relative;border-radius:22px;padding:1.6rem 1.4rem 1.4rem;overflow:hidden;color:#f7f0fb;text-align:center;
 background:radial-gradient(120% 90% at 50% 0%,rgba(242,201,107,.20),transparent 60%),linear-gradient(160deg,#2a1245 0%,#1a0b30 55%,#120722 100%);
 border:1px solid rgba(242,201,107,.45);box-shadow:0 18px 50px rgba(0,0,0,.35),inset 0 0 40px rgba(242,201,107,.06)}
.gt-casa .gc-cx::before{content:"";position:absolute;inset:-40%;background:conic-gradient(from 0deg,transparent 0 70%,rgba(242,201,107,.16) 80%,transparent 90%);animation:gc-gira 14s linear infinite;pointer-events:none}
@keyframes gc-gira{to{transform:rotate(360deg)}}
@media (prefers-reduced-motion:reduce){.gt-casa .gc-cx::before{animation:none}}
.gt-casa .gc-in{position:relative}
.gt-casa .gc-foto{width:92px;height:92px;border-radius:50%;object-fit:cover;border:3px solid #f2c96b;box-shadow:0 0 0 6px rgba(242,201,107,.15),0 8px 24px rgba(0,0,0,.4);display:block;margin:0 auto .7rem}
.gt-casa .gc-sel{font-size:.78rem;letter-spacing:.28em;text-transform:uppercase;color:#f2c96b;opacity:.9}
.gt-casa .gc-tit{font-family:Cinzel,Georgia,"Times New Roman",serif;font-size:clamp(1.25rem,3.6vw,1.75rem);margin:.35rem 0 .45rem;color:#ffe2a0;line-height:1.25}
.gt-casa .gc-txt{margin:0 auto 1.1rem;max-width:560px;color:#e7dcf3;line-height:1.55;font-size:1rem}
.gt-casa .gc-portas{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px;margin:.2rem 0 1.4rem}
/* 04/12/2026 (ele, GT·0788): «coloca os cartões com mais destaque e mais bonitos assim como os botões» */
.gt-casa .gc-portas a{position:relative;display:flex;flex-direction:column;align-items:center;gap:3px;padding:1.25rem .8rem 1.05rem;border-radius:18px;text-decoration:none;color:#f7f0fb;overflow:hidden;
 background:linear-gradient(165deg,rgba(255,226,160,.16) 0%,rgba(142,90,216,.20) 50%,rgba(26,11,48,.72) 100%);border:1px solid rgba(242,201,107,.5);
 box-shadow:0 10px 26px rgba(0,0,0,.38),inset 0 1px 0 rgba(255,255,255,.14);transition:transform .25s,box-shadow .25s,border-color .25s}
.gt-casa .gc-portas a::before{content:"";position:absolute;left:16%;right:16%;top:0;height:3px;border-radius:0 0 4px 4px;background:linear-gradient(90deg,transparent,#ffe2a0,transparent)}
.gt-casa .gc-portas a:hover,.gt-casa .gc-portas a:focus-visible{transform:translateY(-6px);border-color:#f2c96b;box-shadow:0 18px 36px rgba(0,0,0,.45),0 0 26px rgba(242,201,107,.32),inset 0 1px 0 rgba(255,255,255,.2)}
.gt-casa .gc-portas i{display:grid;place-items:center;width:62px;height:62px;border-radius:50%;margin:0 0 .5rem;font-style:normal;font-size:1.9rem;line-height:1;
 background:radial-gradient(circle at 35% 30%,rgba(255,226,160,.42),rgba(242,201,107,.10) 70%);border:1px solid rgba(242,201,107,.6);box-shadow:0 0 20px rgba(242,201,107,.28)}
.gt-casa .gc-portas i img{width:42px;height:42px;object-fit:contain}
.gt-casa .gc-portas b{font-family:Cinzel,Georgia,serif;font-size:1.06rem;color:#ffe2a0;letter-spacing:.02em}
.gt-casa .gc-portas small{font-size:.84rem;color:#d6c8e8;line-height:1.35}
.gt-casa .gc-portas em{margin-top:.7rem;font-style:normal;font-size:.82rem;font-weight:700;color:#2a1245;padding:.32rem .9rem;border-radius:999px;
 background:linear-gradient(135deg,#fff1c7,#f2c96b 55%,#d9a441);box-shadow:0 4px 12px rgba(242,201,107,.3)}
.gt-casa .gc-jardim{display:block;margin:0 auto 1.1rem;max-width:620px;padding:.75rem 1rem;border-radius:16px;text-decoration:none;color:#f7f0fb;
 background:linear-gradient(135deg,rgba(242,201,107,.16),rgba(142,90,216,.18));border:1px solid rgba(242,201,107,.55);transition:transform .2s}
.gt-casa .gc-jardim:hover{transform:translateY(-2px)}
.gt-casa .gj-t{display:block;font-size:.8rem;letter-spacing:.18em;text-transform:uppercase;color:#f2c96b}
.gt-casa .gj-n{display:block;font-family:Cinzel,Georgia,serif;font-size:clamp(1.7rem,6vw,2.3rem);color:#ffe2a0;line-height:1.15}
.gt-casa .gj-r{display:block;font-size:.84rem;color:#e7dcf3;line-height:1.5}
.gt-casa .gc-assina{display:inline-block;margin:.1rem auto .9rem;padding:.35rem 1.1rem .25rem;border-radius:10px;transform:rotate(-1.5deg);background:linear-gradient(135deg,#f7ecd2,#efdfb8);box-shadow:0 4px 14px rgba(0,0,0,.35),inset 0 0 0 1px rgba(138,90,28,.35)}
.gt-casa .gc-assina img{display:block;width:240px;max-width:62vw;height:auto}
.gt-casa .gc-sobre{display:block;width:fit-content;max-width:100%;margin:0 auto 1.1rem;padding:.6rem .4rem;color:#ffe2a0;font-weight:700;text-decoration:underline;text-underline-offset:4px}
.gt-casa .gc-bot{display:flex;gap:14px;justify-content:center;flex-wrap:wrap}
.gt-casa .gc-bot a{position:relative;overflow:hidden;display:inline-flex;align-items:center;gap:.45rem;padding:1rem 1.9rem;border-radius:999px;font-weight:800;text-decoration:none;font-size:1.08rem;letter-spacing:.01em;transition:transform .2s,box-shadow .2s}
.gt-casa .gc-casa{background:linear-gradient(135deg,#fff1c7,#f2c96b 45%,#d9a441);color:#2a1245;box-shadow:0 10px 26px rgba(242,201,107,.45),inset 0 1px 0 rgba(255,255,255,.65)}
.gt-casa .gc-wa{background:linear-gradient(135deg,#2bd775,#169a4c);color:#fff;border:0;box-shadow:0 10px 26px rgba(37,211,102,.38),inset 0 1px 0 rgba(255,255,255,.35)}
.gt-casa .gc-bot a::after{content:"";position:absolute;inset:0;background:linear-gradient(105deg,transparent 35%,rgba(255,255,255,.5) 50%,transparent 65%);transform:translateX(-130%);animation:gc-brilho 4s ease-in-out infinite}
.gt-casa .gc-wa::after{animation-delay:2s}
@keyframes gc-brilho{0%,55%{transform:translateX(-130%)}85%,100%{transform:translateX(130%)}}
.gt-casa .gc-bot a:hover,.gt-casa .gc-bot a:focus-visible{transform:translateY(-3px);filter:brightness(1.05)}
.gt-casa .gc-casa:hover{box-shadow:0 14px 32px rgba(242,201,107,.55)}.gt-casa .gc-wa:hover{box-shadow:0 14px 32px rgba(37,211,102,.5)}
@media (max-width:520px){.gt-casa .gc-bot a{width:100%;justify-content:center}.gt-casa .gc-portas{grid-template-columns:1fr 1fr;gap:10px}.gt-casa .gc-portas a{padding:1rem .5rem .9rem}}
@media (prefers-reduced-motion:reduce){.gt-casa .gc-bot a::after{animation:none}.gt-casa .gc-portas a,.gt-casa .gc-bot a{transition:none}}
</style>"""


def _mil(n):
    return f"{n/1000:.1f}".replace(".0", "").replace(".", ",") + " mil" if n >= 1000 else str(n)

def jardim():
    """04/11/2026 (ele): a alusão ao tamanho da comunidade, com números, em todas as páginas. Lê comunidade-numeros.json
    (renovado pela actualização semanal da /comunidade); sem ficheiro, não mostra nada."""
    import json
    try: N = json.load(open(os.path.join(AQUI, "comunidade-numeros.json")))
    except Exception: return ""
    v = lambda k: N.get(k, {}).get("valor", 0)
    tot = f"{N['total']:,}".replace(",", " ")
    partes = [("👥", v("grupos"), "nos grupos"), ("▶️", v("youtube"), "no YouTube"), ("📘", v("perfil") + v("paginas"), "no Facebook"),
              ("🎵", v("tiktok"), "no TikTok"), ("📸", v("instagram"), "no Instagram")]
    return ('<a class="gc-jardim" href="/comunidade"><span class="gj-t">🌸 O nosso jardim de almas</span>'
            f'<b class="gj-n">{tot}</b><span class="gj-r">' + " · ".join(f"{e} {_mil(n)} {t}" for e, n, t in partes if n) + '</span></a>')

def bloco(pagina):
    eu = "/" + re.sub(r"\.html$", "", pagina)
    portas = [p for p in PORTAS if p[0] != eu][:4]
    return (f'{INI}\n<aside class="gt-casa" aria-label="Genial Tarot — o site do Mestre Alberto">{CSS}<div class="gc-cx"><div class="gc-in">'
            '<img class="gc-foto" src="/mestre-avatar.jpg" srcset="/mestre-avatar.jpg 1x, /mestre-avatar@2x.jpg 2x" width="92" height="92" '
            'alt="Mestre Alberto, tarólogo e astrólogo do Genial Tarot" loading="lazy" decoding="async">'
            '<div class="gc-sel">✦ Genial Tarot ✦</div>'
            '<p class="gc-tit">Há 18 anos a ler o Tarot e os astros</p>'
            '<p class="gc-txt">Este é o site do Mestre Alberto, tarólogo com consultório em Fafe e professor de Tarot desde 2012. Aqui pode tirar as cartas e ler o seu signo. '
            'Quando precisar de uma resposta só para si, fale com ele numa consulta por videochamada.</p>'
            # 28/11/2026 (ele): «adorei a assinatura — usa essa caligrafia como a minha assinatura digital em tudo no site»
            '<div class="gc-assina"><img src="/assinatura-mestre-480.png" srcset="/assinatura-mestre-480.png 1x, /assinatura-mestre.png 2x" '
            'width="240" height="55" alt="Assinatura do Mestre Alberto" loading="lazy" decoding="async"></div>'
            # 16/12/2026 (ele: «adaptar o site à nova atualização do Google»): só 20 das 1050 páginas diziam quem escreve e levavam a /sobre
            + ('' if pagina == 'sobre.html' else '<a class="gc-sobre" href="/sobre">Quem é o Mestre Alberto: percurso, formação e imprensa →</a>')
            + jardim() +
            '<nav class="gc-portas">' + "".join(f'<a href="{u}"><i aria-hidden="true">{ic}</i><b>{t}</b><small>{d}</small><em>Abrir →</em></a>' for u, ic, t, d in portas) + '</nav>'
            '<div class="gc-bot"><a class="gc-casa" href="/">✨ Ir para a página inicial</a>'
            '<a class="gc-wa" href="https://wa.me/351914920427" rel="noopener">💬 Marcar consulta</a></div>'
            f'</div></div></aside>\n{FIM}\n')


AUTOR = re.compile(r'"author":\s*\{"@type":\s*"Person",\s*"name":\s*"Mestre Alberto"(?:,\s*"url":\s*"https://genialtarot\.com/?")?\}')


def main():
    tirar = "--tirar" in sys.argv
    for f in sorted(glob.glob("*.html") + glob.glob("signo/*.html") + glob.glob("sonho/*.html")
                    + glob.glob("anjo/*.html") + glob.glob("salmos/*.html") + glob.glob("horas-iguais/*.html") + glob.glob("horoscopo-de-amanha/*.html")):
        nome = os.path.basename(f)
        if f.startswith((".git", "node_modules")) or nome in FORA or nome.startswith(FORA_PREFIXO): continue
        h = open(f, encoding="utf-8").read()
        if re.search(r'<meta[^>]+name="robots"[^>]+noindex', h, re.I) or "<body" not in h: continue
        novo = re.sub(re.escape(INI) + r".*?" + re.escape(FIM) + r"\n?", "", h, flags=re.S)
        if not tirar:
            i = novo.rfind("<footer")
            if i < 0: i = novo.rfind("</body>")
            if i < 0: continue
            novo = novo[:i] + bloco(f) + novo[i:]
            novo = AUTOR.sub('"author": {"@type": "Person", "name": "Mestre Alberto", "url": "https://genialtarot.com/sobre"}', novo)
        if novo != h:
            open(f, "w", encoding="utf-8").write(novo); print(f)


if __name__ == "__main__":
    main()
