#!/usr/bin/env python3
"""Páginas bonitas (12/12/2026, pedido dele: «avança com as outras 19» depois de aprovar o /o-meu-dia).

Nas 19 páginas mais vistas: fotografias hiper-realistas feitas no ChatGPT do Fold preto («bem mais realistas e
hiperrealistas», 12/12) e o rebordo dourado em relevo do /o-meu-dia à volta de todas as caixas. O TEXTO NÃO MUDA
(SEO congelado até 26/12): só entra CSS e figuras <img>.

Idempotente: tira os blocos antigos (entre <!-- bela:…:inicio --> e <!-- bela:…:fim -->) e põe os actuais. Corre no
pre-commit (como o destaque-casa.py), por isso volta a entrar sozinho quando um gerador reescreve uma página.
Uma figura só entra se a imagem existir. Imprime as páginas que mudou.
  python3 paginas-bonitas.py            # todas
  python3 paginas-bonitas.py --tirar    # tira de todas
"""
import os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)

SIGNOS = {"carneiro": "Carneiro", "touro": "Touro", "gemeos": "Gémeos", "caranguejo": "Caranguejo", "leao": "Leão",
          "virgem": "Virgem", "balanca": "Balança", "escorpiao": "Escorpião", "sagitario": "Sagitário",
          "capricornio": "Capricórnio", "aquario": "Aquário", "peixes": "Peixes"}
ALT_SIGNO = {
    "carneiro": ("Carneiro selvagem de chifres enrolados no cimo de uma montanha ao nascer do sol", "Cabeça de carneiro com chifres em espiral, iluminada a dourado"),
    "touro": ("Touro deitado num prado de rosas silvestres ao fim da tarde", "Cabeça de touro com rosas, em luz dourada"),
    "gemeos": ("Duas irmãs de costas, de mãos dadas na praia ao anoitecer, a olhar duas estrelas", "Duas velas e duas borboletas refletidas num espelho"),
    "caranguejo": ("Caranguejo na areia molhada de uma praia, com a Lua cheia refletida nas ondas", "Caranguejo entre pérolas e conchas, ao luar"),
    "leao": ("Leão de juba dourada deitado numa rocha ao pôr do sol", "Perfil de um leão com a juba acesa pela luz do pôr do sol"),
    "virgem": ("Campo de trigo ao pôr do sol, com uma mulher de costas a segurar um molho de espigas", "Molho de trigo e lírios brancos sobre linho, à luz da janela"),
    "balanca": ("Balança antiga de latão em equilíbrio sobre um lago calmo ao crepúsculo", "Balança antiga com uma rosa num prato e uma pena branca no outro"),
    "escorpiao": ("Escorpião sobre pedra escura numa gruta iluminada por cristais de ametista", "Escorpião ao lado de rosas vermelho-escuras sobre veludo preto"),
    "sagitario": ("Arqueiro de costas a puxar o arco na direção do pôr do sol sobre as montanhas", "Arco de madeira e flechas de penas sobre uma rocha com musgo"),
    "capricornio": ("Cabra-montês no cimo de uma montanha rochosa ao anoitecer", "Cabra-montês de chifres longos, iluminada a dourado"),
    "aquario": ("Ânfora de barro a verter água límpida num lago ao crepúsculo, com estrelas refletidas", "Água a cair de um jarro de cobre para uma taça de vidro"),
    "peixes": ("Duas carpas koi a nadar em círculo num lago com nenúfares ao anoitecer", "Duas carpas koi debaixo de água entre nenúfares cor-de-rosa"),
}

# (âncora, imagem, alt) — a âncora é um texto que existe UMA vez na página; a figura entra antes do bloco que o contém
PAGINAS = {
    "index.html": {"caixas": [".glass", ".qs-cartao", ".atalho", ".porta", ".caminho"], "figs": [
        ("<!-- ===== Social bar ===== -->", "index-bela-2", "Mãos a virar uma carta de tarot sobre veludo roxo, à luz das velas"),
        ("<!-- ===== ♈ Qual é o meu signo? (28/10/2026, pedido dele", "index-bela-3", "A Via Láctea sobre o mar, vista de um terraço de pedra com uma esfera armilar e uma lanterna"),
        ("<!-- ===== Marcação CTA ===== -->", "index-bela-1", "Mesa de leitura ao anoitecer com um baralho de tarot em leque sobre veludo roxo e velas acesas")]},
    "tarot-gratis.html": {"caixas": [".form-box", ".mesa-box", ".exp-banner-card"], "figs": [
        ("<!-- Experiência -->", "tarot-gratis-bela-1", "Três cartas de tarot viradas para baixo sobre veludo roxo, com uma vela acesa e alfazema"),
        (">Perguntas frequentes</h2>", "tarot-gratis-bela-2", "Livro antigo aberto ao lado de um baralho de tarot em leque, alfazema e uma vela acesa")]},
    "horoscopo-do-dia.html": {"caixas": [".signo"], "figs": [
        ("🌅 E amanhã? O seu signo", "horoscopo-do-dia-bela-1", "Nascer do sol sobre o Atlântico, visto de uma costa rochosa, com nuvens roxas e douradas"),
        ("Como é feito o horóscopo de hoje</h2>", "horoscopo-do-dia-bela-2", "Secretária de astrólogo vista de cima com um astrolábio, um mapa astral, uma chávena de chá e uma carta de tarot")]},
    "horoscopo-de-amanha.html": {"caixas": [".signo"], "figs": [
        ("O horóscopo de amanhã de cada signo</h2>", "horoscopo-de-amanha-bela-1", "Madrugada sobre o mar calmo com a Lua em crescente e Vénus, a estrela da manhã"),
        ("Horóscopo amanhã: como é feito para os 12 signos</h2>", "horoscopo-de-amanha-bela-2", "Ampulheta de latão com areia dourada a correr, ao lado de uma vela e de um pequeno globo celeste")]},
    "horoscopo-semanal.html": {"caixas": [".signo"], "figs": [
        ("E amanhã? O horóscopo de amanhã de cada signo</h2>", "horoscopo-semanal-bela-1", "Agenda semanal aberta numa mesa de madeira com um café, uma carta de tarot e um astrolábio"),
        ("Como é feito o horóscopo da semana</h2>", "horoscopo-semanal-bela-2", "Vénus, Júpiter e a Lua a brilhar sobre as montanhas ao crepúsculo")]},
    "loja.html": {"caixas": [".produto", ".contacto", ".caixa-pag"], "figs": [
        ('<section class="contacto"', "loja-bela-1", "Prateleira de uma loja mística com baralhos de tarot, velas, cristais e caixas de presente com fita dourada"),
        ("Como funciona a Loja Mística</h2>", "loja-bela-2", "Caixa de presente em papel roxo com fita dourada, aberta com um baralho de tarot e uma ametista lá dentro")]},
    "vip.html": {"caixas": [".ben", ".form", ".feito"], "figs": [
        ('<section class="form"', "vip-bela-1", "Chave antiga de latão sobre uma almofada de veludo roxo, ao lado de uma carta de tarot e de um envelope com lacre dourado"),
        (">Perguntas frequentes</h2>", "vip-bela-2", "Porta antiga de madeira entreaberta num corredor de pedra à luz das velas, com luz dourada a sair")]},
    "novelas/a-carta-da-torre.html": {"caixas": [".ep"], "figs": [
        ("<h2>As personagens</h2>", "novela-torre-bela-1", "Farol de pedra numa falésia durante uma trovoada, com um relâmpago a cair perto"),
        ("<h2>As cartas desta história</h2>", "novela-torre-bela-2", "Mulher de costas à janela numa noite de chuva, a olhar uma torre ao longe iluminada por um relâmpago")]},
}
for s, nome in SIGNOS.items():
    a1, a2 = ALT_SIGNO[s]
    PAGINAS[f"signo/{s}.html"] = {"caixas": [".video"], "figs": [
        ('id="dias-do-signo"', f"{s}-bela-1", f"{a1}, imagem do signo {nome}"),
        (f"<h2>A personalidade de {nome}</h2>", f"{s}-bela-2", f"{a2}, imagem do signo {nome}")]}

# Caixas comuns a todas: os cartões e as perguntas frequentes
COMUNS = [".cartao", ".faq-genial"]

CSS = """<style>
/* 12/12/2026 (ele): rebordo dourado em relevo à volta de todas as caixas, igual ao do /o-meu-dia */
%s{border:1px solid rgba(242,201,107,.75)!important;border-radius:20px;
 box-shadow:inset 2px 2px 0 rgba(255,240,200,.28),inset -2px -3px 0 rgba(60,35,10,.5),
 inset 0 0 0 6px rgba(30,12,52,.45),inset 0 0 0 7px rgba(242,201,107,.38),
 0 0 0 3px #2a1245,0 0 0 4px rgba(226,186,92,.85),0 6px 0 4px rgba(120,84,30,.9),
 0 16px 34px rgba(5,2,12,.7),0 0 40px -8px rgba(242,201,107,.35)!important}
.bela-fig{position:relative;max-width:900px;margin:2.2rem auto;padding:0;border-radius:22px;overflow:hidden;
 border:1px solid rgba(242,201,107,.8);box-shadow:0 0 0 3px #2a1245,0 0 0 4px rgba(226,186,92,.85),0 6px 0 4px rgba(120,84,30,.9),0 18px 40px rgba(5,2,12,.7)}
.bela-fig img{display:block;width:100%%;height:auto;aspect-ratio:3/2;object-fit:cover;animation:bela-luz 16s ease-in-out infinite alternate}
.bela-fig::after{content:"";position:absolute;inset:auto 0 0 0;height:28%%;background:linear-gradient(transparent,rgba(26,11,48,.55));pointer-events:none}
@keyframes bela-luz{from{transform:scale(1)}to{transform:scale(1.05)}}
@media (prefers-reduced-motion:reduce){.bela-fig img{animation:none}}
@media (max-width:640px){.bela-fig{margin:1.6rem 12px;border-radius:16px}}
</style>"""


def tira(h):
    return re.sub(r"<!-- bela:(\w+):inicio -->.*?<!-- bela:\1:fim -->\n?", "", h, flags=re.S)


def ponto(h, ancora):
    """Onde entra a figura: antes do <section> (ou <h2>) que contém a âncora."""
    i = h.find(ancora)
    if i < 0 or h.count(ancora) != 1: return -1
    if ancora.startswith(("<section", "<!--")): return i
    s = h.rfind("<section", 0, i)
    if s >= 0 and "</section>" not in h[s:i] and i - s < 900: return s
    j = h.rfind("<h2", 0, i)
    return j if j >= 0 and i - j < 400 else i


def main():
    tirar = "--tirar" in sys.argv
    for f, cfg in PAGINAS.items():
        if not os.path.exists(f): continue
        h = open(f, encoding="utf-8").read(); novo = tira(h)
        if not tirar:
            figs = [(a, img, alt) for a, img, alt in cfg["figs"] if os.path.exists(img + ".webp")]
            # de trás para a frente, para as posições não mudarem
            for a, img, alt in sorted(figs, key=lambda x: -ponto(novo, x[0])):
                p = ponto(novo, a)
                if p < 0: print(f"! {f}: âncora não encontrada: {a}", file=sys.stderr); continue
                novo = (novo[:p] + f'<!-- bela:{img.replace("-", "_")}:inicio --><figure class="bela-fig"><img src="/{img}.webp" '
                        f'alt="{alt}" width="1200" height="800" loading="lazy" decoding="async"></figure><!-- bela:{img.replace("-", "_")}:fim -->\n' + novo[p:])
            sel = ",".join(COMUNS + cfg["caixas"])
            k = novo.find("</head>")
            if k > 0: novo = novo[:k] + "<!-- bela:css:inicio -->" + (CSS % sel) + "<!-- bela:css:fim -->\n" + novo[k:]
        if novo != h:
            open(f, "w", encoding="utf-8").write(novo); print(f)


if __name__ == "__main__":
    main()
