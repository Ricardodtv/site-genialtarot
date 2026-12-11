#!/usr/bin/env python3
"""/signos-no-ceu-antigo — 11/12/2026, pedido dele («em vez de imprimir, colocar na página como complemento e curiosidades
dos signos»; «sim, faz a página e publica»). Os 12 posters (~/posters-signos, arte do Urania's Mirror 1824, domínio público)
+ a história das gravuras + curiosidades REAIS de astronomia e mitologia por signo + «Quero este poster impresso»
(lista-espera.js → mede a procura sem gastar). Os símbolos dos signos no resto do site NÃO mudam (regra dele).
Molde: lendas-historicas.html (cabeçalho, estilo, gt-casa e rodapé vêm de lá).
  python3 signos-ceu-antigo-gerar.py → signos-no-ceu-antigo.html"""
import html, json, re
M = open("lendas-historicas.html", encoding="utf-8").read()
URL = "https://genialtarot.com/signos-no-ceu-antigo"
TIT = "Os Signos no Céu Antigo: as constelações do zodíaco e as suas curiosidades"
DES = "As 12 constelações do zodíaco nas gravuras do Urania's Mirror (1824): a estrela principal, o mito e as curiosidades de cada signo, e porque é que as datas já não coincidem."

# (n, nome, slug do site, nome no Brasil, estrela, mito, curiosidade, quando o Sol passa hoje na constelação)
S = [
 ("01","Carneiro","carneiro","Áries","Hamal, a mais brilhante, cujo nome vem do árabe e quer dizer «o carneiro».",
  "É o carneiro de velo de ouro que salvou Frixo e Hele e cujo tosão Jasão e os Argonautas foram buscar.",
  "Na gravura aparece por cima dele uma mosca, a Musca Borealis: uma constelação que existiu nos atlas antigos e que os astrónomos deixaram cair em 1922.",
  "19 de abril a 14 de maio"),
 ("02","Touro","touro","","Aldebaran, o «olho do touro», uma estrela gigante e alaranjada.",
  "Zeus transformou-se num touro branco para raptar a princesa Europa, que deu nome ao continente.",
  "No ombro do Touro estão as Plêiades, as «sete irmãs», o enxame de estrelas mais famoso do céu, e na cara as Híades.",
  "14 de maio a 21 de junho"),
 ("03","Gémeos","gemeos","Gêmeos","Pólux, ligeiramente mais brilhante do que Castor, o irmão.",
  "Castor e Pólux, os Dioscuros: quando Castor morreu, Pólux, que era imortal, pediu para partilhar a imortalidade com ele, e Zeus pô-los juntos no céu.",
  "Os marinheiros antigos tinham-nos como protetores; o fogo de Santelmo nos mastros era sinal de que os gémeos estavam a bordo.",
  "21 de junho a 20 de julho"),
 ("04","Caranguejo","caranguejo","Câncer","não tem nenhuma estrela brilhante: é a constelação mais ténue do zodíaco.",
  "Hera mandou um caranguejo atacar Hércules quando ele lutava com a Hidra; Hércules esmagou-o e Hera, agradecida, pô-lo no céu.",
  "Tem no centro o Presépio, um enxame de estrelas que se vê a olho nu como uma mancha. E deu nome ao Trópico de Câncer: há dois mil anos, o Sol estava nesta constelação no solstício de junho.",
  "20 de julho a 10 de agosto"),
 ("05","Leão","leao","","Regulus, o «pequeno rei», quase em cima da linha por onde passa o Sol.",
  "É o Leão de Nemeia, de pele impenetrável, vencido por Hércules no primeiro dos doze trabalhos.",
  "Por cima dele está o Leão Menor, uma constelação pequena inventada pelo astrónomo Hevelius em 1687. Todos os anos, em novembro, a chuva de estrelas das Leónidas parece sair da cabeça do Leão.",
  "10 de agosto a 16 de setembro"),
 ("06","Virgem","virgem","","Spica, a «espiga», que a Virgem segura na mão.",
  "Associada a Deméter, deusa das colheitas, e a Astreia, a deusa da justiça que foi a última a deixar a Terra.",
  "É a maior constelação do zodíaco e a segunda maior de todo o céu. O Sol passa nela mais de seis semanas.",
  "16 de setembro a 31 de outubro"),
 ("07","Balança","balanca","Libra","Zubenelgenubi e Zubeneschamali, nomes árabes que querem dizer «garra do sul» e «garra do norte».",
  "É a balança de Astreia, a deusa da justiça, que está ao lado no céu, na Virgem.",
  "É a única figura do zodíaco que não é um ser vivo, e as suas estrelas foram, na Antiguidade, as garras do Escorpião: daí os nomes que ainda hoje têm.",
  "31 de outubro a 23 de novembro"),
 ("08","Escorpião","escorpiao","","Antares, avermelhada, cujo nome quer dizer «rival de Marte».",
  "O escorpião que matou o caçador Órion. Para não se encontrarem, ficaram em lados opostos do céu: quando um nasce, o outro põe-se.",
  "O Sol passa só cerca de uma semana no Escorpião. Depois atravessa Ofiúco, o «portador da serpente», a constelação que não entrou nos doze signos.",
  "23 a 29 de novembro (e Ofiúco até 18 de dezembro)"),
 ("09","Sagitário","sagitario","","Kaus Australis, na ponta do arco.",
  "Um centauro arqueiro, muitas vezes ligado a Quíron, o sábio que ensinou heróis como Aquiles.",
  "A seta aponta para o centro da nossa galáxia, onde está um buraco negro gigante. Na gravura aparecem também o Telescópio e o Microscópio, constelações criadas no século XVIII em honra dos instrumentos da ciência.",
  "18 de dezembro a 20 de janeiro"),
 ("10","Capricórnio","capricornio","","Deneb Algedi, a «cauda da cabra».",
  "Uma cabra com cauda de peixe: o deus Pã, que ao fugir do monstro Tífon saltou ao rio e só metade dele se transformou em peixe.",
  "Deu nome ao Trópico de Capricórnio, porque há dois mil anos o Sol estava aqui no solstício de dezembro. É uma das constelações mais antigas que se conhecem, já desenhada na Babilónia.",
  "20 de janeiro a 16 de fevereiro"),
 ("11","Aquário","aquario","","Sadalsuud, que quer dizer «a sorte das sortes».",
  "Ganimedes, o jovem que Zeus levou para o Olimpo para servir a bebida dos deuses.",
  "Na gravura há um balão de ar quente, o «Ballon Aérostatique»: uma constelação inventada em 1798 em honra dos irmãos Montgolfier, que já não existe. A água do Aquário corre para Fomalhaut, a estrela do Peixe Austral.",
  "16 de fevereiro a 12 de março"),
 ("12","Peixes","peixes","","Alrescha, «a corda», no nó que prende os dois peixes.",
  "Afrodite e o filho Eros transformaram-se em peixes para fugir do monstro Tífon e ataram-se com uma fita para não se perderem.",
  "É aqui que está hoje o ponto do equinócio de março, o início da primavera no hemisfério norte. É dele que vem a ideia da «Era de Peixes» e da «Era de Aquário» que há de vir.",
  "12 de março a 19 de abril"),
]
e = html.escape

def cartao(n, nome, slug, br, estrela, mito, curio, sol):
    nm = nome + (f" ({br})" if br else "")
    return (f'<article class="cartao signo-antigo" id="{slug}"><div class="sa-img"><img src="/signos-ceu-antigo/{n}-{slug}.webp" '
            f'alt="Poster de {e(nm)}: a constelação na gravura do Urania\'s Mirror, 1824" width="640" height="904" loading="lazy" decoding="async"></div>'
            f'<div class="sa-txt"><h2>{e(nm)}</h2>'
            f'<p><b>⭐ A estrela:</b> {e(estrela)}</p><p><b>📜 O mito:</b> {e(mito)}</p><p><b>✨ Curiosidade:</b> {e(curio)}</p>'
            f'<p class="sa-sol"><b>☀️ O Sol na constelação hoje:</b> {e(sol)}.</p>'
            f'<p class="sa-ligas"><a href="/signo/{slug}">Ler o signo de {e(nome)} →</a></p>'
            f'<button type="button" class="sa-quero" data-espera="Poster {e(nome)} (A3, Urania\'s Mirror)">🖼️ Quero este poster impresso</button></div></article>')

CORPO = f"""  <section class="heroi">
    <img class="foto-mestre" src="/mestre-roda.jpg" alt="Mestre Alberto" width="120" height="120" />
    <h1><span class="az">Os Signos no Céu Antigo</span></h1>
    <p class="sub">As doze constelações do zodíaco como se desenhavam há duzentos anos, com a estrela, o mito e a curiosidade de cada uma.</p>
  </section>
  <section class="cartao texto"><h2>Um atlas de 1824 para aprender o céu</h2>
<p>Em 1824 saiu em Londres uma caixa de 32 cartões chamada <i>Urania's Mirror</i>, «o espelho de Urânia», a musa da astronomia. Cada cartão mostrava uma constelação desenhada à maneira antiga, com as figuras dos mitos, e tinha pequenos furos no sítio das estrelas: quem o pusesse contra uma vela via as estrelas acesas, tal como no céu. As gravuras são de Sidney Hall e são hoje de domínio público.</p>
<p>Juntámos as doze do zodíaco em posters, com a moldura do Genial Tarot e uma frase para cada signo. Por baixo de cada um fica o que vale a pena saber: a estrela principal, o mito que deu origem à figura e uma curiosidade que poucos conhecem.</p>
<h2>Porque é que as datas não coincidem</h2>
<p>Os signos e as constelações têm os mesmos nomes, mas não são a mesma coisa. Os signos são doze partes iguais do caminho do Sol, contadas a partir do equinócio de março; foi assim que a astrologia os fixou há cerca de dois mil anos. As constelações são grupos de estrelas, de tamanhos muito diferentes. Como o eixo da Terra oscila devagar, um grau a cada 72 anos, o equinócio foi recuando e hoje o Sol está na constelação anterior à do signo durante boa parte do mês. Em cada poster indicamos quando o Sol passa hoje na constelação, para comparar com as datas do <a href="/signos-do-zodiaco">signo</a>.</p></section>
{''.join(cartao(*s) for s in S)}
  <section class="cartao texto"><h2>E Ofiúco, o «13.º signo»?</h2><p>Entre o Escorpião e o Sagitário, o Sol atravessa também Ofiúco, o homem que segura uma serpente, de 29 de novembro a 18 de dezembro. Nunca foi um signo: a astrologia ficou com doze partes iguais, uma por mês, e deixou-o de fora. De vez em quando a notícia volta a circular como se fosse nova, mas os astrónomos conhecem-no desde a Antiguidade.</p>
<p>Os posters estão à venda? Ainda não. Se gostava de ter o do seu signo impresso em A3, carregue em «Quero este poster impresso» e avisamos quando estiver disponível.</p></section>
  <section class="cartao" style="text-align:center"><h2>Continue a viagem</h2><div class="ligas"><a href="/signos-do-zodiaco">♈︎ Os 12 Signos</a><a href="/horoscopo-do-dia">🔮 Horóscopo de Hoje</a><a href="/noticias-do-ceu">🌌 Notícias do Céu</a><a href="/eclipses-2027">🌑 Eclipses de 2027</a><a href="/lendas-historicas">📜 Lendas Históricas</a></div></section>
"""
FAQ = [("O que é o Urania's Mirror?", "É uma caixa de 32 cartões de constelações publicada em Londres em 1824, com gravuras de Sidney Hall. Os cartões tinham furos no lugar das estrelas para se verem contra a luz. As gravuras estão hoje em domínio público."),
       ("Signo e constelação são a mesma coisa?", "Não. O signo é uma das doze partes iguais do caminho do Sol, contadas a partir do equinócio de março. A constelação é um grupo de estrelas com o mesmo nome. Por causa da precessão dos equinócios, hoje o Sol está numa constelação diferente da do signo durante boa parte do mês."),
       ("Qual é a constelação do zodíaco mais pequena e a maior?", "A mais ténue é o Caranguejo, sem estrelas brilhantes. A maior é a Virgem, que é também a segunda maior constelação de todo o céu."),
       ("Ofiúco é o 13.º signo?", "Ofiúco é uma constelação que o Sol atravessa entre 29 de novembro e 18 de dezembro, mas nunca foi um signo. A astrologia divide o caminho do Sol em doze partes iguais e não o incluiu.")]
faq_html = ('<section class="faq-genial" style="max-width:760px;margin:2rem auto;padding:1.2rem 1.4rem;border:1px solid rgba(212,175,55,.35);border-radius:16px;background:rgba(255,255,255,.04);line-height:1.6"><h2 style="margin-top:0">Perguntas frequentes</h2>'
            + "".join(f'<h3 style="font-size:1.05rem;margin:1rem 0 .3rem">{e(q)}</h3><p style="margin:0">{e(a)}</p>' for q, a in FAQ) + "</section>\n")
LD = json.dumps({"@context": "https://schema.org", "@graph": [
    {"@type": "Article", "headline": TIT, "description": DES, "image": {"@type": "ImageObject", "url": "https://genialtarot.com/signos-ceu-antigo-og.jpg"},
     "url": URL, "inLanguage": "pt", "author": {"@type": "Person", "name": "Mestre Alberto", "url": "https://genialtarot.com/sobre"},
     "publisher": {"@type": "Organization", "name": "Genial Tarot", "url": "https://genialtarot.com/"}, "datePublished": "2026-12-11"},
    {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": "https://genialtarot.com/"},
     {"@type": "ListItem", "position": 2, "name": "Os 12 Signos", "item": "https://genialtarot.com/signos-do-zodiaco"},
     {"@type": "ListItem", "position": 3, "name": "Os Signos no Céu Antigo", "item": URL}]}]}, ensure_ascii=False)
LDF = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}, ensure_ascii=False)
CSS = """.signo-antigo{display:grid;grid-template-columns:minmax(0,15rem) 1fr;gap:1.3rem;align-items:start}
.signo-antigo .sa-img img{width:100%;height:auto;border-radius:10px;box-shadow:0 10px 30px rgba(0,0,0,.45)}
.signo-antigo h2{margin-top:0}.signo-antigo p{margin:.45rem 0}.signo-antigo .sa-sol{opacity:.9}
.sa-quero{margin-top:.7rem;padding:.65rem 1.1rem;border:1px solid rgba(243,198,74,.6);border-radius:999px;background:rgba(243,198,74,.12);color:#ffe2a0;font:inherit;font-weight:700;cursor:pointer}
.sa-quero:hover{background:rgba(243,198,74,.22)}
@media (max-width:40rem){.signo-antigo{grid-template-columns:1fr}.signo-antigo .sa-img{max-width:17rem;margin:0 auto}}
"""
h = M
cab = h[:h.index('<script type="application/ld+json">')]
cab = re.sub(r"<title>.*?</title>", f"<title>{e(TIT)}</title>", cab)
cab = re.sub(r'<meta name="description" content="[^"]*" />', f'<meta name="description" content="{e(DES)}" />', cab)
cab = re.sub(r'<meta property="og:title" content="[^"]*" />', f'<meta property="og:title" content="{e(TIT)}" />', cab)
cab = re.sub(r'<meta property="og:description" content="[^"]*" />', f'<meta property="og:description" content="{e(DES)}" />', cab)
cab = cab.replace("https://genialtarot.com/lendas-historicas", URL).replace("https://genialtarot.com/og-image.jpg", "https://genialtarot.com/signos-ceu-antigo-og.jpg")
estilo = h[h.index("<style>"):h.index("</style>") + 8].replace("</style>", CSS + "</style>")
corpo0 = h[h.index("<body>"):h.index('  <section class="heroi">')].replace('href="/historias-e-lendas"', 'href="/signos-do-zodiaco"').replace("Histórias e Lendas</a>", "Os 12 Signos</a>")
resto = h[h.index("<!-- gt-casa:inicio -->"):]
resto = resto.replace('<script src="/vivo.js" defer></script>', '<script src="/lista-espera.js" defer></script>\n<script src="/vivo.js" defer></script>')
out = (cab + f'<script type="application/ld+json">\n{LD}\n</script>\n' + estilo + f'\n<script type="application/ld+json">\n{LDF}\n</script>\n</head>\n'
       + corpo0 + CORPO + faq_html + resto)
out = out.replace("<!doctype html>", "<!doctype html>\n<!-- gerada por signos-ceu-antigo-gerar.py (11/12/2026) -->", 1)
open("signos-no-ceu-antigo.html", "w", encoding="utf-8").write(out)
print("ok", len(out))
