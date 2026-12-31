#!/usr/bin/env python3
"""🏆 Termos mais procurados (12 meses) — pedido dele 13/12 (captura HA-0090, lista «Os mais procurados», ~/site-painel/topo.json):
«otimiza o site para todos estes termos».

Só CORPO (a guarda-google.py deu 🟢 SEGUE em todas, tipo corpo): uma secção com H2 e texto que responde às pesquisas com
as palavras exatas (pt-PT e Brasil: tarot/tarô, Áries, Câncer, Libra…) + ligações internas com esse texto entre páginas.
Não toca em <title>, <h1> nem description. Bloco entre <!--termos:inicio--> e <!--termos:fim-->, antes de «Perguntas
frequentes» (ou do rodapé). Idempotente: corre-se outra vez e o bloco é substituído; gerar-signos.py chama-o no fim
(a /signos-do-zodiaco é refeita por ele).

  python3 termos-topo.py [--ver]
"""
import re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
A = lambda href, txt: f'<a href="{href}">{txt}</a>'

BLOCOS = {
# ── «tarot cartas», «cartas de tarot», «carta de tarô», «baralho de tarot», «tarot cards», «o que é tarô», «tarot ou tarô»
"tarot": f"""<h2>As cartas de tarot (tarô): quantas são e o que significam</h2>
<p>Um baralho de tarot tem <b>78 cartas</b>. As <b>22 cartas dos Arcanos Maiores</b>, de {A("/arcano-00-o-louco","O Louco")} a {A("/arcano-21-o-mundo","O Mundo")}, falam dos grandes momentos da vida. As <b>56 cartas dos {A("/arcanos-menores","Arcanos Menores")}</b> dividem-se em quatro naipes (Copas, Paus, Espadas e Ouros), cada um com 14 cartas: do Ás ao 10 e quatro figuras. Nesta página tem as cartas de tarot todas, com o significado de cada uma.</p>
<p><b>Tarot ou tarô?</b> É a mesma coisa: em Portugal diz-se «tarot», no Brasil escreve-se muitas vezes «tarô». As cartas de tarô e as cartas de tarot são o mesmo baralho, e os significados também.</p>
<p><b>Tarot cartas, carta tarot:</b> quem escreve assim no Google quer quase sempre saber o que significa uma carta que lhe saiu. Procure-a nesta página pelo nome ou pelo número; cada carta tem o sentido direito e o invertido.</p>
<p>O baralho mais usado é o {A("/tarot-rider-waite","Rider-Waite")}, e é nele que se baseiam as nossas cartas. Se quiser ouvir cada carta a falar, abra o {A("/tarot-vivo","Tarot Vivo")}; se quiser tirar uma carta agora, faça uma {A("/tarot-gratis","leitura de tarot grátis")}.</p>""",

# ── a /carta-de-tarot é a carta de NASCIMENTO: ponte para quem procura as 78 cartas
"carta-de-tarot": f"""<h2>Procura as 78 cartas de tarot?</h2>
<p>Esta página calcula a <b>carta de tarot do seu nascimento</b>, uma só, a partir da data. Se procura o baralho inteiro, as <b>cartas de tarot</b> (ou <b>cartas de tarô</b>, como se diz no Brasil) com o significado de cada uma, estão todas em {A("/tarot","As 78 cartas de tarot")}: os 22 Arcanos Maiores e os 56 {A("/arcanos-menores","Arcanos Menores")}. Para uma pergunta concreta, há também o {A("/tarot-gratis","tarot online grátis")} e a {A("/tiragem-sim-ou-nao","tiragem sim ou não")}.</p>""",

# ── «horóscopo hoje», «horóscopo de hoje», «horóscopo diário», «signos hoje», «horóscopo do dia grátis», «horóscopo touro hoje»
"horoscopo-do-dia": """<h2>Horóscopo de hoje para os 12 signos</h2>
<p>O <b>horóscopo de hoje</b> (há quem escreva só <b>horóscopo hoje</b>) é grátis e muda todos os dias: escolha o seu signo e leia o que o céu de hoje lhe traz no amor, no trabalho e na energia do dia. É um <b>horóscopo diário</b> feito a partir das posições reais dos planetas, não de frases repetidas.</p>
<p><b>Signos de hoje:</b> """ + " · ".join(f'<a href="/signo/{s}#hoje">{n}</a>' for s, n in [
    ("carneiro", "Carneiro (Áries) hoje"), ("touro", "Touro hoje"), ("gemeos", "Gémeos (Gêmeos) hoje"), ("caranguejo", "Caranguejo (Câncer) hoje"),
    ("leao", "Leão hoje"), ("virgem", "Virgem hoje"), ("balanca", "Balança (Libra) hoje"), ("escorpiao", "Escorpião hoje"),
    ("sagitario", "Sagitário hoje"), ("capricornio", "Capricórnio hoje"), ("aquario", "Aquário hoje"), ("peixes", "Peixes hoje")]) + """.</p>
<p>Quer saber o que vem a seguir? Veja o <a href="/horoscopo-de-amanha">horóscopo de amanhã</a> ou o <a href="/horoscopo-semanal">horóscopo semanal</a>. Não sabe o seu signo? Está nas <a href="/datas-dos-signos">datas dos signos</a>.</p>""",

# ── «signos zodíaco», «12 signos», «quais são os signos», «todos os signos», «signos astrológicos», «signos significado»
"signos-do-zodiaco": """<h2>Quais são os 12 signos do zodíaco?</h2>
<p>Quem escreve «signos zodíaco» no Google quer saber quais são, por que ordem e em que datas. Os <b>12 signos do zodíaco</b>, pela ordem, com as datas habituais (no Brasil, Áries, Câncer e Libra são os nomes de Carneiro, Caranguejo e Balança):</p>
<ol>""" + "".join(f'<li><a href="/signo/{s}">{n}</a>: {d}</li>' for s, n, d in [
    ("carneiro", "Carneiro (Áries)", "21 de março a 19 de abril"), ("touro", "Touro", "20 de abril a 20 de maio"),
    ("gemeos", "Gémeos (Gêmeos)", "21 de maio a 20 de junho"), ("caranguejo", "Caranguejo (Câncer)", "21 de junho a 22 de julho"),
    ("leao", "Leão", "23 de julho a 22 de agosto"), ("virgem", "Virgem", "23 de agosto a 22 de setembro"),
    ("balanca", "Balança (Libra)", "23 de setembro a 22 de outubro"), ("escorpiao", "Escorpião", "23 de outubro a 21 de novembro"),
    ("sagitario", "Sagitário", "22 de novembro a 21 de dezembro"), ("capricornio", "Capricórnio", "22 de dezembro a 19 de janeiro"),
    ("aquario", "Aquário", "20 de janeiro a 18 de fevereiro"), ("peixes", "Peixes", "19 de fevereiro a 20 de março")]) + """</ol>
<p>O <b>significado dos signos</b> vem de três coisas: o elemento (fogo, terra, ar ou água), o modo (cardinal, fixo ou mutável) e o planeta que rege cada um. Quem nasce perto da mudança de signo deve confirmar a hora exata nas <a href="/datas-dos-signos">datas dos signos</a>. E para saber o que os astros dizem a todos os signos hoje, veja o <a href="/horoscopo-do-dia">horóscopo do dia</a>.</p>""",

# ── «tarot online», «tarot grátis», «tarot online grátis», «tarot do dia», «leitura de tarot», «tarot free / reading»
"tarot-gratis": """<h2>Tarot online grátis: como fazer a sua leitura de tarot</h2>
<p>Este <b>tarot online grátis</b> não pede registo nem pagamento: basta preencher os seus dados, com um e-mail válido. Pense na sua pergunta com calma, baralhe e escolha as cartas: a leitura de tarot aparece logo, com o significado de cada carta na posição em que saiu.</p>
<ul>
<li><b>Tarot do dia:</b> uma só carta para o dia de hoje, na <a href="/tiragem-carta-do-dia">carta do dia</a>.</li>
<li><b>Pergunta de sim ou não:</b> a <a href="/tiragem-sim-ou-nao">tiragem sim ou não</a>.</li>
<li><b>Amor:</b> a <a href="/tiragem-do-amor">tiragem do amor</a>.</li>
<li><b>Passado, presente e futuro:</b> a <a href="/tiragem-tres-cartas">tiragem de três cartas</a>.</li>
</ul>
<p>O tarot grátis dá-lhe uma primeira resposta. Para uma leitura de tarot feita por uma pessoa, à sua medida, há a <a href="/consulta-de-tarot-online">consulta de tarot online</a> com o Mestre Alberto. E se quiser conhecer as cartas, estão todas em <a href="/tarot">as 78 cartas de tarot</a>.</p>""",

# ── «tarot sim ou não», «sim ou não tarot», «yes or no tarot» (todas as grafias)
"tiragem-sim-ou-nao": """<h2>Tarot sim ou não: a resposta rápida das cartas</h2>
<p>O <b>tarot sim ou não</b> serve para perguntas fechadas, daquelas que pedem uma resposta curta: «Ele volta?», «Consigo o emprego?», «É boa altura para mudar?». Faça uma pergunta de cada vez, sobre algo que dependa de si ou que vá acontecer em breve. As cartas direitas puxam para o sim, as invertidas para o não, e algumas pedem para esperar.</p>
<p>Se a resposta for «talvez», é sinal de que a pergunta precisa de mais cartas: experimente a <a href="/tiragem-tres-cartas">tiragem de três cartas</a> ou veja <a href="/cartas-do-tarot-sim-ou-nao">que cartas do tarot dizem sim ou não</a>. Em inglês chama-se «yes or no tarot»; aqui é grátis e em português. Também lhe chamam <b>tarot sim não</b>, sem o «ou»: é a mesma tiragem.</p>""",

# ── «hipnose clínica», «o que é hipnose», «auto hipnose», «hipnose funciona», «hipnose para dormir», «hipnoterapia», «curso de hipnose»…
"hipnose": """<h2>Hipnose: as perguntas que mais me fazem</h2>
<p><b>O que é hipnose?</b> É um estado natural de foco e relaxamento, em que a pessoa continua consciente e no controlo. A <b>hipnoterapia</b> é usar esse estado para trabalhar um tema concreto, como um medo, um bloqueio ou um hábito.</p>
<p><b>A hipnose funciona? A hipnose é real?</b> É um estado real e conhecido, mas cada pessoa reage de forma diferente e não há resultados garantidos. Por isso começo sempre com uma conversa honesta sobre o que pode e o que não pode esperar.</p>
<p><b>Hipnose clínica:</b> é o nome dado à hipnose usada com fins terapêuticos. A hipnoterapia não substitui acompanhamento médico ou psicológico; se estiver em tratamento, fale primeiro com o seu médico.</p>
<p><b>Auto-hipnose e hipnose para dormir:</b> são técnicas de relaxamento guiado que a própria pessoa pode aprender. Ajudam a acalmar a mente antes de dormir, mas não tratam insónias com causa médica.</p>
<p><b>Hipnose ericksoniana e hipnose regressiva</b> são duas abordagens diferentes: a primeira usa uma linguagem indireta e conversada, a segunda procura memórias do passado. Na consulta explico qual faz sentido para o seu caso, e se nenhuma fizer sentido, digo-lho.</p>
<p><b>Hipnose online:</b> a sessão pode ser feita por videochamada, com o mesmo cuidado da sessão presencial em Fafe.</p>""",

# ── «astrologia signos», «o que é astrologia», «astrologia hoje», «astrologia significado»
"astrologia": """<h2>Astrologia e signos: o significado em poucas palavras</h2>
<p>A palavra <b>astrologia</b> vem do grego e significa «estudo dos astros». É a tradição que relaciona a posição do Sol, da Lua e dos planetas com a vida das pessoas. O <b>signo</b> é a parte mais conhecida: diz onde estava o Sol quando nasceu. Mas o mapa completo inclui também a Lua, o <a href="/ascendente">ascendente</a> e as casas.</p>
<p>Para a <b>astrologia de hoje</b>, comece pelo <a href="/horoscopo-do-dia">horóscopo do dia</a>; para conhecer os 12 signos, veja <a href="/signos-do-zodiaco">os signos do zodíaco</a> e as <a href="/datas-dos-signos">datas dos signos</a>; e para o seu caso, o <a href="/mapa-astral">mapa astral</a>.</p>""",

# ── «lendas de portugal», «lendas portuguesas», «mitos e lendas», «as lendas», «o que são lendas»
"historias-e-lendas": """<h2>Lendas de Portugal: as lendas portuguesas mais conhecidas</h2>
<p><b>O que são lendas?</b> São histórias contadas de geração em geração, que juntam factos e imaginação para explicar um lugar, um nome ou um costume. As <b>lendas portuguesas</b> estão em todo o país:</p>
<ul>
<li><a href="/lenda-galo-de-barcelos">O Galo de Barcelos</a></li>
<li><a href="/lenda-milagre-das-rosas">O Milagre das Rosas</a></li>
<li><a href="/lenda-padeira-de-aljubarrota">A Padeira de Aljubarrota</a></li>
<li><a href="/lenda-nazare-fuas-roupinho">A lenda da Nazaré</a></li>
<li><a href="/lenda-sete-cidades">A lenda das Sete Cidades</a></li>
<li><a href="/lenda-moura-encantada">A Moura Encantada</a></li>
<li><a href="/lenda-amendoeiras-em-flor">As Amendoeiras em Flor</a></li>
<li><a href="/lenda-ponte-da-misarela">A Ponte da Misarela</a></li>
<li><a href="/lenda-sao-martinho">A lenda de São Martinho</a></li>
<li><a href="/lenda-pedro-sem">Pedro Sem</a></li>
<li><a href="/lenda-justica-de-fafe">A Justiça de Fafe</a></li>
</ul>
<p>Há também as <a href="/lendas-de-lisboa">lendas de Lisboa</a>, as <a href="/lendas-de-coimbra">lendas de Coimbra</a>, as <a href="/lendas-historicas">lendas históricas</a>, as <a href="/lendas-urbanas">lendas urbanas</a> e, do outro lado do Atlântico, as <a href="/lendas-brasileiras">lendas brasileiras</a>.</p>""",

# ── «signos datas», «signos e datas», «signos data», «signos meses», «signos agosto»
"datas-dos-signos": """<h2>Signos e datas, mês a mês</h2>
<p>Cada mês tem dois signos, porque o Sol muda de signo perto do dia 20. Resumo rápido dos <b>signos por mês</b>:</p>
<ul>
<li><b>Janeiro:</b> Capricórnio até 19, Aquário a partir de 20</li>
<li><b>Fevereiro:</b> Aquário até 18, Peixes a partir de 19</li>
<li><b>Março:</b> Peixes até 20, Carneiro (Áries) a partir de 21</li>
<li><b>Abril:</b> Carneiro até 19, Touro a partir de 20</li>
<li><b>Maio:</b> Touro até 20, Gémeos a partir de 21</li>
<li><b>Junho:</b> Gémeos até 20, Caranguejo (Câncer) a partir de 21</li>
<li><b>Julho:</b> Caranguejo até 22, Leão a partir de 23</li>
<li><b>Agosto:</b> Leão até 22, Virgem a partir de 23</li>
<li><b>Setembro:</b> Virgem até 22, Balança (Libra) a partir de 23</li>
<li><b>Outubro:</b> Balança até 22, Escorpião a partir de 23</li>
<li><b>Novembro:</b> Escorpião até 21, Sagitário a partir de 22</li>
<li><b>Dezembro:</b> Sagitário até 21, Capricórnio a partir de 22</li>
</ul>
<p>São as datas habituais: no dia da mudança, o signo depende da hora (veja a cúspide acima). Para o que cada signo significa, veja <a href="/signos-do-zodiaco">os 12 signos do zodíaco</a>.</p>""",

# ── «horóscopo chinês», «signos chineses», «astrologia chinesa»
"horoscopo-chines": """<h2>Signos chineses: a astrologia chinesa em resumo</h2>
<p>No <b>horóscopo chinês</b>, o signo não depende do mês mas do <b>ano</b> em que nasceu. Os 12 <b>signos chineses</b> são animais: Rato, Boi, Tigre, Coelho, Dragão, Serpente, Cavalo, Cabra, Macaco, Galo, Cão e Porco. A <b>astrologia chinesa</b> junta a cada animal um dos 5 elementos (madeira, fogo, terra, metal e água) e a energia yin ou yang.</p>
<p>Atenção a quem nasceu em janeiro ou no início de fevereiro: o ano chinês começa no Ano Novo Chinês, que muda de data todos os anos. Use a calculadora acima com a sua data completa. E para o lado ocidental do seu céu, veja os <a href="/signos-do-zodiaco">signos do zodíaco</a>.</p>""",

# ── «brasil lendas», «lendas do brasil»
"lendas-brasileiras": """<h2>Lendas do Brasil: as mais contadas</h2>
<p>As <b>lendas do Brasil</b> misturam as tradições indígenas, africanas e portuguesas. As mais conhecidas estão nesta página: o Saci-Pererê, o Curupira, a Iara, o Boitatá, a Mula sem Cabeça, o Boto cor-de-rosa, a Cuca, o Lobisomem, o Negrinho do Pastoreio e a Vitória-régia. Muitas têm primas do lado de cá do mar: veja as <a href="/historias-e-lendas">lendas de Portugal</a>.</p>""",
# ── O-884/O-895 (13/12): «horóscopo 2026», «2026 astrologia»
"signos-2026": """<h2>Horóscopo 2026 e astrologia 2026: o ano em resumo</h2>
<p>O <b>horóscopo 2026</b> de cada signo está nesta página, do princípio ao fim do ano. Na <b>astrologia de 2026</b> o que pesou foram os planetas lentos: Neptuno entrou em Carneiro a 26 de janeiro, Saturno a 14 de fevereiro, Úrano passou para Gémeos a 26 de abril e Júpiter para Leão a 30 de junho. Houve quatro eclipses, o último a 28 de agosto, em Peixes.</p>
<p>O ano está a acabar. Para o que vem a seguir, veja o <a href="/horoscopo-2027">horóscopo 2027</a>, os <a href="/melhores-signos-2027">melhores signos de 2027</a> e os <a href="/eclipses-2027">eclipses de 2027</a>.</p>""",
}


def aplica(cam, bloco, ver=False):
    f = RAIZ / f"{cam}.html"
    s = f.read_text(encoding="utf-8")
    s = re.sub(r"<!--termos:inicio-->.*?<!--termos:fim-->\n?", "", s, flags=re.S)
    for href in re.findall(r'href="/([^"#]+)', bloco):          # nunca uma ligação para uma página que não existe
        if not ((RAIZ / f"{href}.html").exists() or (RAIZ / href / "index.html").exists()):
            raise SystemExit(f"⛔ {cam}: a ligação /{href} não existe")
    corpo_i = s.find("<body")
    i = -1
    fm = s.find("<!-- frescura:inicio", corpo_i)
    for m in re.finditer(r"<h2[^>]*>(.*?)</h2>", s[corpo_i:], flags=re.S):
        if re.search(r"Perguntas (frequentes|que nos fazem)", re.sub(r"<[^>]+>", "", m.group(1))):
            i = corpo_i + m.start(); break
    if fm >= 0 and (i < 0 or fm < i): i = fm
    if i >= 0:
        sec = s.rfind("<section", corpo_i, i)                    # se o H2 está dentro de uma <section>, entrar antes dela
        if sec >= 0 and s.rfind("</section>", sec, i) < 0: i = sec
    else:
        i = s.find("<footer", corpo_i)
        if i < 0: i = s.rfind("</main>")
    i = s.rfind("\n", 0, i) + 1                                   # início de linha
    # recuar para fora de uma <section> aberta nessa linha (o H2 «Perguntas» costuma estar dentro de <section class="cartao">)
    if "<h1" in s[i:s.find("\n", i)]:
        print(f"⚠️ {cam}: o ponto de entrada está na linha do <h1>; não mexo"); return
    m = re.match(r"\s*<section[^>]*>", s[i:])
    html = f'<!--termos:inicio--><section class="termos-topo" style="max-width:760px;margin:2rem auto;padding:1.2rem 1.4rem;border:1px solid rgba(212,175,55,.35);border-radius:16px;background:rgba(255,255,255,.04);line-height:1.6"><style>.termos-topo a{{color:#f2c96b;text-decoration:underline}}</style>\n{bloco}\n</section><!--termos:fim-->\n'
    novo = s[:i] + html + s[i:]
    if ver:
        print(f"— {cam}: entra antes de «{s[i:i+90].strip()}»")
    else:
        f.write_text(novo, encoding="utf-8"); print(f"✅ {cam}")


if __name__ == "__main__":
    ver = "--ver" in sys.argv
    for c, b in BLOCOS.items():
        aplica(c, b, ver)
