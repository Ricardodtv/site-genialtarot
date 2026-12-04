#!/usr/bin/env python3
"""paginas-imacursos-gerar.py — 30/11/2026, pedido dele «faz todos os pontos» (análise do imacursos.com.br, 8 pontos).
Gera, a partir do molde do /curso-de-tarot (mesmo topo, estilo, menu e rodapé «gt-casa»):
  · /curso-baralho-cigano, /curso-de-astrologia, /curso-de-rezas  → ponto 3 (schema Course), com LISTA DE ESPERA
  · /assinatura  → ponto 1 (plano «Jardim de Almas», 2 planos lado a lado, mês/ano) — SEM preços e sem cobrança:
    preços e pagamento só com o OK dele; até lá é lista de espera
  · /opinioes   → ponto 2 (opiniões reais com schema Review, opinioes.js)
O «Tarot para principiantes» é o /curso-de-tarot que já existe (começa do zero) — não se faz página repetida.

PUBLICO: enquanto ele não aprovar, as páginas ficam com noindex (fora do sitemap e do Google) e sem ligações no site.
Quando disser que sim: pôr True na página, correr outra vez, gerar-sitemap.py, commit + push."""
import re, json, html

PUBLICO = {"curso-baralho-cigano": False, "curso-de-astrologia": False, "curso-de-rezas": False, "assinatura": False}
# ⚠️ /opinioes NÃO é deste gerador: já existe (23/11, decisão dele) com os comentários públicos do YouTube e SEM schema
# Review, porque os clientes das consultas preferem discrição. A 30/11 escrevi-lhe por cima sem querer; foi reposta.

MOLDE = open("curso-de-tarot.html", encoding="utf-8").read()
WA_SVG = re.search(r'<a class="btn btn-wa"[^>]*>(<svg.*?</svg>)', MOLDE, re.S).group(1)
BASE = "https://genialtarot.com/"

CSS_EXTRA = """<style>
  /* 30/11/2026: listas de espera, planos lado a lado e etiquetas de acesso (paginas-imacursos-gerar.py) */
  .em-breve { display:inline-block; font-size:.7rem; font-weight:800; letter-spacing:.14em; text-transform:uppercase; color:#fff;
    background:linear-gradient(135deg,#8a3ffc,#5b21b6); border-radius:999px; padding:.3rem .9rem; margin-left:.3rem; }
  .btn-espera { display:block; width:100%; max-width:32rem; margin:1.1rem auto 0; padding:.95rem 1.2rem; border:0; border-radius:999px; cursor:pointer;
    font:800 1.05rem/1.2 Inter,system-ui,sans-serif; color:#2a0c18; background:linear-gradient(135deg,#ffe9a6,#e2a93a); box-shadow:0 8px 24px rgba(226,169,58,.35); }
  .btn-espera small { display:block; font-weight:600; font-size:.8rem; opacity:.8; margin-top:.2rem; }
  .planos { display:grid; gap:1rem; margin-top:1rem; grid-template-columns:1fr; }
  @media (min-width:680px) { .planos { grid-template-columns:1fr 1fr; } }
  .plano { position:relative; border-radius:1.3rem; padding:1.3rem 1.1rem 1.1rem; background:oklch(0.21 0.06 290 / .8); border:1px solid var(--border); display:flex; flex-direction:column; }
  .plano.forte { border:2px solid oklch(0.85 0.13 88); box-shadow:0 0 0 4px oklch(0.85 0.13 88 / .12), 0 14px 40px -12px oklch(0.85 0.13 88 / .45); }
  .plano .fita { position:absolute; top:-.75rem; left:50%; transform:translateX(-50%); white-space:nowrap; font-size:.7rem; font-weight:800; letter-spacing:.12em;
    text-transform:uppercase; color:oklch(0.2 0.05 285); background:var(--gradient-gold); border-radius:999px; padding:.3rem .8rem; }
  .plano h3 { font-family:"Cinzel",var(--font-display); text-align:center; font-size:1.35rem; margin:.2rem 0 .1rem; }
  .plano .preco-p { text-align:center; font-family:var(--font-display); font-size:1.15rem; color:oklch(0.88 0.11 88); margin:.2rem 0 .7rem; }
  .plano ul { list-style:none; margin:0; padding:0; display:grid; gap:.45rem; flex:1; }
  .plano li { padding-left:1.6rem; position:relative; line-height:1.5; font-size:.95rem; }
  .plano li::before { content:"✦"; position:absolute; left:.2rem; color:oklch(0.85 0.13 88); }
  .plano .btn-espera { margin-top:1rem; }
  .duvidas-r { display:grid; gap:.6rem; margin-top:.9rem; }
  .duvidas-r div { border-radius:1rem; padding:.75rem .95rem; background:oklch(0.19 0.05 290 / .7); border:1px solid var(--border); line-height:1.55; font-size:.95rem; }
  .duvidas-r b { display:block; }
  .prova { display:flex; flex-wrap:wrap; justify-content:center; gap:.5rem; margin:1rem 0 0; }
  .prova a, .prova span { text-decoration:none; color:inherit; border:1px solid var(--border); border-radius:999px; padding:.4rem .85rem; font-size:.85rem; background:oklch(0.23 0.06 290 / .6); }
  .prova b { color:oklch(0.88 0.11 88); }
</style>"""


def numeros():
    """Ponto 8: números REAIS, lidos de comunidade-numeros.json (contados e datados, com fonte em /comunidade)."""
    n = json.load(open("comunidade-numeros.json", encoding="utf-8"))
    mil = lambda v: (f"{v/1000:.1f}".replace(".", ",").replace(",0", "") + " mil") if v >= 1000 else str(v)
    d = n["grupos"]["data"]; data = f"{d[8:10]}/{d[5:7]}/{d[:4]}"
    return (f'<div class="prova"><a href="/comunidade">👥 <b>{mil(n["grupos"]["valor"])}</b> nos grupos dos signos</a>'
            f'<a href="/comunidade">▶️ <b>{mil(n["youtube"]["valor"])}</b> no YouTube</a>'
            f'<span>🎓 desde <b>2012</b> a ensinar Tarot</span>'
            f'<a href="/comunidade">✔ números contados a {data}</a></div>')


def wa(texto, rotulo):
    from urllib.parse import quote
    return (f'<a class="btn btn-wa" href="https://wa.me/351914920427?text={quote("Olá Mestre Alberto, " + texto)}" '
            f'target="_blank" rel="noopener noreferrer">{WA_SVG} {rotulo}</a>')


def espera(item, planos=None, rotulo="⏳ Quero entrar na lista de espera", sub="avisamos primeiro quem lá estiver"):
    p = f' data-planos="{html.escape(planos)}"' if planos else ""
    return f'<button type="button" class="btn-espera" data-espera="{html.escape(item)}"{p}>{rotulo}<small>{sub}</small></button>'


def faq(pergs):
    corpo = "".join(f'<details class="pergunta"><summary>{html.escape(q)}</summary><p>{a}</p></details>' for q, a in pergs)
    sch = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer",
           "text": re.sub(r"<[^>]+>", "", a)}} for q, a in pergs]}
    return corpo, sch


def cartoes(lst):
    return '<div class="cartoes">' + "".join(f'<div class="cartao-r"><i>{i}</i><b>{t}</b>{d}</div>' for i, t, d in lst) + '</div>'


def curso(slug, nome, h1, etiqueta, sub, og, aprende, programa, para_quem, pergs, extra=""):
    url = BASE + slug
    fq, fsch = faq(pergs)
    corpo = f"""
  <header class="heroi">
    <img class="foto-heroi" src="/mestre-principal-v2.jpg" alt="Mestre Alberto, professor do {html.escape(nome)}" width="152" height="152" />
    <span class="etiqueta">{etiqueta}</span><span class="em-breve">Em preparação</span>
    <h1 class="text-gold-gradient">{h1}</h1>
    <p class="sub">{sub}</p>
    <div class="selos"><span>🎓 Com o Mestre Alberto</span><span>💻 Online, de qualquer país</span><span>⏳ Lista de espera aberta</span></div>
    {espera(nome)}
    {numeros()}
  </header>

  <section class="sentido">
    <h2><span class="selo">✨</span> O que vai aprender</h2>
    {cartoes(aprende)}
  </section>

  <section class="sentido">
    <h2><span class="selo">📜</span> O programa</h2>
    <ol class="passos">{"".join(f"<li><b>{t}</b>{d}</li>" for t, d in programa)}</ol>
    <p style="margin-top:.8rem;opacity:.85">O formato das aulas, as datas e o preço são anunciados primeiro a quem estiver na lista de espera.</p>
  </section>

  <section class="sentido">
    <h2><span class="selo">🙋</span> Para quem é</h2>
    <ul>{"".join(f"<li>{x}</li>" for x in para_quem)}</ul>
  </section>
{extra}
  <div class="promo">
    <span class="etiqueta">{html.escape(nome)}</span>
    <p>Ainda não abriu. Quem está na lista de espera sabe primeiro as datas e o preço, antes de abrir ao público.</p>
    {espera(nome)}
    <div class="botoes" style="max-width:32rem;margin:.8rem auto 0">{wa("tenho uma pergunta sobre o " + nome + ".", "Tenho uma pergunta")}</div>
  </div>

  <div class="gt-opinioes" data-servico="{html.escape(nome)}"></div>

  <section class="sentido">
    <h2><span class="selo">🎓</span> Já pode começar pelo Tarot</h2>
    <p>O <a href="/curso-de-tarot"><strong>Curso de Tarot</strong></a> está aberto: três meses, do zero, em aulas individuais por videochamada.
       E tem o <a href="/leia-o-tarot-sem-decorar">«Leia o Tarot Sem Decorar»</a> para estudar ao seu ritmo.</p>
  </section>

  <section class="sentido">
    <h2><span class="selo">❓</span> Perguntas frequentes</h2>
    {fq}
  </section>
"""
    sch = {"@type": "Course", "@id": url + "#curso", "name": f"{nome} — com o Mestre Alberto", "description": re.sub(r"<[^>]+>", "", sub),
           "url": url, "inLanguage": "pt", "image": BASE + og,
           "provider": {"@type": "Organization", "name": "Genial Tarot", "url": BASE},
           "author": {"@id": BASE + "sobre#mestre"},
           "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "instructor": {"@id": BASE + "sobre#mestre"}},
           "teaches": [t for _, t, _ in aprende]}
    return corpo, [sch, fsch], nome


PAGINAS = {}

# ── Baralho Cigano ─────────────────────────────────────────────────────────────────────────────────────────────────
PAGINAS["curso-baralho-cigano"] = dict(
    titulo="Curso de Baralho Cigano online — com o Mestre Alberto",
    desc="Curso de Baralho Cigano online com o Mestre Alberto: as 36 cartas, as combinações e a Mesa Real, do zero até às suas leituras. Lista de espera aberta.",
    og="og-image.jpg", migalha="Curso de Baralho Cigano",
    gera=lambda: curso("curso-baralho-cigano", "Curso de Baralho Cigano",
        "Curso de Baralho Cigano online", "Baralho Cigano · 36 cartas",
        "Aprenda a ler as 36 cartas do Baralho Cigano do zero: o sentido de cada carta, as combinações e a Mesa Real, com o Mestre Alberto, que desenhou o seu próprio Baralho Cigano GT.",
        "og-image.jpg",
        [("🃏", "As 36 cartas", "O que cada carta diz no amor, no trabalho e na saúde, do Cavaleiro à Cruz."),
         ("🔗", "As combinações", "Como as cartas se leem juntas: a carta ao lado muda o sentido da outra."),
         ("👑", "A Mesa Real", "A grande tiragem das 36 cartas, casa a casa, para ver a vida inteira de uma vez."),
         ("🔮", "As tiragens do dia a dia", "Tiragens de 3, 5 e 9 cartas para perguntas concretas.")],
        [("As cartas, uma a uma", "Os 36 símbolos e o que querem dizer em cada área da vida."),
         ("As cartas umas com as outras", "Pares e trios: a gramática do Baralho Cigano."),
         ("As tiragens curtas", "Perguntas concretas com 3, 5 e 9 cartas."),
         ("A Mesa Real", "As 36 casas, a carta da pessoa e as linhas que a rodeiam."),
         ("As suas leituras", "Prática com tiragens reais até ler por si, com segurança.")],
        ["Quem nunca pegou num Baralho Cigano e quer aprender do zero.",
         "Quem já lê <a href=\"/arcanos\">Tarot</a> e quer juntar o Cigano às suas leituras.",
         "Quem tem o <a href=\"/tarot-cigano\">Baralho Cigano</a> em casa e não sabe por onde começar."],
        [("Preciso de saber Tarot para aprender o Baralho Cigano?", "Não. São baralhos diferentes: o Baralho Cigano tem 36 cartas com imagens do dia a dia e aprende-se do zero."),
         ("Qual é a diferença entre o Tarot e o Baralho Cigano?", "O Tarot tem 78 cartas e fala muito do caminho interior; o Baralho Cigano tem 36 e é mais direto, ótimo para perguntas concretas. Veja a página <a href=\"/tarot-cigano\">Tarot Cigano</a>."),
         ("Quando abre o curso e quanto custa?", "As datas e o preço são anunciados primeiro a quem estiver na lista de espera, antes de abrir ao público."),
         ("Posso fazer o curso a partir do Brasil?", "Sim. O curso é online e pode ser feito a partir de Portugal, do Brasil ou de qualquer outro país.")]))

# ── Astrologia ─────────────────────────────────────────────────────────────────────────────────────────────────────
PAGINAS["curso-de-astrologia"] = dict(
    titulo="Curso de Astrologia online: aprenda a ler o seu mapa astral",   # 04/12 (O-798): ≤65 car., termo principal à frente; o noindex fica até ao OK dele
    desc="Curso de Astrologia online com o Mestre Alberto: signos, planetas, casas e aspetos, até ler o seu próprio mapa astral e os trânsitos. Lista de espera aberta.",
    og="mapa-astral-og.jpg", migalha="Curso de Astrologia",
    gera=lambda: curso("curso-de-astrologia", "Curso de Astrologia",
        "Curso de Astrologia online", "Astrologia · o mapa astral",
        "Aprenda a ler um mapa astral do zero: os signos, os planetas, as casas e os aspetos, até perceber o seu próprio mapa e o céu de cada dia, com o Mestre Alberto.",
        "mapa-astral-og.jpg",
        [("♈︎", "Os 12 signos", "O elemento, a qualidade e o planeta de cada signo, para lá do signo solar."),
         ("🪐", "Os planetas", "O Sol, a Lua, o ascendente e os planetas: o que cada um rege em si."),
         ("🏠", "As 12 casas", "As áreas da vida no mapa: dinheiro, amor, família, trabalho."),
         ("📐", "Os aspetos e os trânsitos", "Como os planetas falam entre si e o que o céu de hoje faz ao seu mapa.")],
        [("O alfabeto do céu", "Signos, planetas e casas: o que cada peça quer dizer."),
         ("O seu mapa astral", "Calcular e ler o seu mapa, com o <a href=\"/ascendente\">ascendente</a> e a Lua."),
         ("Os aspetos", "Conjunções, quadraturas, trígonos: as conversas entre planetas."),
         ("Os trânsitos", "Ler o céu do dia, os <a href=\"/retrogrados\">retrógrados</a> e as luas no seu mapa."),
         ("As suas leituras", "Ler mapas de outras pessoas e a compatibilidade entre dois mapas.")],
        ["Quem lê o horóscopo todos os dias e quer perceber de onde ele vem.",
         "Quem tem o <a href=\"/mapa-astral\">mapa astral</a> feito e quer saber lê-lo sozinho(a).",
         "Quem já lê Tarot e quer juntar a Astrologia às consultas."],
        [("Preciso de saber matemática ou astronomia?", "Não. Os mapas são calculados por programas; no curso aprende-se a LER o mapa, não a fazer contas."),
         ("O curso ensina a fazer o mapa astral de outras pessoas?", "Sim: começa pelo seu mapa e, no fim, lê os mapas de outras pessoas e a compatibilidade entre dois mapas."),
         ("Quando abre o curso e quanto custa?", "As datas e o preço são anunciados primeiro a quem estiver na lista de espera, antes de abrir ao público."),
         ("Posso fazer o curso a partir do Brasil?", "Sim. O curso é online e pode ser feito a partir de Portugal, do Brasil ou de qualquer outro país.")]))

# ── Rezas ──────────────────────────────────────────────────────────────────────────────────────────────────────────
AVISO_REZAS = """
  <div class="aviso-saude"><strong>⚠️ Uma nota importante</strong>As rezas e benzeduras são uma tradição espiritual e cultural portuguesa
    e não substituem o médico. No curso, isto é dito e repetido: quem está doente vai ao médico; a reza acompanha, nunca trata.</div>
"""
PAGINAS["curso-de-rezas"] = dict(
    titulo="Curso de Rezas e Benzeduras portuguesas — com o Mestre Alberto",
    desc="Curso de Rezas e Benzeduras da tradição portuguesa com o Mestre Alberto: mau olhado, quebranto, proteção da casa e os responsos. Lista de espera aberta.",
    og="og-image.jpg", migalha="Curso de Rezas e Benzeduras",
    gera=lambda: curso("curso-de-rezas", "Curso de Rezas e Benzeduras",
        "Curso de Rezas e Benzeduras portuguesas", "Rezas · tradição portuguesa",
        "Aprenda as rezas e benzeduras da tradição portuguesa, como as avós as faziam: o mau olhado, o quebranto, a proteção da casa e os responsos, com o Mestre Alberto.",
        "og-image.jpg",
        [("👁️", "Mau olhado e quebranto", "O que a tradição diz sobre o olhado e as rezas para o tirar."),
         ("🛡️", "Proteção e casa", "As orações de proteção, de limpar a casa e da boa energia."),
         ("⛪", "Responsos e santos", "O <a href=\"/responso-santo-antonio\">responso a Santo António</a> e as rezas dos santos."),
         ("📜", "A tradição", "De onde vêm as rezas, como se passavam de geração em geração e o respeito que pedem.")],
        [("A tradição das rezas", "A história das benzeduras em Portugal e o que pedem a quem as faz."),
         ("O olhado e o quebranto", "Como a tradição os vê e as rezas para os tirar."),
         ("Proteção e casa", "As orações de proteção, de limpar a casa e da boa energia."),
         ("Responsos e santos", "Santo António, Santa Bárbara e as rezas de cada dia."),
         ("Rezar com respeito", "Quando se reza, como se reza e quando se manda ao médico.")],
        ["Quem cresceu a ver a avó rezar e quer guardar essa tradição.",
         "Quem quer rezar pela sua família e pela sua casa.",
         "Quem gosta das <a href=\"/rezas-e-oracoes\">rezas e orações</a> do site e quer aprender a fazê-las."],
        [("O curso ensina a curar doenças?", "Não. As rezas e benzeduras são uma tradição espiritual e cultural e não substituem o médico. O curso ensina a tradição e as rezas, com esse respeito."),
         ("Preciso de ter algum dom?", "A tradição diz que as rezas se aprendem com respeito e fé. O curso começa do zero."),
         ("Quando abre o curso e quanto custa?", "As datas e o preço são anunciados primeiro a quem estiver na lista de espera, antes de abrir ao público."),
         ("Posso fazer o curso a partir do Brasil?", "Sim. O curso é online e pode ser feito a partir de Portugal, do Brasil ou de qualquer outro país.")],
        extra=AVISO_REZAS))


# ── Assinatura «Jardim de Almas» (ponto 1) ─────────────────────────────────────────────────────────────────────────
def assinatura():
    item = "Plano Jardim de Almas"
    pergs = [("O que é o Jardim de Almas?", "É o plano de membro do Genial Tarot: as rezas completas, os áudios do Mestre e as dúvidas rápidas pelo WhatsApp, por um valor por mês ou por ano."),
             ("Quanto custa?", "Os preços dos dois planos são anunciados primeiro a quem estiver na lista de espera, antes de abrir ao público."),
             ("Posso cancelar quando quiser?", "O plano mensal pode ser cancelado quando quiser; o anual é pago uma vez por ano. As condições completas aparecem antes de pagar."),
             ("O que fica grátis no site?", "Tudo o que hoje é grátis continua grátis: o <a href=\"/tarot-gratis\">Tarot Grátis</a>, o horóscopo do dia, os signos e os excertos das rezas.")]
    fq, fsch = faq(pergs)
    corpo = f"""
  <header class="heroi">
    <img class="foto-heroi" src="/mestre-principal-v2.jpg" alt="Mestre Alberto" width="152" height="152" />
    <span class="etiqueta">Plano de membro</span><span class="em-breve">Em breve</span>
    <h1 class="text-gold-gradient">🌸 Jardim de Almas</h1>
    <p class="sub">O plano de membro do Genial Tarot: as rezas completas, os áudios do Mestre Alberto e as suas dúvidas rápidas respondidas, por mês ou por ano.</p>
    {numeros()}
  </header>

  <section class="sentido">
    <h2><span class="selo">🌿</span> Escolha o seu plano</h2>
    <div class="planos">
      <div class="plano">
        <h3>Mensal</h3>
        <p class="preco-p">preço a anunciar</p>
        <ul>
          <li>As rezas completas, não só o excerto</li>
          <li>Os áudios das rezas na voz do Mestre Alberto</li>
          <li>Dúvidas rápidas pelo WhatsApp</li>
          <li>Cancela quando quiser</li>
        </ul>
        {espera(item, "Mensal|Anual", "⏳ Quero o Mensal", "entrar na lista de espera")}
      </div>
      <div class="plano forte">
        <span class="fita">✦ O mais completo ✦</span>
        <h3>Anual</h3>
        <p class="preco-p">preço a anunciar</p>
        <ul>
          <li>Tudo o que tem o Mensal</li>
          <li>Pago uma vez por ano</li>
          <li>Fica com o preço do ano inteiro</li>
        </ul>
        {espera(item, "Anual|Mensal", "⏳ Quero o Anual", "entrar na lista de espera")}
      </div>
    </div>
  </section>

  <section class="sentido">
    <h2><span class="selo">💬</span> Dúvidas rápidas</h2>
    <div class="duvidas-r">
      <div><b>📖 O que continua grátis?</b>Tudo o que hoje é grátis no site continua grátis. Nos cartões das <a href="/rezas-e-oracoes">rezas</a> vê logo o que é grátis e o que é para membros.</div>
      <div><b>💳 Como se paga?</b>Com cartão, Google Pay, Apple Pay ou MB WAY, como na loja. No Brasil, por PIX.</div>
      <div><b>⏳ Quando abre?</b>Quem está na lista de espera sabe primeiro, antes de abrir ao público.</div>
    </div>
  </section>

  <section class="sentido">
    <h2><span class="selo">❓</span> Perguntas frequentes</h2>
    {fq}
  </section>
"""
    sch = {"@type": "Service", "@id": BASE + "assinatura#plano", "name": "Jardim de Almas — plano de membro do Genial Tarot",
           "description": "As rezas completas, os áudios do Mestre Alberto e as dúvidas rápidas, por mês ou por ano.",
           "provider": {"@type": "Organization", "name": "Genial Tarot", "url": BASE}, "url": BASE + "assinatura"}
    return corpo, [sch, fsch], "Jardim de Almas"

PAGINAS["assinatura"] = dict(
    titulo="Jardim de Almas — o plano de membro do Genial Tarot",
    desc="Jardim de Almas, o plano de membro do Genial Tarot: as rezas completas, os áudios do Mestre Alberto e dúvidas rápidas, por mês ou por ano. Lista de espera.",
    og="comunidade-og.jpg", migalha="Jardim de Almas", gera=assinatura)


def montar(slug, P):
    corpo, schemas, nome = P["gera"]()
    url = BASE + slug
    s = MOLDE
    t, d = html.escape(P["titulo"], quote=True), html.escape(P["desc"], quote=True)
    s = re.sub(r"<title>.*?</title>", f"<title>{t}</title>", s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*"', f'<meta name="description" content="{d}"', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*"', f'<meta property="og:description" content="{d}"', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*"', f'<meta property="og:title" content="{t}"', s, count=1)
    s = s.replace(BASE + "curso-de-tarot-og.jpg", BASE + P["og"]).replace(BASE + "curso-de-tarot", url)
    robots = "" if PUBLICO[slug] else '<meta name="robots" content="noindex" />\n'
    s = s.replace('<link rel="canonical"', robots + '<link rel="canonical"', 1)
    graph = [x for x in schemas if x] + [{"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Início", "item": BASE},
        {"@type": "ListItem", "position": 2, "name": P["migalha"], "item": url}]}]
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: f'<script type="application/ld+json">\n{ld}\n</script>', s, count=1, flags=re.S)
    s = s.replace("</head>", CSS_EXTRA + "\n</head>", 1)
    a, b = s.index('<main class="container">') + len('<main class="container">'), s.index("<!-- gt-casa:inicio -->")
    s = s[:a] + "\n" + corpo + "\n" + s[b:]
    s = s.replace('<script src="/vivo.js" defer></script>',
                  '<script src="/lista-espera.js" defer></script>\n<script src="/opinioes.js" defer></script>\n<script src="/vivo.js" defer></script>', 1)
    assert "curso-de-tarot" not in s.split("<main")[0], slug   # nada do molde ficou no topo
    open(slug + ".html", "w", encoding="utf-8").write(s)
    print(f"{slug}.html — {'PÚBLICA' if PUBLICO[slug] else 'pré-visualização (noindex)'}")


for slug, P in PAGINAS.items():
    montar(slug, P)
