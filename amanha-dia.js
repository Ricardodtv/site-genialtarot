/* 20/12/2026 (O-949): os textos e as contas do resumo, do céu explicado, dos destaques e das áreas (amor, trabalho, dinheiro)
   de /horoscopo-de-amanha. Feito à mão; os dados vêm do horoscopo-dia/AAAA-MM-DD.json. Não mexe em nada fora dessa página. */
window.GT_AM = (function () {
  const PT = ["Carneiro","Touro","Gémeos","Caranguejo","Leão","Virgem","Balança","Escorpião","Sagitário","Capricórnio","Aquário","Peixes"];
  const BR = ["Áries","Touro","Gêmeos","Câncer","Leão","Virgem","Libra","Escorpião","Sagitário","Capricórnio","Aquário","Peixes"];
  const MESES = ["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"];
  const SEMANA = ["domingo","segunda-feira","terça-feira","quarta-feira","quinta-feira","sexta-feira","sábado"];
  // a Lua em cada signo: [a frase do resumo, a frase curta da lista]
  const LUA = [
    ["O dia tem pressa. Há vontade de começar coisas e pouca paciência para esperar pelos outros, por isso conte até dez antes de responder.", "Vontade de arrancar e pouca paciência."],
    ["O dia pede calma e coisas concretas: comer bem, arrumar contas, acabar o que está a meio. Quem tentar apressar alguém vai encontrar resistência.", "Calma, conforto e teimosia."],
    ["O dia é de conversa. Chegam mensagens e convites, e a cabeça salta de um assunto para outro, por isso escreva o que não pode esquecer.", "Muita conversa e curiosidade."],
    ["O dia puxa para casa e para a família. As pessoas ficam mais sensíveis, e uma palavra dita sem cuidado pode magoar mais do que o costume.", "Sensibilidade à flor da pele e vontade de estar em casa."],
    ["O dia pede calor e atenção. Um elogio sincero abre portas, e quem se sentir ignorado vai dar sinal disso.", "Alegria, orgulho e vontade de ser visto."],
    ["O dia é bom para pôr ordem em papéis, tarefas e hábitos. Veja os pormenores, mas não passe a tarde a corrigir os outros.", "Ordem, pormenores e espírito crítico."],
    ["O dia procura acordo. É boa altura para conversar a dois e para ser diplomata, embora as decisões possam demorar mais.", "Vontade de agradar e de fazer as pazes."],
    ["O dia é intenso. As emoções vêm de dentro e é difícil fingir, por isso escolha bem a quem conta o que sente.", "Emoções fundas e pouca conversa fiada."],
    ["O dia respira melhor. Apetece sair, rir e fazer planos, e o único perigo é prometer mais do que se consegue cumprir.", "Otimismo, franqueza e vontade de sair."],
    ["O dia é sério e prático. Rende para trabalho e responsabilidades, mas as pessoas mostram menos o que sentem.", "Sentido do dever e emoções guardadas."],
    ["O dia pede espaço e ideias diferentes. Os amigos contam mais do que a rotina, e ninguém gosta que lhe digam o que fazer.", "Independência, amigos e ideias novas."],
    ["O dia é sonhador. A intuição está afinada e a concentração nem por isso, por isso confirme horas e moradas.", "Intuição, saudade e cabeça nas nuvens."]
  ];
  const PAPEL = { "Sol": "a vontade", "Lua": "as emoções", "Mercúrio": "as palavras", "Vénus": "o afeto", "Marte": "a energia de agir", "Júpiter": "o otimismo",
    "Saturno": "o sentido do dever", "Úrano": "a vontade de mudar", "Neptuno": "a imaginação", "Plutão": "a intensidade" };
  const ASP = {
    "conjunção": ["juntam-se e sentem-se com mais força.", "Vai notar esse tema no dia, por isso dê-lhe atenção em vez de o adiar."],
    "sextil": ["ajudam-se, se der o primeiro passo.", "É uma ajuda discreta: peça, proponha, telefone."],
    "quadratura": ["puxam para lados diferentes.", "Pode haver algum atrito ou exagero, por isso deixe margem antes de dizer que sim."],
    "trígono": ["entendem-se sem esforço.", "As coisas correm com mais facilidade, e é boa altura para adiantar o que importa."],
    "oposição": ["pedem um meio-termo.", "Oiça o outro lado antes de fechar uma decisão."]
  };
  const ENTRA = { "Sol": "Começa o mês deste signo.", "Mercúrio": "Muda o tom das conversas, das mensagens e dos negócios.", "Vénus": "Muda a forma de gostar e de gastar.",
    "Marte": "Muda a maneira de agir e de discutir.", "Júpiter": "Começa uma fase nova de crescimento, que dura cerca de um ano.", "Saturno": "Começa um ciclo de mais de dois anos de trabalho sério.",
    "Úrano": "Começa um ciclo de vários anos de mudança.", "Neptuno": "Começa um ciclo de muitos anos para os sonhos e a fé.", "Plutão": "Começa um ciclo muito longo de transformação." };
  const ESTACAO = { 0: "É o equinócio: começa a primavera em Portugal e o outono no Brasil.", 3: "É o solstício: começa o verão em Portugal e o inverno no Brasil.",
    6: "É o equinócio: começa o outono em Portugal e a primavera no Brasil.", 9: "É o solstício: começa o inverno em Portugal e o verão no Brasil." };
  const FASE = { "Lua Nova": "Bom momento para começar e para pedir.", "Quarto Crescente": "O que começou pede uma decisão.", "Lua Cheia": "As emoções chegam ao ponto mais alto e vê-se melhor o que estava escondido.",
    "Quarto Minguante": "É altura de acabar, arrumar e deixar ir." };
  // a Lua na casa de cada signo: [a área, o amor, o trabalho, o dinheiro]
  const CASA = [null,
    ["da sua própria pessoa", "Diga o que quer sem esperar que adivinhem. Se não tem par, o seu à-vontade chama a atenção.", "É boa altura para tomar a iniciativa numa tarefa que anda parada.", "Gaste consigo se lhe apetecer, mas decida antes até quanto."],
    ["do dinheiro e do que valoriza", "Os gestos valem mais do que as palavras: uma refeição, um abraço demorado.", "Pense em quanto vale o seu tempo antes de aceitar mais uma tarefa.", "Veja o saldo e as contas do mês. Uma compra por impulso pode esperar um dia."],
    ["das conversas", "Uma mensagem simples aproxima. Se há um mal-entendido, telefone em vez de escrever.", "Reuniões, emails e recados andam depressa. Confirme por escrito o que ficar combinado.", "Compare preços e leia as letras pequenas antes de assinar."],
    ["da casa e da família", "Um serão em casa faz mais pela relação do que um programa caro.", "Trabalhe num sítio sossegado, se puder. A cabeça vai estar também na família.", "As despesas da casa pedem atenção: uma reparação, uma conta, uma divisão a acertar."],
    ["do prazer e do romance", "Há espaço para namorar e para rir. Se não tem par, aceite o convite.", "Mostre uma ideia sua, mesmo que ainda não esteja perfeita.", "O dinheiro foge para os divertimentos, por isso leve um limite na cabeça."],
    ["da rotina", "Ajudar nas tarefas do dia também é uma forma de mostrar amor.", "Rende para despachar o que está em atraso. Comece pelo mais aborrecido.", "Corte uma despesa pequena que se repete todos os meses e já não usa."],
    ["das relações a dois", "Oiça primeiro o outro lado. Uma conversa calma resolve o que anda no ar.", "Trabalhar em parceria corre melhor do que fazer tudo só.", "Antes de um acordo, acerte com a outra pessoa quem paga o quê."],
    ["da intimidade e do que se partilha", "Há vontade de verdade. Fale do que o ciúme ou o silêncio escondem.", "Guarde para si o que lhe contarem em confiança.", "É altura de olhar para dívidas, seguros e contas em conjunto."],
    ["das viagens e dos estudos", "Planear uma saída a dois anima a relação. Um encontro com alguém de longe pode surpreender.", "Aprenda uma coisa nova ou pergunte a quem já sabe. Vai servir-lhe depressa.", "Antes de pagar um curso ou uma viagem, some também as despesas pequenas."],
    ["da carreira", "O trabalho pode roubar tempo aos afetos. Avise se chegar mais tarde.", "O seu esforço está à vista. É boa altura para falar com quem decide.", "Uma conversa sobre preço, salário ou condições pode começar agora."],
    ["dos amigos e dos projetos", "Uma amizade pode trazer um convite ou uma boa conversa sobre o que sente.", "Peça ajuda ao grupo: alguém conhece a pessoa de que precisa.", "Se houver despesas de grupo, combine a divisão antes."],
    ["do descanso", "Precisa de algum silêncio. Explique isso a quem está consigo, para não parecer distância.", "Acabe o que está pendente e deixe os começos para outro dia.", "Não decida nada grande com cansaço. Volte às contas com a cabeça fresca."]
  ];
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const hora = (t, tz) => new Intl.DateTimeFormat("pt-PT", { timeZone: tz, hour: "2-digit", minute: "2-digit", hourCycle: "h23" }).format(new Date(t));
  const dia = (t, tz) => new Intl.DateTimeFormat("en-CA", { timeZone: tz }).format(new Date(t));
  const L = "Europe/Lisbon", B = "America/Sao_Paulo";
  const horas = (t) => `${hora(t, L)} em Portugal (${hora(t, B)}${dia(t, L) !== dia(t, B) ? " da véspera" : ""} em Brasília)`;
  const junta = (l) => l.length < 2 ? l.join("") : l.slice(0, -1).join(", ") + " e " + l[l.length - 1];
  const cap = (t) => t.charAt(0).toUpperCase() + t.slice(1);
  const limpa = (t) => t.replace(/^(o|a) /, "");
  const asAs = (t) => (/^0?1:|^01:/.test(hora(t, L)) ? "à " : "às ") + horas(t);
  // o nome do signo com o do outro país, quando é diferente
  const nome = (s, br) => { const a = br ? BR[s] : PT[s], b = br ? PT[s] : BR[s]; return a === b ? a : `${a} (${b})`; };
  // cada linha do céu: {tipo, texto com as duas horas, o que significa}
  function ler(l, br) {
    const N = (n) => (br ? BR : PT)[+n];
    const h = l.match(/\{H:(\d+)\}/), s = l.match(/\{S:(\d+)\}/), t = h ? +h[1] : null, sg = s ? +s[1] : null;
    const texto = l.replace(/\{S:(\d+)\}/g, (_, n) => N(n)).replace(/às \{H:(\d+)\}/g, (_, ms) => asAs(+ms));
    let m;
    if (/^☽/.test(l)) return { tipo: "lua", sg, texto, quer: LUA[sg][1] };
    if ((m = l.match(/(A Lua|O Sol|Mercúrio|Vénus|Marte|Júpiter|Saturno|Úrano|Neptuno|Plutão) (entra em|regressa a)/))) {
      const p = limpa(m[1].toLowerCase()) === "lua" ? "Lua" : m[1] === "O Sol" ? "Sol" : m[1];
      return { tipo: "entra", p, sg, t, texto, quer: p === "Lua" ? LUA[sg][1] : m[2] === "regressa a" ? "Volta atrás para rever assuntos que ficaram por acabar." : p === "Sol" && ESTACAO[sg] ? ESTACAO[sg] : ENTRA[p] };
    }
    if ((m = l.match(/(conjunção|sextil|quadratura|trígono|oposição) entre (.+?) e (.+?)(?: às|$)/))) {
      const a = limpa(m[2]), b = limpa(m[3]);
      return { tipo: "asp", asp: m[1], t, texto, quer: `${cap(PAPEL[a])} e ${PAPEL[b]} ${ASP[m[1]][0]}` };
    }
    if (/fica retrógrado/.test(l)) return { tipo: "ret", texto: /Vénus/.test(l) ? texto.replace("retrógrado", "retrógrada") : texto, quer: "É tempo de rever antes de avançar." };
    if (/para a frente/.test(l)) return { tipo: "dir", texto, quer: "O que andava preso começa a mexer." };
    if ((m = l.match(/(Lua Nova|Quarto Crescente|Lua Cheia|Quarto Minguante)/))) return { tipo: "fase", fase: m[1], sg, t, texto, quer: FASE[m[1]] };
    return { tipo: "", texto, quer: "" };
  }
  const topo = (x) => { const mx = Math.max(...x.s.map((y) => y.e)); return x.s.map((y, s) => ({ s, e: y.e, h: y.h })).filter((o) => o.e === mx); };
  function resumo(x, quando, br) {
    const [a, m, d] = x.d.split("-").map(Number), dw = new Date(Date.UTC(a, m - 1, d)).getUTCDay(), N = br ? BR : PT;
    const ls = x.ceu.map((l) => ler(l, br)), lua = ls.find((l) => l.tipo === "lua");
    const p = [`${quando ? quando + ", " : ""}${SEMANA[dw]}, ${d} de ${MESES[m - 1]} de ${a}, a Lua está em ${N[lua.sg]}.`, LUA[lua.sg][0]];
    const f = ls.find((l) => l.tipo === "fase"); if (f) p.push(`É dia de ${f.fase}, ${asAs(f.t)}. ${f.quer}`);
    else if (/Crescente/.test(lua.texto)) p.push("A Lua está a crescer, e o que começar agora tem tempo para ganhar forma.");
    else if (/Minguante/.test(lua.texto)) p.push("A Lua está a minguar, por isso acabe o que tem em mãos antes de começar outra coisa.");
    const i = ls.find((l) => l.tipo === "entra" && l.p === "Lua"); if (i && i.sg === lua.sg) p.push(`Entra neste signo ${asAs(i.t)}.`);
    else if (i) p.push(`${cap(asAs(i.t))}, a Lua entra em ${N[i.sg]} e o ambiente muda: ${LUA[i.sg][1].charAt(0).toLowerCase() + LUA[i.sg][1].slice(1)}`);
    const q = ls.find((l) => l.tipo === "asp"); if (q) p.push(`Há também ${q.texto.replace(/^✦ /, "").replace(/^(O|A) /, (c) => c[0] === "O" ? "um " : "uma ").replace(/ às .*| à .*/, "")}. ${ASP[q.asp][1]}`);
    const t = topo(x), um = t.length === 1;
    p.push(`${um ? "O signo com mais energia é" : "Os signos com mais energia são"} ${junta(t.map((o) => N[o.s]))}.`);
    p[0] = cap(p[0]);
    return p.join(" ");
  }
  const ceu = (x, br) => x.ceu.map((l) => ler(l, br)).map((l) => `<li>${esc(l.texto)}${l.quer ? `<small class="quer">${esc(l.quer)}</small>` : ""}</li>`)
    .concat(x.melhor ? [`<li class="mom">✨ Melhor momento: por volta das ${horas(x.melhor.t)} · ${esc(x.melhor.txt)}</li>`] : [],
      x.cuidado ? [`<li class="mom">⚠️ Mais cuidado por volta das ${horas(x.cuidado.t)} · ${esc(x.cuidado.txt)}</li>`] : []).join("");
  const destaque = (x, br) => `<ul class="am-top">${topo(x).map((o) => `<li><a href="#s${o.s}">${nome(o.s, br)}</a> <span class="est" aria-label="Energia ${o.e} de 5">${"★".repeat(o.e)}${"☆".repeat(5 - o.e)}</span> A Lua passa pela área ${CASA[o.h][0]}.</li>`).join("")}</ul>`;
  const areas = (h) => `<ul class="areas"><li><b>❤️ Amor</b> ${CASA[h][1]}</li><li><b>💼 Trabalho</b> ${CASA[h][2]}</li><li><b>💶 Dinheiro</b> ${CASA[h][3]}</li></ul>`;
  return { resumo, ceu, destaque, areas, nome, ler };
})();
