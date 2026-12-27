#!/usr/bin/env python3
"""Acrescenta às páginas /ano-pessoal-N-2027 a tabela «em que dias se nasce no Ano Pessoal N» e o texto dos meses (ronda SEO 27/12/2026).
Mexe só no bloco entre <!-- ap-datas:inicio --> e <!-- ap-datas:fim -->; pode correr-se outra vez sem repetir.
Correr DEPOIS do ano-pessoal-2027-gerar.py, se este alguma vez voltar a correr. Uso: python3 ano-pessoal-2027-datas.py"""
import re, os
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
    <p>O seu dia não está aqui? Faça a conta na <a class="li-gt" href="/numerologia-2027">calculadora do Ano Pessoal 2027</a>.</p>{extra}
  </section><!-- ap-datas:fim -->
  """
if __name__ == "__main__":
    for n in TEXTO:
        f = f"ano-pessoal-{n}-2027.html"; h = open(f, encoding="utf-8").read()
        h = re.sub(r"<!-- ap-datas:inicio -->.*?<!-- ap-datas:fim -->\n  ", "", h, flags=re.S)
        m = re.search(r'<section class="cartao texto"[^>]*>\s*<h2[^>]*>Os seus meses em 2027', h); assert m, f
        h = h[:m.start()] + bloco(n) + h[m.start():]
        if f'href="#datas-ano-pessoal-{n}"' not in h:   # entra também no índice «Nesta página»
            h = h.replace('<li><a href="#os-seus-meses-em-2027"', f'<li><a href="#datas-ano-pessoal-{n}" style="color:#f2c96b">Em que dias nasceu quem está no Ano Pessoal {n}</a></li><li><a href="#os-seus-meses-em-2027"', 1)
        h, k = re.subn(r'"dateModified": "[^"]*"', '"dateModified": "2026-12-27"', h, count=1); assert k == 1, f
        open(f, "w", encoding="utf-8").write(h); print(f)
