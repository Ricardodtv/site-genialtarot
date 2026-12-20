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
        ("<!-- ===== ♈ Qual é o meu signo? (28/10/2026, pedido dele", "index-bela-3", "A Via Láctea sobre o mar, vista de um terraço de pedra com uma esfera armilar e uma lanterna", "/radio?de=site&c=imagem-inicio", "Ouvir a Rádio Genial"),   # 20/12/2026 (ele, com captura): a de cima leva à Rádio Genial
        ("<!-- ===== Marcação CTA ===== -->", "index-bela-1", "Mesa de leitura ao anoitecer com um baralho de tarot em leque sobre veludo roxo e velas acesas", "/loja?de=site&c=imagem-inicio", "Abrir a Loja Online")]},   # 20/12/2026 (ele): a de baixo leva à Loja Online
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

# 13/12/2026 (ele): «vai às páginas relativas ao pêndulo… imagens novas feitas no Fold preto, ilustrações bonitas e
# gráficos com movimento». Fotos e ilustrações do ChatGPT do Fold; as que têm <img>.mp4 (animadas no Muse) entram em vídeo.
PAGINAS.update({
    "pendulo.html": {"caixas": [], "figs": [
        ("<h2>Porque é que se move</h2>", "pendulo-bela-1", "Mãos de homem a segurar um pêndulo de cristal de quartzo a oscilar sobre uma mesa de madeira, à luz de uma vela"),
        ("<h2>Como se relaciona com as cartas</h2>", "pendulo-bela-3", "Ilustração de um pêndulo de cristal suspenso sobre três cartas de tarot viradas para baixo")]},
    "como-usar-o-pendulo.html": {"caixas": [".sinais div"], "figs": [
        ("<h2>2. Segure bem</h2>", "como-usar-o-pendulo-bela-1", "Mão de homem com o cotovelo apoiado na mesa a segurar a corrente de um pêndulo de latão sobre um mostrador"),
        ("<h2>4. Faça perguntas simples</h2>", "como-usar-o-pendulo-bela-2", "Ilustração de um pêndulo de cristal a oscilar, com arcos dourados de movimento")]},
    "limpar-o-pendulo.html": {"caixas": [], "figs": [
        ("<h2>Formas tradicionais</h2>", "limpar-o-pendulo-bela-1", "Pêndulo de cristal pousado numa taça de sal grosso, ao lado de uma vela branca e de alecrim, à luz da Lua cheia"),
        ("<h2>Como guardar</h2>", "limpar-o-pendulo-bela-2", "Ilustração de um pêndulo de cristal a ser limpo no fumo de um incenso, com a Lua cheia")]},
    "mostradores-de-pendulo.html": {"caixas": [], "figs": [
        ("<h2>O que é um mostrador de pêndulo</h2>", "mostradores-de-pendulo-bela-1", "Mostrador de pêndulo em semicírculo sobre pergaminho, com um pêndulo de latão suspenso por cima"),
        ("<h2>Porque é que o pêndulo se move</h2>", "mostradores-de-pendulo-bela-2", "Ilustração de um mostrador circular visto de cima, com estrelas e fases da Lua, e um pêndulo de cristal ao centro")]},
    "consulta-de-pendulo.html": {"caixas": [], "figs": [
        ("<h2>Para que perguntas serve</h2>", "consulta-de-pendulo-bela-1", "Mesa de consulta vista de cima com um pêndulo de cristal, um caderno, uma vela, uma ametista e uma chávena de chá"),
        ("<h2>Pêndulo ou Tarot?</h2>", "consulta-de-pendulo-bela-2", "Ilustração de um pêndulo de cristal a brilhar no céu estrelado, com um caminho de luz até uma porta entreaberta")]},
    "radiestesia.html": {"caixas": [], "figs": [
        ("<h2>Os instrumentos</h2>", "radiestesia-bela-1", "Mãos de homem a segurar duas varas de latão em L que se cruzam, num campo ao nascer do sol, com um poço antigo ao fundo"),
        ("<h2>O que diz a ciência</h2>", "radiestesia-bela-2", "Ilustração de um vedor de costas com uma forquilha de aveleira e um veio de água dourado por baixo da terra")]},
    "tipos-de-pendulo.html": {"caixas": [], "figs": [
        ("<h2>Como escolher</h2>", "tipos-de-pendulo-bela-1", "Vários pêndulos em fila sobre veludo roxo: quartzo, ametista, quartzo rosa, latão e madeira"),
        ("<h2>Cuidados com cada tipo</h2>", "tipos-de-pendulo-bela-2", "Ilustração de vários pêndulos pendurados lado a lado: quartzo, ametista, latão, madeira e cobre")]},
})
# Blocos extra (gráficos animados), antes da âncora: (página, âncora, ficheiro com o HTML)
PENDULO_CODIGO = """<figure class="bela-fig pend-codigo" style="aspect-ratio:auto;padding:1.2rem 1rem 1rem;background:radial-gradient(circle at 50% 0,#3a1c5e,#1a0b30 70%)">
<style>
.pend-codigo svg{display:block;width:100%;height:auto;max-width:760px;margin:0 auto}
.pend-codigo .bola{filter:drop-shadow(0 0 6px #f2c96b)}
.pend-codigo .sim{animation:pc-sim 2.4s ease-in-out infinite alternate}
.pend-codigo .nao{animation:pc-nao 2.4s ease-in-out infinite alternate}
.pend-codigo .tal{animation:pc-tal 3.2s ease-in-out infinite alternate}
@keyframes pc-sim{from{transform:translate(0,-46px)}to{transform:translate(0,46px)}}
@keyframes pc-nao{from{transform:translate(-46px,0)}to{transform:translate(46px,0)}}
@keyframes pc-tal{from{transform:translate(-14px,-14px)}to{transform:translate(14px,14px)}}
@keyframes pc-gira{to{transform:rotate(360deg)}}
@media (prefers-reduced-motion:reduce){.pend-codigo *{animation:none!important}}
.pend-codigo figcaption{text-align:center;color:#d9c9ef;font-size:.92rem;margin-top:.6rem}
</style>
<svg viewBox="0 0 760 240" role="img" aria-label="Gráfico animado do pêndulo visto de cima: no Sim vai para a frente e para trás, no Não vai para os lados, no Talvez mexe-se pouco, em diagonal">
<g font-family="Georgia,serif" text-anchor="middle" fill="#f2c96b" font-size="30">
<g transform="translate(130,105)"><circle r="78" fill="none" stroke="#f2c96b" stroke-opacity=".35"/><line y1="-62" y2="62" stroke="#f2c96b" stroke-opacity=".5" stroke-dasharray="4 6"/><g class="sim"><circle class="bola" r="11" fill="#f2c96b"/></g><text y="116">Sim</text></g>
<g transform="translate(380,105)"><circle r="78" fill="none" stroke="#f2c96b" stroke-opacity=".35"/><line x1="-62" x2="62" stroke="#f2c96b" stroke-opacity=".5" stroke-dasharray="4 6"/><g class="nao"><circle class="bola" r="11" fill="#f2c96b"/></g><text y="116">Não</text></g>
<g transform="translate(630,105)"><circle r="78" fill="none" stroke="#f2c96b" stroke-opacity=".35"/><line x1="-30" y1="-30" x2="30" y2="30" stroke="#f2c96b" stroke-opacity=".5" stroke-dasharray="4 6"/><g class="tal"><circle class="bola" r="11" fill="#f2c96b"/></g><text y="116">Talvez</text></g>
</g></svg>
<figcaption>O pêndulo visto de cima: um exemplo de código. O seu pode ser outro.</figcaption>
</figure>"""
EXTRA = [("como-usar-o-pendulo.html", '<h2 style="text-align:center">Um código muito usado</h2>', "pendulo_codigo", PENDULO_CODIGO)]

# Caixas comuns a todas: os cartões e as perguntas frequentes
COMUNS = [".cartao", ".faq-genial"]

CSS = """<style>
/* 12/12/2026 (ele): rebordo dourado à volta de todas as caixas; 13/12 (ele, GT·0431): mais simples, só 1 linha fina, sem os anéis largos */
%s{border:1px solid rgba(242,201,107,.6)!important;border-radius:18px;
 box-shadow:0 8px 24px rgba(5,2,12,.55),0 0 18px -6px rgba(242,201,107,.3)!important}
.bela-fig{position:relative;max-width:900px;margin:2.2rem auto;padding:0;border-radius:22px;overflow:hidden;
 border:1px solid rgba(242,201,107,.6);box-shadow:0 10px 28px rgba(5,2,12,.6)}
.bela-fig img,.bela-fig video{display:block;width:100%%;height:auto;aspect-ratio:3/2;object-fit:cover;animation:bela-luz 16s ease-in-out infinite alternate}
.bela-fig::after{content:"";position:absolute;inset:auto 0 0 0;height:28%%;background:linear-gradient(transparent,rgba(26,11,48,.55));pointer-events:none}
@keyframes bela-luz{from{transform:scale(1)}to{transform:scale(1.05)}}
@media (prefers-reduced-motion:reduce){.bela-fig img{animation:none}}
.bela-fig video{animation:none}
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
    so = [a for a in sys.argv[1:] if a.endswith(".html")]   # 20/12: «paginas-bonitas.py index.html» mexe só nessa
    for f, cfg in PAGINAS.items():
        if not os.path.exists(f) or (so and f not in so): continue
        h = open(os.environ.get("BELA_DE", f), encoding="utf-8").read(); novo = tira(h)
        if not tirar:
            figs = [x for x in cfg["figs"] if os.path.exists(x[1] + ".webp")]   # (âncora, imagem, alt[, link, texto do link])
            # de trás para a frente, para as posições não mudarem
            for a, img, alt, *lk in sorted(figs, key=lambda x: -ponto(novo, x[0])):
                p = ponto(novo, a)
                if p < 0: print(f"! {f}: âncora não encontrada: {a}", file=sys.stderr); continue
                if os.path.exists(img + ".mp4"):   # 13/12/2026: animada no Muse do Fold
                    el = (f'<video src="/{img}.mp4" poster="/{img}.webp" autoplay muted loop playsinline preload="none" '
                          f'width="1200" height="800" aria-label="{alt}"></video>')
                else:
                    el = f'<img src="/{img}.webp" alt="{alt}" width="1200" height="800" loading="lazy" decoding="async">'
                if lk: el = f'<a href="{lk[0]}" aria-label="{lk[1]}" style="display:block">{el}</a>'
                novo = (novo[:p] + f'<!-- bela:{img.replace("-", "_")}:inicio --><figure class="bela-fig">{el}</figure>'
                        f'<!-- bela:{img.replace("-", "_")}:fim -->\n' + novo[p:])
            for pf, a, nome, bloco in EXTRA:
                if pf != f: continue
                p = ponto(novo, a)
                if p < 0: print(f"! {f}: âncora não encontrada: {a}", file=sys.stderr); continue
                novo = novo[:p] + f"<!-- bela:x_{nome}:inicio -->" + bloco + f"<!-- bela:x_{nome}:fim -->\n" + novo[p:]
            sel = ",".join(COMUNS + cfg["caixas"])
            k = novo.find("</head>")
            if k > 0: novo = novo[:k] + "<!-- bela:css:inicio -->" + (CSS % sel) + "<!-- bela:css:fim -->\n" + novo[k:]
        if novo != h:
            open(os.environ.get("BELA_PARA", f), "w", encoding="utf-8").write(novo); print(f)


if __name__ == "__main__":
    main()
