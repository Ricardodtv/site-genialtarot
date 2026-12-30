#!/usr/bin/env python3
"""Acrescenta às páginas /ano-pessoal-N-2027 a tabela «em que dias se nasce no Ano Pessoal N» e o texto dos meses (ronda SEO 27/12/2026).
Mexe só no bloco entre <!-- ap-datas:inicio --> e <!-- ap-datas:fim -->; pode correr-se outra vez sem repetir.
Correr DEPOIS do ano-pessoal-2027-gerar.py, se este alguma vez voltar a correr. Uso: python3 ano-pessoal-2027-datas.py [números]
30/12/2026: entraram o 6, o 7 e o 9; com números (ex.: 6 7 9) mexe só nessas páginas. A ligação à calculadora vai sem class="li-gt" (senão o ligacoes-internas.py tira-a)."""
import re, os, sys, datetime
os.chdir(os.path.dirname(os.path.abspath(__file__)))
MESES = ["Janeiro","Fevereiro","Março","Abril","Maio","Junho","Julho","Agosto","Setembro","Outubro","Novembro","Dezembro"]
DIAS = [31,29,31,30,31,30,31,31,30,31,30,31]
def reduz(n):
    while n > 9: n = sum(map(int, str(n)))
    return n
def lista(v): v = list(map(str, v)); return ", ".join(v[:-1]) + " e " + v[-1]
TEXTO = {
4: ("Do Ano Pessoal 3 para o 4: o que muda em 2027",
    ["Quem entra no 4 em 2027 vem de um Ano Pessoal 3 em 2026, um ano mais leve, de conversas, ideias e convívio. O 4 pega nessas ideias e pergunta quais têm pernas para andar. Por isso é natural sentir o ritmo mudar: menos novidade, mais método. Em 2028 chega o 5, o ano da mudança, e o que ficar bem assente em 2027 é o que lhe vai permitir mexer-se à vontade.",
     "Os meses ajudam a repartir o esforço. <b>Abril</b> vibra no 8 e é bom para tratar de dinheiro e de contratos. <b>Maio</b>, no 9, serve para acabar o que está a meio. <b>Junho</b>, no 1, é a melhor altura para arrancar com um projecto. <b>Setembro</b> repete o 4 e concentra o trabalho do ano, por isso convém chegar lá com a agenda folgada. <b>Março</b> e <b>Dezembro</b>, no 7, pedem uma pausa para pensar."]),
5: None,
6: ("Do Ano Pessoal 5 para o 6: o que muda em 2027",
    ["Quem entra no 6 em 2027 vem de um Ano Pessoal 5 em 2026, um ano de mexidas, viagens e planos trocados à última hora. O 6 abranda e traz a atenção de volta para casa: depois de tanta novidade, apetece saber com quem se conta. Em 2028 chega o 7, mais recolhido, por isso as conversas de família e as decisões a dois têm em 2027 o seu melhor tempo.",
     "Os meses ajudam a escolher o momento. <b>Abril</b> vibra no 1 e é bom para dar o primeiro passo, como procurar casa ou marcar uma data. <b>Maio</b>, no 2, favorece as conversas a dois e as pazes. <b>Julho</b>, no 4, serve para obras, papéis e orçamento da casa. <b>Setembro</b> repete o 6 e é o auge do ano. <b>Março</b> e <b>Dezembro</b>, no 9, pedem que se arrume o que ficou por resolver na família."]),
7: ("Do Ano Pessoal 6 para o 7: o que muda em 2027",
    ["Quem entra no 7 em 2027 vem de um Ano Pessoal 6 em 2026, um ano virado para a casa, para a família e para as responsabilidades com os outros. O 7 devolve-lhe tempo para si. Pode estranhar a vontade de estar mais calado(a) ou de recusar convites, e quem vive consigo também: vale a pena explicar-lhes porquê. Em 2028 chega o 8, o ano da colheita, e é aí que se vê o que estudou e preparou em 2027.",
     "Os meses ajudam a repartir o ano. <b>Janeiro</b> e <b>Outubro</b> vibram no 8 e são os melhores para tratar de dinheiro e de trabalho. <b>Março</b> e <b>Dezembro</b>, no 1, servem para começar um curso ou um hábito novo. <b>Junho</b>, no 4, pede método e horários. <b>Julho</b>, no 5, é a altura de mudar de ares. <b>Setembro</b> repete o 7 e é o mês mais recolhido: deixe nele alguns dias sem compromissos."]),
9: ("Do Ano Pessoal 8 para o 9: o que muda em 2027",
    ["Quem entra no 9 em 2027 vem de um Ano Pessoal 8 em 2026, um ano de trabalho, de dinheiro e de resultados. O 9 pergunta o que fica disso tudo: o que vale a pena levar para o ciclo seguinte e o que já pode ser entregue ou terminado. Em 2028 volta o 1 e começa outro ciclo de nove anos, por isso 2027 é a altura de chegar lá com a casa arrumada.",
     "Os meses ajudam a fechar por partes. <b>Fevereiro</b> e <b>Novembro</b> vibram no 2 e são bons para conversas de paz. <b>Abril</b>, no 4, serve para papéis, contas e arrumações. <b>Agosto</b>, no 8, é o melhor mês para resolver dívidas e assuntos de dinheiro. <b>Setembro</b> repete o 9 e concentra as despedidas do ano. <b>Outubro</b>, no 1, já deixa ver o que vem aí: aponte as ideias e guarde o arranque para 2028."]),
8: ("Do Ano Pessoal 7 para o 8: o que muda em 2027",
    ["Quem entra no 8 em 2027 vem de um Ano Pessoal 7 em 2026, um ano mais recolhido, de estudo e de perguntas. O 8 traz o movimento contrário: sair para fora, mostrar o que sabe e pôr um valor no que faz. Em 2028 chega o 9, o ano dos fechos, por isso 2027 é o tempo de concretizar, e não de deixar para depois.",
     "Os meses ajudam a escolher o momento. <b>Fevereiro</b> e <b>Novembro</b> vibram no 1 e são bons para lançar propostas. <b>Março</b> e <b>Dezembro</b>, no 2, favorecem acordos e parcerias. <b>Maio</b>, no 4, pede contas em ordem. <b>Julho</b>, no 6, chama pela casa e pela família. <b>Setembro</b> repete o 8 e é o auge do ano: guarde para essa altura a conversa ou a negociação mais importante."]),
}
def bloco(n):
    cx = ""
    for i, nome in enumerate(MESES):
        ds = [d for d in range(1, DIAS[i] + 1) if reduz(d + i + 1 + 2027) == n]
        cx += f"<div><b>{nome}</b>{lista(ds)}</div>"
    somas = [s for s in range(2, 44) if reduz(s + 2027) == n]
    t = TEXTO[n]
    extra = f'\n    <h2>{t[0]}</h2>' + "".join(f"<p>{p}</p>" for p in t[1]) if t else ""
    return f"""<!-- ap-datas:inicio --><section class="cartao texto" id="datas-ano-pessoal-{n}">
    <h2>Em que dias nasceu quem está no Ano Pessoal {n} em 2027</h2>
    <p>Procure o mês em que nasceu. Se o seu dia estiver na lista, 2027 é para você um Ano Pessoal {n}, seja qual for o ano do seu nascimento. São as datas em que o dia somado ao mês dá {lista(somas).replace(" e ", " ou ")}.</p>
    <div class="perfil meses">{cx}</div>
    <p>O seu dia não está aqui? Faça a conta na <a href="/numerologia-2027">calculadora do Ano Pessoal 2027</a>.</p>{extra}
  </section><!-- ap-datas:fim -->
  """
if __name__ == "__main__":
    for n in ([int(a) for a in sys.argv[1:]] or TEXTO):
        f = f"ano-pessoal-{n}-2027.html"; h = open(f, encoding="utf-8").read()
        h = re.sub(r"<!-- ap-datas:inicio -->.*?<!-- ap-datas:fim -->\n  ", "", h, flags=re.S)
        m = re.search(r'<section class="cartao texto"[^>]*>\s*<h2[^>]*>Os seus meses em 2027', h); assert m, f
        h = h[:m.start()] + bloco(n) + h[m.start():]
        if f'href="#datas-ano-pessoal-{n}"' not in h:   # entra também no índice «Nesta página»
            h = h.replace('<li><a href="#os-seus-meses-em-2027"', f'<li><a href="#datas-ano-pessoal-{n}" style="color:#f2c96b">Em que dias nasceu quem está no Ano Pessoal {n}</a></li><li><a href="#os-seus-meses-em-2027"', 1)
        h, k = re.subn(r'"dateModified": "[^"]*"', f'"dateModified": "{datetime.date.today()}"', h, count=1); assert k == 1, f
        open(f, "w", encoding="utf-8").write(h); print(f)
