#!/usr/bin/env python3
"""signos-listas.py — 13/12/2026, pedido dele («faz já as ideias da Banda B nas páginas dos signos»):
três listas em cada /signo/<nome>: «5 motivos para amar um <signo>», «Qualidades de <signo> (o lado positivo)» e
«Defeitos de <signo> (o lado negativo)». São as pesquisas que as pessoas fazem («qualidades de leão», «defeitos de leão»…)
e listas que o Google gosta de mostrar.
Entra depois de «O desafio de <signo>», entre <!-- signo-listas:inicio --> e <!-- signo-listas:fim -->; correr outra vez só troca
esse bloco (nunca mexe no resto da página). O gerar-signos.py chama este guião no fim, para o bloco não se perder.
   python3 signos-listas.py
"""
import html, os, re
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
E = lambda x: html.escape(x, quote=False)
NOME = {"carneiro": "Carneiro", "touro": "Touro", "gemeos": "Gémeos", "caranguejo": "Caranguejo", "leao": "Leão", "virgem": "Virgem",
        "balanca": "Balança", "escorpiao": "Escorpião", "sagitario": "Sagitário", "capricornio": "Capricórnio", "aquario": "Aquário", "peixes": "Peixes"}
L = {
 "carneiro": (
  ["Vai à frente quando é preciso coragem, e leva quem ama pela mão.", "Diz o que sente na cara, sem jogos nem meias palavras.",
   "Tem uma energia que acorda qualquer dia parado.", "Defende quem ama como se fosse ele próprio.", "Zanga-se depressa, mas esquece ainda mais depressa."],
  [("Corajoso", "atira-se ao que os outros adiam"), ("Direto", "não guarda segundas intenções"), ("Entusiasta", "contagia quem está à volta"),
   ("Pioneiro", "gosta de começar o que ainda ninguém fez"), ("Leal", "quando escolhe alguém, escolhe a sério")],
  [("Impaciente", "quer tudo para ontem"), ("Impulsivo", "age antes de pensar"), ("Competitivo", "às vezes transforma tudo numa corrida"),
   ("Teimoso", "custa-lhe recuar numa discussão"), ("Pavio curto", "explode por pouco, embora passe depressa")]),
 "touro": (
  ["É fiel e constante: o que promete, cumpre.", "Faz do dia a dia um conforto, com boa comida, carinho e calma.",
   "Não desiste da relação à primeira dificuldade.", "É paciente e sabe esperar pelo momento certo.", "Mostra o amor com gestos, presença e cuidado."],
  [("Fiel", "a lealdade é sagrada para ele"), ("Paciente", "não se precipita"), ("Prático", "resolve com os pés no chão"),
   ("Sensual", "aprecia o toque, o sabor e a beleza"), ("Persistente", "acaba o que começa")],
  [("Teimoso", "quando decide, ninguém o tira dali"), ("Possessivo", "custa-lhe partilhar o que considera seu"), ("Resistente à mudança", "prefere o conhecido"),
   ("Preguiçoso às vezes", "gosta demasiado do sofá"), ("Rancoroso", "demora a esquecer uma ofensa")]),
 "gemeos": (
  ["Nunca há conversa aborrecida ao lado de um Gémeos.", "Faz rir mesmo nos dias maus.", "Tem curiosidade por tudo, e também por si.",
   "Adapta-se a planos novos sem drama.", "Mantém a relação jovem, leve e cheia de ideias."],
  [("Comunicativo", "fala, escreve e liga as pessoas"), ("Curioso", "quer saber o porquê de tudo"), ("Versátil", "faz várias coisas ao mesmo tempo"),
   ("Divertido", "tem sempre uma piada pronta"), ("Rápido", "pensa e responde num instante")],
  [("Disperso", "começa muito e acaba pouco"), ("Indeciso", "muda de ideias a meio"), ("Inconstante", "o humor varia de hora para hora"),
   ("Superficial às vezes", "foge às conversas pesadas"), ("Nervoso", "a cabeça não pára")]),
 "caranguejo": (
  ["Cuida de quem ama como ninguém.", "Lembra-se de todos os pormenores e datas importantes.", "Faz de qualquer casa um lar.",
   "Sente o que o outro sente antes de ele dizer.", "É fiel à família e às pessoas que escolhe."],
  [("Protetor", "defende os seus com unhas e dentes"), ("Sensível", "percebe o que não é dito"), ("Carinhoso", "mostra o amor com cuidados"),
   ("Intuitivo", "pressente as coisas"), ("Leal", "não abandona quem precisa dele")],
  [("Melindroso", "magoa-se com facilidade"), ("Fechado", "recolhe-se na concha quando sofre"), ("Mudanças de humor", "acompanha as fases da Lua"),
   ("Apegado ao passado", "custa-lhe deixar ir"), ("Ciumento", "tem medo de perder quem ama")]),
 "leao": (
  ["É generoso e gosta de mimar quem ama.", "Faz o outro sentir-se especial, como se fosse a única pessoa da sala.", "Traz alegria, calor e confiança a qualquer dia.",
   "É leal e defende a relação em público.", "Tem um coração enorme por baixo do orgulho."],
  [("Generoso", "dá sem fazer contas"), ("Confiante", "acredita em si e nos outros"), ("Carismático", "atrai os olhares sem esforço"),
   ("Criativo", "tem talento para brilhar"), ("Leal", "não deixa cair os seus")],
  [("Orgulhoso", "custa-lhe admitir um erro"), ("Vaidoso", "gosta de elogios, talvez demais"), ("Dominador", "quer ser o centro das decisões"),
   ("Dramático", "faz de uma pequena falha uma tragédia"), ("Precisa de atenção", "a indiferença fere-o")]),
 "virgem": (
  ["Resolve os problemas antes de os outros darem por eles.", "Mostra o amor com atos: está lá quando é preciso.", "Repara nos pequenos pormenores de quem ama.",
   "É honesto e não promete o que não pode cumprir.", "Ajuda o outro a ser a melhor versão de si."],
  [("Organizado", "tudo tem um lugar e uma hora"), ("Prestável", "gosta de ser útil"), ("Analítico", "vê o que os outros não veem"),
   ("Trabalhador", "não foge ao esforço"), ("Discreto", "não precisa de palco")],
  [("Perfeccionista", "nada está bom o suficiente"), ("Crítico", "aponta defeitos, em si e nos outros"), ("Ansioso", "preocupa-se com tudo"),
   ("Rígido", "custa-lhe improvisar"), ("Desconfiado", "demora a entregar-se")]),
 "balanca": (
  ["Trata quem ama com delicadeza e bom gosto.", "Procura sempre a paz e o equilíbrio na relação.", "É romântico e gosta de partilhar a vida a dois.",
   "Ouve os dois lados antes de julgar.", "Torna os momentos simples bonitos."],
  [("Diplomático", "acalma as discussões"), ("Justo", "não suporta injustiças"), ("Charmoso", "conquista com elegância"),
   ("Sociável", "faz amigos com facilidade"), ("Romântico", "acredita no amor a dois")],
  [("Indeciso", "pesa tudo e demora a escolher"), ("Quer agradar a todos", "esquece-se de si"), ("Foge ao conflito", "adia as conversas difíceis"),
   ("Dependente", "custa-lhe estar sozinho"), ("Superficial às vezes", "dá muito valor às aparências")]),
 "escorpiao": (
  ["Ama com uma intensidade que não se esquece.", "É fiel até ao fim quando confia.", "Vê a alma do outro, não só a superfície.",
   "Protege a relação de tudo e de todos.", "Nunca é morno: com ele tudo é verdadeiro."],
  [("Intenso", "entrega-se por inteiro"), ("Leal", "a confiança dele vale ouro"), ("Determinado", "não larga um objetivo"),
   ("Perspicaz", "percebe as intenções dos outros"), ("Corajoso", "enfrenta o lado escuro da vida")],
  [("Ciumento", "tem medo de ser traído"), ("Controlador", "quer saber tudo"), ("Rancoroso", "não esquece uma traição"),
   ("Desconfiado", "testa antes de confiar"), ("Reservado", "guarda segredos, até de quem ama")]),
 "sagitario": (
  ["Transforma qualquer dia numa aventura.", "É otimista e dá esperança nos dias difíceis.", "Fala com franqueza: com ele sabe sempre onde está.",
   "Abre horizontes, ideias e viagens a quem ama.", "Ri-se da vida e ensina o outro a rir também."],
  [("Otimista", "vê sempre o lado bom"), ("Aventureiro", "adora o que é novo"), ("Honesto", "diz o que pensa"),
   ("Generoso", "partilha o que tem"), ("Livre", "dá espaço e pede espaço")],
  [("Inconstante", "muda de rumo com facilidade"), ("Franco demais", "diz a verdade sem filtro"), ("Medo de compromisso", "foge do que prende"),
   ("Impaciente", "aborrece-se com a rotina"), ("Exagerado", "promete mais do que pode cumprir")]),
 "capricornio": (
  ["Constrói uma relação para durar.", "Cumpre o que promete, sempre.", "Dá segurança: com ele há um plano.",
   "Por trás do ar sério tem um humor seco que surpreende.", "Fica mais carinhoso com o tempo, como o bom vinho."],
  [("Responsável", "não falha um compromisso"), ("Ambicioso", "sabe onde quer chegar"), ("Paciente", "constrói passo a passo"),
   ("Prático", "resolve sem dramas"), ("Fiel", "escolhe para a vida")],
  [("Frio por fora", "custa-lhe mostrar o que sente"), ("Viciado no trabalho", "o trabalho vem antes de tudo"), ("Pessimista", "espera sempre o pior"),
   ("Rígido", "gosta das regras à sua maneira"), ("Desconfiado", "abre o coração devagar")]),
 "aquario": (
  ["É amigo antes de ser amante, e isso dura.", "Respeita a liberdade e a individualidade do outro.", "Tem ideias que ninguém tem.",
   "Não julga: aceita as pessoas como são.", "Torna a vida a dois diferente de tudo o que é habitual."],
  [("Original", "pensa fora da caixa"), ("Humanitário", "quer um mundo melhor"), ("Independente", "não precisa de aprovação"),
   ("Leal aos amigos", "a amizade é sagrada"), ("Inteligente", "vê longe")],
  [("Distante", "parece desligado das emoções"), ("Teimoso", "não muda de opinião"), ("Imprevisível", "ninguém sabe o que vem a seguir"),
   ("Rebelde", "contraria só por contrariar"), ("Frio no amor", "foge das demonstrações")]),
 "peixes": (
  ["Ama sem condições e sem medida.", "Percebe o que o outro sente antes de ele o dizer.", "Tem uma imaginação que torna tudo mágico.",
   "Perdoa e dá sempre uma segunda oportunidade.", "Cuida da alma de quem ama, não só do corpo."],
  [("Compassivo", "sente a dor dos outros"), ("Intuitivo", "tem um sexto sentido apurado"), ("Romântico", "vive o amor como um sonho"),
   ("Criativo", "tem alma de artista"), ("Generoso", "dá sem esperar nada")],
  [("Ingénuo", "acredita em toda a gente"), ("Foge à realidade", "refugia-se no sonho"), ("Sem limites", "dá demais e esgota-se"),
   ("Indeciso", "deixa-se levar pela corrente"), ("Vitimiza-se", "às vezes sente que tudo lhe acontece")]),
}

EST = ("<style>.sl-dois{display:grid;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr));gap:1rem;margin-top:.6rem}"
       ".sl-dois>div{padding:.9rem 1.1rem;border-radius:1rem;border:1px solid rgba(242,201,107,.45);background:rgba(255,255,255,.03)}"
       ".sl-dois h3{margin:.1rem 0 .4rem}.sl-l{margin:.4rem 0 0 1.2rem;padding:0}.sl-l li{margin:.35rem 0}</style>")

def bloco(slug):
    n = NOME[slug]; mot, pos, neg = L[slug]
    li = lambda xs: "".join(f"<li><b>{E(a)}</b>: {E(b)}.</li>" for a, b in xs)
    return (f"<!-- signo-listas:inicio -->{EST}\n"
            f"    <h2>5 motivos para amar um {E(n)}</h2><ol class=\"sl-l\">{''.join(f'<li>{E(m)}</li>' for m in mot)}</ol>\n"
            f"    <h2>Qualidades e defeitos de {E(n)}</h2><div class=\"sl-dois\">"
            f"<div><h3>✨ Qualidades de {E(n)} (o lado positivo)</h3><ul class=\"sl-l\">{li(pos)}</ul></div>"
            f"<div><h3>🌑 Defeitos de {E(n)} (o lado negativo)</h3><ul class=\"sl-l\">{li(neg)}</ul></div></div>\n"
            f"    <p>Cada pessoa é mais do que o seu signo solar: o <a href=\"/ascendente\">Ascendente</a>, a Lua e o <a href=\"/mapa-astral\">mapa astral</a> completo mudam muito este retrato.</p>\n"
            f"    <!-- signo-listas:fim -->")

for slug in NOME:
    f = f"signo/{slug}.html"; t = open(f, encoding="utf-8").read()
    if "<!-- signo-listas:inicio -->" in t:
        t2 = re.sub(r"<!-- signo-listas:inicio -->.*?<!-- signo-listas:fim -->", lambda _: bloco(slug), t, count=1, flags=re.S)
    else:
        m = re.search(rf"(<h2>O desafio de {re.escape(NOME[slug])}</h2><p>.*?</p>\n)", t, re.S)
        if not m: print(f"{f}: não encontrei «O desafio de», fica como está"); continue
        t2 = t[:m.end()] + "    " + bloco(slug) + "\n" + t[m.end():]
    if t2 != t: open(f, "w", encoding="utf-8").write(t2); print(f"{f}: listas postas")
