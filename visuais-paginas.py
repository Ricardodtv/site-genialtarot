#!/usr/bin/env python3
"""visuais-paginas.py — 13/12/2026, regra dele: «nas páginas novas tem de existir sempre uma imagem, ilustração ou gráfico animado,
feita no ChatGPT/Muse do Fold preto; aplica já às últimas páginas novas».
Põe as imagens do Fold (lotes ~/visuais-signos e ~/visuais-sonhos) nas páginas que estavam sem imagem própria:
  • qual-signo-combina-com-<signo> (12) e signo-de-quem-nasce-em-<mês> (12): figura logo a seguir à abertura,
    entre <!-- visual:inicio --> e <!-- visual:fim --> (correr outra vez só troca esse bloco), e a imagem de partilha (og:image);
  • as mais visitadas sem imagem própria (lote ~/visuais-travam): Ascendente, Numerologia 2027, Carta da Semana, Fim de semana, 12 × Horóscopo 2027;
  • sonho/sonhar-com-<x>: troca o emoji provisório (<span class='sem'>) pela foto, na convenção dos sonhos
    (/sonho/img/<slug>.jpg, cópia em ~/sonhos/img para o gerador a usar se voltar a correr).
Só trata as imagens que já existem; as que faltam ficam para a próxima corrida.
   python3 visuais-paginas.py
"""
import html, os, re
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
E = lambda x: html.escape(x, quote=True)
NOME = {"carneiro": "Carneiro", "touro": "Touro", "gemeos": "Gémeos", "caranguejo": "Caranguejo", "leao": "Leão", "virgem": "Virgem",
        "balanca": "Balança", "escorpiao": "Escorpião", "sagitario": "Sagitário", "capricornio": "Capricórnio", "aquario": "Aquário", "peixes": "Peixes"}
CENA = {"carneiro": "junto a uma fogueira", "touro": "num jardim de rosas", "gemeos": "entre nuvens e pássaros de papel", "caranguejo": "à beira-mar sob a lua",
        "leao": "ao pôr do sol dourado", "virgem": "num campo de trigo", "balanca": "sob um céu estrelado", "escorpiao": "junto a um lago misterioso à noite",
        "sagitario": "diante de um horizonte de montanhas", "capricornio": "nas montanhas ao amanhecer", "aquario": "sob um céu cheio de estrelas", "peixes": "junto a um mar de sonho"}
MES = {"janeiro": ("Manhã de inverno com uma chávena de chá à janela e as constelações de Capricórnio e Aquário no céu", "Janeiro: Capricórnio e Aquário."),
       "fevereiro": ("Amendoeiras em flor no Algarve ao anoitecer, com Aquário e Peixes no céu", "Fevereiro: Aquário e Peixes."),
       "marco": ("Campos verdes e flores do campo ao nascer do sol, com Peixes e Carneiro no céu", "Março: Peixes e Carneiro."),
       "abril": ("Cerejeiras em flor e gotas de chuva, com Carneiro e Touro no céu", "Abril: Carneiro e Touro."),
       "maio": ("Um campo de papoilas e rosas à luz dourada da tarde, com Touro e Gémeos no céu", "Maio: Touro e Gémeos."),
       "junho": ("Varanda de Lisboa com manjericos e luzes dos Santos Populares, com Gémeos e Caranguejo no céu", "Junho: Gémeos e Caranguejo."),
       "julho": ("Praia ao luar com ondas suaves e conchas, com Caranguejo e Leão no céu", "Julho: Caranguejo e Leão."),
       "agosto": ("Campo de girassóis ao pôr do sol, com Leão e Virgem no céu", "Agosto: Leão e Virgem."),
       "setembro": ("Vinha em tempo de vindima com uvas maduras, com Virgem e Balança no céu", "Setembro: Virgem e Balança."),
       "outubro": ("Folhas de outono a cair num parque ao anoitecer, com Balança e Escorpião no céu", "Outubro: Balança e Escorpião."),
       "novembro": ("Floresta com nevoeiro, castanhas e uma vela acesa, com Escorpião e Sagitário no céu", "Novembro: Escorpião e Sagitário."),
       "dezembro": ("Janela de Natal com velas e ramos de pinheiro, neve lá fora, com Sagitário e Capricórnio no céu", "Dezembro: Sagitário e Capricórnio.")}
EST = ("<style>.vis-fig{margin:1.2rem auto;max-width:920px;border-radius:18px;overflow:hidden;border:1px solid rgba(242,201,107,.6);"
       "box-shadow:0 10px 28px rgba(5,2,12,.55)}.vis-fig img{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover}"
       ".vis-fig figcaption{padding:.6rem 1rem;font-style:italic;text-align:center;opacity:.85}</style>")
feitas = []

def webp(png, dest):
    if os.path.exists(dest) and os.path.getmtime(dest) >= os.path.getmtime(png): return
    im = Image.open(png).convert("RGB"); w, h = im.size; nh = int(w * 2 / 3); t = max(0, (h - nh) // 2)
    os.makedirs(os.path.dirname(dest), exist_ok=True); im.crop((0, t, w, t + min(nh, h))).resize((1536, 1024), Image.LANCZOS).save(dest, "WEBP", quality=80)

def figura(f, src, alt, leg, og):
    t = open(f, encoding="utf-8").read()
    blo = (f'<!-- visual:inicio -->{EST}<figure class="vis-fig"><img src="{src}" alt="{E(alt)}" width="1536" height="1024" decoding="async">'
           f'<figcaption>{E(leg)}</figcaption></figure><!-- visual:fim -->')
    if "<!-- visual:inicio -->" in t:
        t2 = re.sub(r"<!-- visual:inicio -->.*?<!-- visual:fim -->", lambda _: blo, t, count=1, flags=re.S)
    else:
        i = next((t.find(a) for a in ('<section class="heroi"', '<section class="cs-capa"', '<section id="top" class="hero"') if t.find(a) >= 0), -1)
        j = t.find("</section>", i) if i >= 0 else -1
        if j < 0: print(f"{f}: sem abertura, fica"); return
        j += len("</section>"); t2 = t[:j] + "\n  " + blo + t[j:]
    t2 = re.sub(r'(<meta property="og:image" content=")[^"]*(")', lambda m: m[1] + "https://genialtarot.com" + og + m[2], t2, count=1)
    if t2 != t: open(f, "w", encoding="utf-8").write(t2); feitas.append(f)

for s, n in NOME.items():
    png = os.path.expanduser(f"~/visuais-signos/img/c-{s}.png"); f = f"qual-signo-combina-com-{s}.html"
    if os.path.exists(png) and os.path.exists(f):
        webp(png, f"visuais/combina-{s}.webp")
        figura(f, f"/visuais/combina-{s}.webp", f"Um casal de mãos dadas {CENA[s]}, a olhar para a constelação de {n} desenhada em ouro no céu",
               f"Com quem combina {n}? As estrelas dão as primeiras pistas.", f"/visuais/combina-{s}.webp")
for m, (alt, leg) in MES.items():
    png = os.path.expanduser(f"~/visuais-signos/img/m-{m}.png"); f = f"signo-de-quem-nasce-em-{m}.html"
    if os.path.exists(png) and os.path.exists(f):
        webp(png, f"visuais/nasce-{m}.webp"); figura(f, f"/visuais/nasce-{m}.webp", alt, leg, f"/visuais/nasce-{m}.webp")

# 13/12 (ele): «que páginas estão a travar … imagens toscas → fazer coisas mais bonitas pelo Fold»: as mais visitadas sem imagem própria
TRAVAM = {"ascendente": ("ascendente.html", "O sol a nascer no horizonte do mar, com a roda do zodíaco desenhada em ouro no céu", "O Ascendente é o signo que subia no horizonte quando nasceu."),
          "numerologia-2027": ("numerologia-2027.html", "Geometria sagrada dourada a brilhar sobre um livro antigo aberto, entre velas, em veludo roxo", "Os números de 2027 e o que dizem sobre o seu ano."),
          "carta-da-semana": ("carta-da-semana.html", "A mão de um homem prestes a virar uma carta de tarot que brilha sobre veludo roxo, ao lado de uma vela e de um cristal", "Todos os domingos, uma carta para a semana que começa."),
          "fimdesemana": ("fimdesemana.html", "As mãos de um homem a baralhar cartas de tarot numa mesa de madeira junto a uma janela soalheira, com café e croissants", "O fim de semana também tem o seu céu.")}
for s, n in NOME.items():
    TRAVAM[f"h2027-{s}"] = (f"horoscopo-2027-{s}.html", f"O símbolo de {n} desenhado com estrelas douradas sobre o nascer do sol de 2027", f"{n} em 2027: o ano que está a chegar.")
for k, (f, alt, leg) in TRAVAM.items():
    png = os.path.expanduser(f"~/visuais-travam/img/{k}.png")
    if os.path.exists(png) and os.path.exists(f):
        webp(png, f"visuais/{k}.webp"); figura(f, f"/visuais/{k}.webp", alt, leg, f"/visuais/{k}.webp")

# sonhos: a convenção da casa (/sonho/img/<slug>.jpg, 1056×792)
for png in sorted(os.listdir(os.path.expanduser("~/visuais-sonhos/img")) if os.path.isdir(os.path.expanduser("~/visuais-sonhos/img")) else []):
    if not png.startswith("s-") or not png.endswith(".png"): continue
    slug = "sonhar-com-" + png[2:-4]; f = f"sonho/{slug}.html"
    if not os.path.exists(f): continue
    jpg = f"sonho/img/{slug}.jpg"
    if not os.path.exists(jpg):
        im = Image.open(os.path.expanduser(f"~/visuais-sonhos/img/{png}")).convert("RGB"); w, h = im.size; nh = int(w * 3 / 4); t0 = max(0, (h - nh) // 2)
        im = im.crop((0, t0, w, t0 + min(nh, h))).resize((1056, 792), Image.LANCZOS); im.save(jpg, "JPEG", quality=82, optimize=True)
        os.makedirs(os.path.expanduser("~/sonhos/img"), exist_ok=True); im.save(os.path.expanduser(f"~/sonhos/img/{slug}.jpg"), "JPEG", quality=82, optimize=True)
    t = open(f, encoding="utf-8").read()
    tit = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)[1]
    t2 = re.sub(r"<div class='sonho-img'><span class='sem'>[^<]*</span>", f"<div class='sonho-img'><img src='/sonho/img/{slug}.jpg' alt='{E(tit)}' loading='lazy' />", t, count=1)
    t2 = re.sub(r'(<meta property="og:image" content=")https://genialtarot.com/og-image\.(?:jpg|png)(")', lambda m: f"{m[1]}https://genialtarot.com/sonho/img/{slug}.jpg{m[2]}", t2, count=1)
    if t2 != t: open(f, "w", encoding="utf-8").write(t2); feitas.append(f)

print(f"{len(feitas)} páginas com imagem nova"); [print(" ", x) for x in feitas]
