#!/usr/bin/env python3
"""🧲 Ganchos para o resultado do Google — pedido dele 13/12 (captura HA-0090, lista «Aparecem na 1.ª página mas quase
ninguém entra»): «coloca algo mais chamativo para as pessoas clicarem».

Título e descrição estão travados pela guarda-google.py (mexidos há < 28 dias, 18 títulos esta semana). Por isso isto mexe
SÓ no corpo: um cartão logo antes do 1.º <h2> com
  • uma frase-gancho com a pesquisa exata (o Google costuma ir buscar o texto do resultado ao corpo quando a descrição
    não responde à pesquisa);
  • um índice «Nesta página» com saltos (#id) para cada H2 — o Google pode mostrar «Ir para …» por baixo do resultado.
Não toca em <title>, <h1> nem description. Idempotente (marcas <!--gancho-->…<!--/gancho-->): pode correr-se de novo,
e os geradores (gerar-anjos.py, etc.) devem chamá-lo no fim se reescreverem estas páginas.

Uso:  python3 ganchos-snippet.py            (aplica a todas)
      python3 ganchos-snippet.py --ver      (só mostra o que faria)
"""
import html, re, sys, unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent

# página → frase-gancho (HTML). Só factos que já estão na página.
GANCHOS = {
    "astrologia-sistemica": "🌳 <b>Astrologia sistêmica (sistémica)</b>: o que o seu mapa astral mostra sobre a sua família, os padrões que se repetem de geração em geração e os limites que convém conhecer antes de marcar uma sessão.",
    "sonho/sonhar-com-unhas": "💅 <b>Sonhou com unhas?</b> Não é mau sinal. Unhas a cair, partidas, roídas, compridas ou pintadas: cada sonho tem um sentido diferente, e o seu está aqui.",
    "horoscopo-2027-balanca": "♎ <b>Balança 2027</b>: o ano dos compromissos a sério. Saturno põe o amor à prova, Júpiter traz amigos e projectos até Julho, e o eclipse de 2 de Agosto pode mudar uma amizade.",
    "anjo/yeiazel": "🕊️ <b>Anjo Yeiazel</b>, o anjo do consolo (n.º 40 dos 72 Nomes): a oração para os dias tristes, as datas em Balança e um gesto simples para hoje.",
    "anjo/haamiah": "🙏 <b>Oração ao anjo Haamiah</b> (n.º 38 dos 72 Nomes): a oração diária, curta e fácil de rezar todos os dias, e as datas dele em 2027.",
    "anjo/lecabel": "✨ <b>Anjo Lecabel</b>, o anjo do talento (n.º 31 dos 72 Nomes): a oração para reconhecer e usar bem os seus dons, as datas em Virgem e o salmo.",
    "anjo/nemamiah": "🛡️ <b>Anjo Nemamiah</b>, o anjo do discernimento (n.º 57 dos 72 Nomes): a oração para não se deixar enganar e as datas de 1 a 5 de Janeiro.",
    "anjo/daniel": "🗣️ <b>Oração ao anjo Daniel</b> (n.º 50 dos 72 Nomes): para dizer o que sente sem ferir. Não é o profeta: veja quem é, as datas em Sagitário e a oração.",
    "anjo/hahahel": "🌟 <b>Anjo Hahahel</b>, o anjo da missão (n.º 41 dos 72 Nomes): a oração para descobrir para que veio, as datas em Balança e um gesto para hoje.",
    "escorpiao-no-tarot": "🦂 <b>O arcano de Escorpião</b> é A Morte, o arcano XIII. Calma: quase nunca fala de morte física. Veja porque é a carta do signo e a lição que traz.",
    "arcano-18-a-lua": "🌙 <b>A Lua, arcano 18 do Tarot</b>: «nem tudo é o que parece». É a carta das dúvidas, dos medos e da intuição. Veja o que quer dizer em pé, ao contrário, no amor, no trabalho e numa pergunta de sim ou não.",
    "arcano-19-o-sol": "☀️ <b>O Sol, arcano 19 do Tarot</b>: a carta mais luminosa do baralho, a da alegria e das coisas às claras. Veja o que significa em pé, ao contrário, no amor, no trabalho, no dinheiro e numa pergunta de sim ou não.",
    "arcano-04-o-imperador": "👑 <b>O Imperador, arcano 4 do Tarot</b>: a carta de quem põe ordem, assume e constrói para durar. Veja o que significa em pé, ao contrário, no amor, no trabalho, no dinheiro e numa pergunta de sim ou não.",
    "arcano-09-o-eremita": "🏮 <b>O Eremita, arcano 9 do Tarot</b>: a carta de quem se afasta do barulho para conseguir pensar. Veja o que significa em pé, ao contrário, no amor, no trabalho, no dinheiro e numa pergunta de sim ou não.",
    "arcano-20-o-julgamento": "🎺 <b>O Julgamento, arcano 20 do Tarot</b>: a carta do chamado, do balanço e do perdão. Veja o que significa em pé, ao contrário, no amor, no trabalho, no dinheiro e numa pergunta de sim ou não.",
    "ano-pessoal-4-2027":"🧱 <b>Ano pessoal 4 em 2027</b>: o ano das bases sólidas. O que esperar no amor, no dinheiro e na saúde, e porque cada esforço conta a dobrar.",
    "ano-pessoal-5-2027": "🧳 <b>Ano pessoal 5 em 2027</b>: o ano da mudança. Viagens, novidades e portas que se abrem de repente; veja o que esperar mês a mês.",
    "ano-pessoal-6-2027": "💞 <b>Ano pessoal 6 em 2027</b>: o ano do amor e da família. Bom para casar, reconciliar ou mudar de casa; veja o que esperar e o desafio do ano.",
    "horoscopo-de-amanha": "🌙 <b>Horóscopo de amanhã</b> para os 12 signos, feito com o céu real de amanhã: a Lua, os aspetos dos planetas, o melhor momento do dia e uma dica. Escolha o seu signo e prepare o dia antes de ele começar.",
    "ano-pessoal-9-2027": "🍂 <b>Ano pessoal 9 em 2027</b>: o ano dos fechos. O que deixar ir, o que concluir e como preparar o recomeço de 2028.",
    "arcano-05-o-hierofante": "🃏 <b>O Hierofante</b>, o arcano V do Tarot: a carta de aprender com quem sabe, da fé e dos compromissos formais (casamento, contrato, curso). Veja o que significa em pé, invertido e nas perguntas que mais nos fazem.",
    "arcano-10-a-roda-da-fortuna": "🎡 <b>A Roda da Fortuna</b>, o arcano X do Tarot: a carta do que muda sem pedir licença, uma oportunidade ou uma notícia que reorganiza o ano. Veja o que significa em pé e invertida.",
    "compatibilidade-carneiro-e-caranguejo": "♈♋ <b>Carneiro e Caranguejo no amor</b> (Áries e Câncer): afinidade 2 em 5. Fogo direto e água sensível dão uma combinação exigente, mas, quando os dois se entendem, a relação fica protetora e calorosa.",
    "compatibilidade-caranguejo-e-capricornio": "♋♑ <b>Caranguejo e Capricórnio combinam?</b> (Câncer e Capricórnio) Afinidade 4 em 5: são opostos no zodíaco e formam o eixo clássico da família e da responsabilidade.",
    "arcano-02-a-sacerdotisa": "🌙 <b>A Sacerdotisa</b>, também chamada A Papisa, é o arcano 2 do Tarot: a carta da intuição e do que ainda não foi dito. Veja o que significa em pé, ao contrário, no amor e no trabalho.",
    "arcano-06-os-enamorados": "💞 <b>Os Enamorados</b>, ou <b>Os Amantes no Tarot</b>, são o arcano 6: a carta do amor e das escolhas. Veja o que significa em pé, ao contrário, no amor, no trabalho e numa pergunta de sim ou não.",
    "arcano-11-a-justica": "⚖️ <b>A Justiça no Tarot</b>: saiu-lhe esta carta? Veja o que diz em pé e ao contrário, no amor, no trabalho, no dinheiro e numa pergunta de sim ou não.",
    "arcano-14-a-temperanca": "🕊️ <b>A Temperança no Tarot</b> (arcano 14): a carta da calma e da medida certa. Veja o que significa em pé, ao contrário, no amor, no trabalho, no dinheiro e numa pergunta de sim ou não.",
    "parabola-a-galinha-depenada":"🐔 <b>A galinha depenada</b>, também conhecida como a galinha despenada: a parábola atribuída a Estaline sobre quem aceita migalhas de quem lhe tirou a dignidade, e a lição para a sua vida.",
    "horoscopo-2027-carneiro": "♈ <b>Carneiro 2027</b>: as previsões do ano para o signo de Carneiro (Áries). Saturno passa o ano inteiro no seu signo e Júpiter abre-lhe o coração até ao fim de Julho. Veja o amor, o dinheiro, o trabalho e as datas que contam.",
    "anjo/aniel": "🔁 <b>Anjo Aniel</b>, o anjo de quem quer sair dos padrões que se repetem (n.º 37 dos 72 Nomes): quem é, a oração curta, o Salmo 80 e as datas, de 23 a 27 de setembro.",
    "anjo/omael": "🌱 <b>Anjo Omael</b>, o anjo da fertilidade (n.º 30 dos 72 Nomes): quem é, a oração e as datas em Leão, de 18 a 22 de Agosto em 2027.",
    "decanatos-leao": "♌ <b>Decanatos de Leão</b>: o signo divide-se em três partes de dez graus, cada uma com o seu regente. Veja em que decanato nasceu (1.º, 2.º ou 3.º) e o que muda em si.",
    "astrologia-sideral": "✨ <b>Horóscopo sideral</b> e astrologia sideral: o zodíaco das estrelas, a cerca de 24 graus do tropical. Veja a diferença e porque o seu signo sideral costuma ser o anterior.",
    "como-ler-a-mao": "✋ <b>Como ler a mão</b> em seis passos: escolher a mão, a forma, os dedos, os montes e as linhas. Comece pelo conjunto e não pela linha da vida.",
    "casa-8": "🔮 <b>Casa 8 na astrologia</b>: a casa da intimidade, do dinheiro partilhado, das heranças e da transformação. Veja o significado, os planetas nesta casa e o signo natural.",
    "lenda-justica-de-fafe": "⚖️ <b>A Justiça de Fafe</b>: de onde vem a expressão «isto resolve-se à Justiça de Fafe», a lenda do século XIX e o que nos ensina.",
    "mapa-astral": "🌌 <b>Faça o seu mapa astral gratuito</b>: o Sol, a Lua e o Ascendente calculados ao minuto do seu nascimento. Preencha os dados e veja o seu céu.",
    "linha-da-vida": "✋ <b>Linha da vida</b>: o comprimento não diz quanto tempo vai viver. Veja o que significa curta, quebrada ou dupla, e como se lê na quiromancia.",
}

CSS = ("margin:1.2rem auto;max-width:44rem;padding:1rem 1.2rem;border:2px solid #f2c96b;border-radius:16px;"
       "background:linear-gradient(135deg,rgba(242,201,107,.16),rgba(58,34,87,.35));box-shadow:0 0 18px rgba(242,201,107,.25)")


def slug(t):
    t = unicodedata.normalize("NFKD", html.unescape(t)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:60] or "sec"


def aplica(cam, frase, ver=False):
    f = RAIZ / f"{cam}.html"
    if not f.exists():
        f = RAIZ / cam / "index.html"
    s = f.read_text(encoding="utf-8")
    s = re.sub(r"<!--gancho-->.*?<!--/gancho-->\n?", "", s, flags=re.S)
    corpo_i = s.find("<body")
    usados, itens = set(), []

    def h2(m):
        attrs, txt = m.group(1) or "", m.group(2)
        limpo = html.unescape(re.sub(r"<[^>]+>", "", txt)).strip()
        if not limpo:
            return m.group(0)
        idm = re.search(r'\bid="([^"]+)"', attrs)
        if idm:
            i = idm.group(1)
        else:
            i = base = slug(limpo); n = 2
            while i in usados or f'id="{i}"' in s:
                i = f"{base}-{n}"; n += 1
            attrs = f' id="{i}"' + attrs
        usados.add(i); itens.append((i, limpo))
        return f"<h2{attrs}>{txt}</h2>"

    cabeca, corpo = s[:corpo_i], s[corpo_i:]
    corpo = re.sub(r"<h2(\s[^>]*)?>(.*?)</h2>", h2, corpo, flags=re.S)
    i1 = corpo.find("<h2")
    if i1 < 0:
        print(f"⚠️ {cam}: sem <h2>, não pus o gancho"); return False
    # não inserir dentro de uma linha que tenha <h1 (a guarda contaria como cabeçalho mexido)
    linha_ini = corpo.rfind("\n", 0, i1) + 1
    if "<h1" in corpo[linha_ini:i1]:
        print(f"⚠️ {cam}: o 1.º <h2> está na linha do <h1>; não mexo"); return False
    lis = "".join(f'<li><a href="#{i}" style="color:#f2c96b">{html.escape(t)}</a></li>' for i, t in itens[:8])
    bloco = (f'<!--gancho--><aside class="gancho-google" style="{CSS}">'
             f'<p style="margin:0 0 .6rem;font-size:1.12rem;line-height:1.5">{frase}</p>'
             f'<p style="margin:.2rem 0;font-size:.85rem;letter-spacing:.08em;text-transform:uppercase;opacity:.8">📖 Nesta página</p>'
             f'<ul style="margin:.2rem 0 0;padding-left:1.2rem;columns:2 14rem;font-size:.95rem">{lis}</ul>'
             f'</aside><!--/gancho-->\n')
    novo = cabeca + corpo[:linha_ini] + bloco + corpo[linha_ini:]
    if ver:
        print(f"— {cam}: {len(itens)} secções → {[t for _, t in itens[:8]]}")
    else:
        f.write_text(novo, encoding="utf-8"); print(f"✅ {cam}: gancho + {min(len(itens), 8)} saltos")
    return True


if __name__ == "__main__":
    ver = "--ver" in sys.argv
    for c, fr in GANCHOS.items():
        aplica(c, fr, ver)
