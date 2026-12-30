/* ============================================================
   LOJA MÍSTICA — OS SEUS PRODUTOS (ficheiro que o Alberto edita)
   ============================================================
   COMO ADICIONAR UM PRODUTO:
   1. Copie um bloco inteiro, do { até ao }, incluindo a vírgula final
   2. Cole-o por baixo do último bloco da categoria certa
   3. Mude os textos entre aspas
   4. Guarde/faça Commit — a loja monta-se sozinha

   O QUE É CADA CAMPO:
   nome      → o nome do produto ou serviço
   categoria → "Consultas", "Rituais", "Emergências", "Amuletos",
               "Mapas Astrais", "Cursos"... (novas criam secção sozinhas)
   preco     → ex.: "45 €" (deixe "" para não mostrar preço)
   foto      → nome do ficheiro da foto subida ao GitHub, ou https://...
               Deixe "" para aparecer um símbolo místico no lugar.
   descricao → 1 a 3 frases apelativas sobre o produto
   link      → para onde vai o botão 🛒 Comprar Aqui (link de pagamento).
               Deixe "" para abrir o WhatsApp com mensagem pronta.
   destaque  → true mostra o selo verde ✦ POPULAR ✦ e põe o produto
               em primeiro lugar na sua secção (opcional)
   etiqueta  → texto para um selo próprio no estilo do POPULAR
               (ex.: "MAPA ASTRAL", "SUPER PROMOÇÃO") — opcional
   cor       → a cor da etiqueta: "verde", "violeta", "vermelho",
               "azul", "laranja", "rosa" ou "dourado"
               (se não escrever nada, fica violeta)
   estrelas  → número de ⭐ por cima da etiqueta, de 1 a 5 (opcional)
   pagina    → (opcional) o botão leva a esta página do site em vez do
               pagamento directo (ex.: "/mapa-amor", que pede os dados)
   pagamentos→ (opcional) com "pagina", a linha das formas de pagamento
   fotoBrasil→ (opcional) a foto que a loja do Brasil mostra em vez da
               "foto" — para fotos com o preço em euros desenhado
   topvendas → true mostra o selo DOURADO "✦ Top Vendas ✦" com
               ⭐⭐⭐ por cima (opcional; também põe o produto à frente)

   PRODUTOS EM PAUSA (no fim deste ficheiro):
   o compartimento dos produtos que NÃO aparecem na loja, guardados
   inteiros. Para voltar a pôr um à venda: mover o bloco de lá para
   cá, para a sua categoria (e apagar a linha "pausado").
   ============================================================ */

const PRODUTOS = [

  /* ================= PROMOÇÃO ================= */


  /* 28/11/2026 (R-146, fase 2) — PACK FIXO a 35 € (ele). Só aparece a partir de 01/12 00:00, quando acaba o pack da Black Friday.
     Leva à página /promo?p=pack-3-mapas (dados de nascimento + pagamento pela etiqueta myPOS de 35,00 €). */
  {
    nome: "🎁 Pack 3 Mapas – Ano 2027 + Mapa Astral + Mapa do Amor",
    categoria: "Promoção",
    preco: "35 €",
    foto: "loja-portal.jpg",
    video: "/videos-loja/pack-3-mapas.mp4", videoBrasil: "/videos-loja/pack-3-mapas-brasil.mp4", videoSeg: 23, videoSegBrasil: 18,   // 26/12/2026: vídeo do Mestre, textos aprovados por ele
    descricao: "Os três mapas feitos à medida com os seus dados de nascimento: o Ano 2027 numerológico (com a Linha do Tempo mês a mês), o Mapa Astral completo com a sua Mandala e o Mapa do Amor e da Sedução. Em separado custam 50 €; no pack poupa 15 €. Chegam ao seu email.",
    link: "",
    pagina: "/promo?p=pack-3-mapas",
    pagamentos: "💳 Cartão",
    etiqueta: "PACK · POUPA 15 €",
    cor: "rosa",
    desde: "2026-12-01T00:00:00Z",
  },

  /* 21/10/2026 — pedido dele: "na loja como primeiro preço a promoção do Mapa do Amor".
     Leva à página /mapa-amor (é lá que a pessoa põe os dados de nascimento e o email,
     sem os quais não há mapa para enviar). Cartão 10 € · MB WAY 10 € · PIX R$ 49,90. */
  {
    nome: "💗 Mapa do Amor e da Sedução – Versão Completa (9 capítulos)",
    categoria: "Promoção",
    preco: "10 €",
    foto: "mapa-amor-loja.jpg",
    video: "/videos-loja/mapa-amor.mp4", videoBrasil: "/videos-loja/mapa-amor-brasil.mp4", videoSeg: 22,   // 26/12/2026: vídeo do Mestre, textos aprovados por ele
    descricao: "O seu céu do amor lido em 9 capítulos: Vénus, Marte, Lilith, a Lua, a Casa 7 e a Casa 8 — o que deseja, como seduz, o que precisa para se sentir amado(a) e o parceiro que procura. Calculado ao minuto a partir do seu nascimento e enviado para o seu email.",
    link: "",
    pagina: "/mapa-amor",
    pagamentos: "💳 Cartão · 📱 MB WAY · 🇧🇷 PIX R$ 49,90",
    etiqueta: "PROMOÇÃO",
    cor: "rosa",
    estrelas: 5,
  },

  /* 26/11/2026 — R-145, decisões dele: «Leia o Tarot Sem Decorar — Os 78 Mapas das Cartas», PDF 80 págs, 14,90 €, fundo «Noite estrelada»,
     em destaque na loja e na página principal. myPOS dele B325FU28AAM77 (pagar.html?c=mapas-78); leva à /leia-o-tarot-sem-decorar
     (lá põe o email). Entrega automática: ~/mapas78/mapas78.py (vigia mapas78-vigia, de 5 em 5 min). */
  {
    nome: "🗺️ Leia o Tarot Sem Decorar – Os 78 Mapas das Cartas (PDF, 80 páginas)",
    categoria: "Promoção",
    preco: "14,90 €",
    foto: "mapas-78-loja.jpg",
    descricao: "78 cartas, 78 mapas: olhe, perceba e leia sem decorar nada. Cada carta do Baralho Mestre Alberto com a essência, o significado, os símbolos para olhar, o amor, o trabalho e o dinheiro, a invertida, o conselho, o sim ou não, a astrologia e uma pergunta para refletir. Paga com cartão e o PDF chega ao seu email.",
    link: "",
    pagina: "/leia-o-tarot-sem-decorar",
    pagamentos: "💳 Cartão · Apple Pay · Google Pay",
    etiqueta: "NOVO",
    destaque: true,
    cor: "azul",
    estrelas: 5,
  },

  /* 15/12/2026 — pedido dele («coloca na loja online à venda, a um preço que aches interessante»): «Previsão de 3 Meses», PDF feito
     para cada pessoa (~/previsao-3-meses), 8,90 €, entrega automática. Paga-se pela etiqueta myPOS (pagar.html?c=previsao-3-meses). Leva à /previsao-3-meses. */
  {
    nome: "🌙 A sua Previsão de 3 Meses – Feita para o Seu Mapa (PDF)",
    categoria: "Promoção",
    preco: "8,90 €",
    foto: "previsao-3-meses-loja.jpg",
    video: "/videos-loja/previsao-3-meses.mp4", videoBrasil: "/videos-loja/previsao-3-meses-brasil.mp4", videoSeg: 21,   // 26/12/2026: vídeo do Mestre, textos aprovados por ele
    descricao: "Os próximos três meses comparados, dia a dia, com o céu do seu nascimento: as suas datas explicadas uma a uma, um calendário de cada mês com os dias a favor e os de calma, o amor, o trabalho, as Luas, os eclipses e os retrógrados. Veja primeiro o resumo grátis; depois paga com cartão e o PDF chega ao seu email.",
    link: "",
    pagina: "/previsao-3-meses",
    pagamentos: "💳 Cartão · Apple Pay · Google Pay",
    etiqueta: "NOVO",
    cor: "azul",
    estrelas: 5,
  },

  /* 11/12/2026 — R-153 (preço e tom decididos por mim a pedido dele): «O Signo do Seu Filho», guia para pais de UM signo (PDF 8 páginas),
     9,90 €, entrega automática (~/signofilho). Paga-se pela etiqueta myPOS (pagar.html?c=o-signo-do-seu-filho). Leva à /o-signo-do-seu-filho. */
  {
    nome: "👶 O Signo do Seu Filho – Guia para Pais (PDF)",
    categoria: "Promoção",
    preco: "9,90 €",
    foto: "o-signo-do-seu-filho-loja.jpg",
    descricao: "Compreender a criança que tem em casa: como sente, como aprende, como pede carinho, o que provoca as birras e como ajudar, os talentos a alimentar e as frases que ajudam, do Mestre Alberto. Escolhe o signo do seu filho ou neto, paga com cartão e o PDF chega ao seu email.",
    link: "",
    pagina: "/o-signo-do-seu-filho",
    pagamentos: "💳 Cartão · Apple Pay · Google Pay",
    etiqueta: "NOVO",
    cor: "azul",
    estrelas: 5,
  },

  /* 20/11/2026 — R-137 ponto 1, decisões dele: «O Seu 2027», o guia de UM signo (PDF 12 páginas), 7 €, entrega automática;
     ligação myPOS dele BR3QBMEV89Y96 (no pagar.html como c=o-seu-2027). Leva à /o-seu-2027 (lá escolhe o signo e põe o email).
     Pedido «carneiro 2027», «melhores signos 2027»… é o que mais cresce no Google (Search Console 22/10–18/11). */
  {
    nome: "🌟 O Seu 2027 – O Guia do Seu Signo (PDF, 12 páginas)",
    categoria: "Promoção",
    preco: "7 €",
    foto: "o-seu-2027-loja.jpg",
    video: "/videos-loja/o-seu-2027.mp4", videoBrasil: "/videos-loja/o-seu-2027-brasil.mp4", videoSeg: 21,   // 30/12/2026: vídeo do Mestre, texto aprovado por ele a 30/12/2026
    descricao: "O ano do seu signo, mês a mês, com o céu real calculado ao minuto: o amor e as datas de Vénus, o dinheiro, o trabalho, a saúde, as datas-chave e os eclipses, os meses mais favoráveis e os de cautela, e o conselho do Mestre Alberto. Escolhe o signo, paga com cartão e o PDF chega ao seu email.",
    link: "",
    pagina: "/o-seu-2027",
    pagamentos: "💳 Cartão · Apple Pay · Google Pay",
    etiqueta: "NOVO",
    cor: "azul",
    estrelas: 5,
  },

  /* 04/11/2026 — R-122, decisão dele: guia «Astrologia 2027», PDF completo dos 12 signos, 19 €; ligação myPOS dele.
     Entrega: chega o aviso do pagamento → ele confirma e diz «envia» → segue o PDF (~/guia-2027/) por email. */
  {
    nome: "📘 Astrologia 2027 – O Guia do Ano dos 12 Signos (PDF, 45 páginas)",
    categoria: "Promoção",
    preco: "19 €",
    foto: "astrologia-2027-guia-loja.jpg",
    video: "/videos-loja/astrologia-2027.mp4", videoBrasil: "/videos-loja/astrologia-2027-brasil.mp4", videoSeg: 20,   // 30/12/2026: vídeo do Mestre, texto aprovado por ele a 30/12/2026
    fotoBrasil: "astrologia-2027-guia-loja-br.jpg",
    descricao: "O seu 2027 signo a signo, com o céu real calculado ao minuto: os cinco eclipses, os retrógrados, o calendário lunar completo e, para cada signo, o amor, o dinheiro, o trabalho, a saúde, as datas do amor, os meses mais favoráveis e os de cautela, e a tabela do ano mês a mês. Escrito pelo Mestre Alberto e enviado para o seu email em PDF.",
    link: "https://mypos.com/vmp/btn/BTY99VSJMLA69",
    etiqueta: "NOVIDADE",
    cor: "azul",
    estrelas: 5,
  },

  /* 21/10/2026 — pedido dele: «coloca na loja nas promoções o anúncio com uma foto a condizer».
     Leva à /mapa-astral (lá ficam os dados de nascimento e o email). Cartão 15 € (myPOS BQMNGTHSAHA83) · MB WAY · PIX pelo WhatsApp. */
  {
    nome: "✨ Mapa Astral – Versão Completa (9 capítulos + Mandala de nascimento)",
    categoria: "Promoção",
    preco: "15 €",
    foto: "mapa-astral-loja.jpg",
    video: "/videos-loja/mapa-astral.mp4", videoBrasil: "/videos-loja/mapa-astral-brasil.mp4", videoSeg: 22,   // 26/12/2026: vídeo do Mestre, textos aprovados por ele
    descricao: "O seu céu inteiro lido em 9 capítulos: Sol e Ascendente, Lua, Vénus, Mercúrio, Marte, Júpiter, Saturno e os planetas da evolução — e a sua Mandala de nascimento desenhada, com os 10 planetas, as 12 casas e os aspectos. Calculado ao minuto a partir do seu nascimento e enviado para o seu email.",
    link: "",
    pagina: "/mapa-astral",
    pagamentos: "💳 Cartão · 📱 MB WAY · 🇧🇷 PIX pelo WhatsApp",
    etiqueta: "PROMOÇÃO",
    cor: "azul",
    estrelas: 5,
  },

  /* 21/10/2026 — pedido dele: «coloca também o mapa da numerologia online e anuncia na loja na zona das promoções».
     Leva à /numerologia-2027 (lá fica o nome, a data e o email). Cartão 25 € (myPOS BXHAKT4BHSD02) · MB WAY · PIX pelo WhatsApp. */
  {
    nome: "🔢 Ano 2027 – Mapa Numerológico Completo (9 capítulos + Linha do Tempo)",
    categoria: "Promoção",
    preco: "25 €",
    foto: "numerologia-2027-loja.jpg",
    video: "/videos-loja/ano-2027.mp4", videoBrasil: "/videos-loja/ano-2027-brasil.mp4", videoSeg: 23,   // 26/12/2026: vídeo do Mestre, textos aprovados por ele
    descricao: "O seu 2027 lido pela Numerologia: o seu Ano Pessoal, as oportunidades e os obstáculos, o amor, a carreira e o dinheiro, a família e a vida social — e a Linha do Tempo com os 12 meses do seu ano, cada um com o seu número e a sua energia. Calculado pelo seu nome e pela sua data de nascimento e enviado para o seu email.",
    link: "",
    pagina: "/numerologia-2027",
    pagamentos: "💳 Cartão · 📱 MB WAY · 🇧🇷 PIX pelo WhatsApp",
    etiqueta: "PROMOÇÃO",
    cor: "verde",
    estrelas: 5,
  },

  /* 27/10/2026 — pedido dele: «sim publica e põe na loja nas promoções».
     Leva à /tarot-semestral (lá a pessoa tira as 13 cartas e vê a Síntese grátis). Completa 15 € · Comentada pelo Mestre 45 €
     · PIX R$ 85 / R$ 250. Cartão: myPOS BUQ28DVM5JR98 (15 €) e BBGBCIOKNQY86 (45 €), pelo pagar.html. */
  {
    nome: "🃏 Tarot Semestral – Os Seus Próximos 6 Meses em 13 Cartas",
    categoria: "Promoção",
    preco: "15 €",
    foto: "tarot-semestral-loja-2.jpg",
    descricao: "Treze cartas do baralho do Mestre Alberto para os seus próximos seis meses: o amor, o dinheiro, a família, a saúde, a carreira e um conselho final. A carta síntese é grátis; a leitura completa chega ao seu email. Com o Mestre (45 €), recebe também um áudio dele no WhatsApp sobre as suas cartas.",
    link: "",
    pagina: "/tarot-semestral",
    pagamentos: "💳 Cartão · 📱 MB WAY · 🇧🇷 PIX R$ 85",
    etiqueta: "PROMOÇÃO",
    cor: "violeta",
    estrelas: 5,
  },

  /* ================= CONSULTAS ================= */

  /* 29/11/2026 (ele): os baralhos OFICIAIS do Mestre, impressos — aparecem ESGOTADOS (escassez) com o preço e o botão
     «Tenho interesse em comprar», que leva à lista de espera (loja.html → cartaEsgotado). Preços dele: 42 € e 39 €.
     Quando chegarem: tirar «esgotado» e pôr o link de pagamento; avisar a lista (Central Tarot/Baralhos — lista de espera). */
  /* 19/12/2026 (ele): os 5 baralhos oficiais à venda, cada um com a sua página; impressos por encomenda e enviados pela gráfica à morada da pessoa.
     Preço único por baralho (junta o pagamento ao pedido em ~/baralhos-loja/pedidos.py): não repetir estes valores noutro produto. */
  {
    nome: "🃏 Tarot GT: o baralho oficial do Mestre Alberto (78 cartas + apostilha)",
    categoria: "Baralhos Oficiais",
    preco: "",
    novaEdicao: true,   // 30/12/2026 (ele): sem preço, «Encomendas encerradas» (~/baralhos-loja/edicao.py)
    baralho: "Tarot GT (78 cartas)",
    foto: "baralho-tarot-gt-loja.jpg?v=4",
    pagina: "baralho-tarot-gt",
    etiqueta: "Mais usado",
    cor: "azul",
    soEuropa: true,   // não aparece na loja do Brasil
    caixaPag: false,
    descricao: "As 78 cartas com que leio todos os dias, no sistema clássico, com os nomes em português. Inclui a apostilha a cores em PDF, com 166 páginas: é praticamente um curso deste baralho. Exclusivo do Mestre Alberto.",
  },
  {
    nome: "⛵ Tarot dos Navegadores GT (78 cartas + apostilha)",
    categoria: "Baralhos Oficiais",
    preco: "",
    novaEdicao: true,   // 30/12/2026 (ele): sem preço, «Encomendas encerradas» (~/baralhos-loja/edicao.py)
    baralho: "Tarot dos Navegadores GT (78 cartas)",
    foto: "tarot-dos-navegadores-loja.jpg?v=4",
    pagina: "tarot-dos-navegadores",
    etiqueta: "Novo",
    cor: "azul",
    soEuropa: true,   // não aparece na loja do Brasil
    caixaPag: false,
    descricao: "Um tarot português, do tempo das caravelas, para negócios, viagens e grandes decisões. Inclui a apostilha a cores em PDF, com 88 páginas e versos d'Os Lusíadas. Exclusivo do Mestre Alberto.",
  },
  {
    nome: "🃏 Baralho Cigano GT (36 cartas + apostilha)",
    categoria: "Baralhos Oficiais",
    preco: "",
    novaEdicao: true,   // 30/12/2026 (ele): sem preço, «Encomendas encerradas» (~/baralhos-loja/edicao.py)
    baralho: "Baralho Cigano GT (36 cartas)",
    foto: "baralho-cigano-gt-loja.jpg?v=4",
    pagina: "baralho-cigano-gt",
    etiqueta: "Oficial",
    cor: "verde",
    soEuropa: true,   // não aparece na loja do Brasil
    caixaPag: false,
    descricao: "O baralho das perguntas do dia a dia: amor, trabalho, família e caminhos. Inclui a apostilha a cores em PDF, com 79 páginas e as combinações entre cartas. Exclusivo do Mestre Alberto.",
  },
  {
    nome: "💘 Baralho dos Amantes GT (36 cartas + apostilha)",
    categoria: "Baralhos Oficiais",
    preco: "",
    novaEdicao: true,   // 30/12/2026 (ele): sem preço, «Encomendas encerradas» (~/baralhos-loja/edicao.py)
    baralho: "Baralho dos Amantes GT (36 cartas)",
    foto: "baralho-dos-amantes-loja.jpg?v=4",
    pagina: "baralho-dos-amantes",
    etiqueta: "Novo",
    cor: "rosa",
    soEuropa: true,   // não aparece na loja do Brasil
    caixaPag: false,
    descricao: "Uma história de amor contada em 36 cartas, para ler o amor, os casais e os regressos. Inclui a apostilha a cores em PDF, com 43 páginas. Exclusivo do Mestre Alberto.",
  },
  {
    nome: "💰 Baralho da Fortuna GT (36 cartas + apostilha)",
    categoria: "Baralhos Oficiais",
    preco: "",
    novaEdicao: true,   // 30/12/2026 (ele): sem preço, «Encomendas encerradas» (~/baralhos-loja/edicao.py)
    baralho: "Baralho da Fortuna GT (36 cartas)",
    foto: "baralho-da-fortuna-loja.jpg?v=4",
    pagina: "baralho-da-fortuna",
    etiqueta: "Novo",
    cor: "verde",
    soEuropa: true,   // não aparece na loja do Brasil
    caixaPag: false,
    descricao: "36 cartas para o dinheiro, os negócios e as oportunidades, com pinturas ao estilo do Renascimento. Inclui a apostilha a cores em PDF, com 43 páginas. Exclusivo do Mestre Alberto.",
  },

  /* 10/10/2026 — o degrau de entrada barato (ponto 3 do plano do funil).
     Pedido dele: "coloca essa opção na loja logo do início". Sem link de cartão
     ainda (falta criar o botão no myPOS): o "Comprar Aqui" abre o WhatsApp. */
  /* 30/11/2026 (ele): «Tarot à Mesa» — o Mestre vai a um jantar, festa ou restaurante e lê o Tarot à mesa, pessoa a pessoa.
     30/11 (ele): ligado à página /tarot-a-mesa, com o preço que lá está (200 € até 12, +25 €/pessoa, sinal 50 €) e botão de contacto.
     Imagem gerada com o gpt-image-2 a partir das 3 fotos reais dele (versão B; a A está em ~/imagens-site-27nov/tarot-mesa/). */
  {
    nome: "🃏 Tarot à Mesa – O Mestre Alberto Vai ao Vosso Grupo, Todo o Ano 🥂",
    categoria: "Consultas",
    preco: "200 €",
    precoNota: "até 12 pessoas · cada pessoa a mais 25 € · deslocação incluída até 30 km de Fafe",
    foto: "tarot-a-mesa-loja.jpg",
    descricao: "Todo o ano, sempre que um grupo se junta: um encontro de amigas, um almoço ou jantar, um aniversário, uma despedida, a empresa, uma tarde em casa ou uma festa. O Mestre Alberto vai ao restaurante, à sua casa ou ao vosso espaço e monta um cantinho à parte. Um a um, cada convidado senta-se, faz a sua pergunta em privado e tira três cartas (cerca de 10 minutos) e leva a sua carta do ano. A data fica guardada com um sinal de 50 €, descontado no fim.",
    pagina: "/tarot-a-mesa",
    contacto: true,
    soPortugal: true,
    mensagem: "Olá Mestre Alberto, quero o Tarot à Mesa para o nosso grupo.",
    etiqueta: "NOVO · PARA GRUPOS",
    cor: "violeta",
    estrelas: 3,
  },

  {
    nome: "🎧 1 Pergunta Respondida em Áudio no WhatsApp – Pelo Mestre Alberto 🔮",
    categoria: "Consultas",
    preco: "15 €",
    foto: "pergunta-audio-v2.jpg",
    fotoBrasil: "pergunta-audio-v2-br.jpg",
    descricao: "Envie a sua pergunta pelo WhatsApp como preferir — por áudio, por escrito ou em vídeo. O Mestre Alberto tira as cartas para a sua pergunta e responde-lhe com um áudio da leitura, feito só para si. Pessoal, simples e ao alcance de todos — a forma mais fácil de experimentar uma leitura com o Mestre.",
    link: "",
    destaque: true,
    etiqueta: "NOVO · SÓ 15 €",
    cor: "verde",
    estrelas: 3,
  },

  {
    nome: "🔮 1 Pergunta de Tarot por Escrito – Feita pelo Mestre Alberto 📜",
    categoria: "Consultas",
    preco: "25 €",
    foto: "pergunta-escrita.jpg",
    descricao: "Faça a sua pergunta e receba a resposta do Mestre Alberto por escrito, tirada nas cartas com dedicação exclusiva ao seu caso. Clara, direta e guardada para reler sempre que precisar. Sem marcações, sem esperas — a orientação chega até si.",
    link: "https://mypos.com/vmp/btn/BKXR2JQ2BEB19",
    destaque: true,
  },

  {
    nome: "🔮 Consulta de Tarot Online – 30 Minutos com Mestre Alberto ⏰",
    maisVendido: true,   // 11/12/2026 (ele): aparece também em «Mais Vendidos», no topo da loja
    categoria: "Consultas",
    preco: "65 €",
    foto: "consulta-30min.jpg",
    video: "/videos-loja/tarot-30-minutos.mp4", videoBrasil: "/videos-loja/tarot-30-minutos-brasil.mp4", videoSeg: 23,   // 24/12/2026: vídeo do Mestre no lugar da foto, só ao carregar
    descricao: "Meia hora a sós com as cartas e com o Mestre. Ideal para uma ou duas questões objetivas — amor, trabalho, decisões — com resposta clara e orientação prática, por chamada ou vídeo, no conforto da sua casa.",
    link: "https://mypos.com/vmp/btn/BTSGROA5LPZ61",
    topvendas: true,
    caixaPag: true,   // 01/11/2026 (ele): caixa de pagamento à vista (MB WAY · valor) por baixo do «Comprar Aqui» — à experiência só nesta
  },

  {
    nome: "🔮 Consulta de Tarot Online – Todos os Temas (1 Hora com Mestre Alberto) ⏰",
    maisVendido: true,   // 11/12/2026 (ele): aparece também em «Mais Vendidos», no topo da loja
    categoria: "Consultas",
    preco: "85 €",
    foto: "consulta-1hora.jpg",
    video: "/videos-loja/tarot-1-hora.mp4", videoBrasil: "/videos-loja/tarot-1-hora-brasil.mp4", videoSeg: 25,   // 24/12/2026: vídeo do Mestre no lugar da foto, só ao carregar
    descricao: "Uma hora completa para abrir o jogo da sua vida: amor, carreira, família, dinheiro, caminhos. Tempo para aprofundar cada tema, fazer todas as perguntas e sair com um rumo definido.",
    link: "https://mypos.com/vmp/btn/B35PHJ9OQMU04",
    etiqueta: "A MAIS COMPLETA", cor: "vermelho", estrelas: 5,
  },

  {
    nome: "🔮 Previsão Anual para 12 Meses – Feita pelo Mestre Alberto (Escrita) 📅",
    categoria: "Consultas",
    preco: "185 €",
    foto: "previsao-anual.jpg",
    video: "/videos-loja/previsao-anual.mp4", videoBrasil: "/videos-loja/previsao-anual-brasil.mp4", videoSeg: 19,   // 30/12/2026: vídeo do Mestre, texto aprovado por ele a 30/12/2026
    descricao: "Os seus próximos 12 meses, mês a mês, escritos pelo Mestre Alberto: amor, dinheiro, saúde e os caminhos a abraçar ou evitar. Um documento para guardar e consultar durante todo o ano.",
    link: "https://mypos.com/vmp/btn/B5IA82S63VN50",
    etiqueta: "SEU FUTURO", cor: "azul", estrelas: 3,
  },

  {
    nome: "💑 Consulta de Terapia de Casais Online – 1 Hora com Mestre Alberto ⏰",
    categoria: "Consultas",
    preco: "185 €",
    foto: "terapia-casais-v2.jpg",
    descricao: "Uma hora dedicada aos dois. As cartas revelam o que une, o que desgasta e o que pode renascer na relação — com orientação franca e caminhos concretos para reencontrarem o equilíbrio.",
    link: "https://mypos.com/vmp/btn/B1CMBQSYWEW69",
    etiqueta: "VOLTE A AMAR", cor: "rosa", estrelas: 3,
  },

  {
    nome: "🔮 Parecer sobre Qualquer Assunto pelas Cartas – Escrito pelo Mestre Alberto 📜",
    categoria: "Consultas",
    preco: "125 €",
    foto: "parecer-cartas.jpg",
    video: "/videos-loja/as-correntes.mp4", videoSeg: 33,   // 29/12/2026: «As correntes que ninguém vê» (R11), pedido dele
    descricao: "Vai tomar uma decisão importante — um negócio, uma mudança, uma proposta? O Mestre Alberto consulta as cartas sobre o seu assunto e envia-lhe um parecer escrito, claro e fundamentado, para decidir com segurança.",
    link: "https://mypos.com/vmp/btn/BLQ1NIUDJ2K11",
  },

  {
    nome: "✋ Leitura da Sua Mão por Quiromancia Online – Pelo Mestre Alberto 🔮",
    categoria: "Consultas",
    preco: "80 €",
    foto: "quiromancia.jpg",
    descricao: "As linhas da sua mão contam a sua história. Envie as fotografias das suas mãos e receba a leitura do Mestre Alberto: linha da vida, do coração e do destino — o que está escrito em si.",
    link: "https://mypos.com/vmp/btn/BG2QB2ADANJ52",
  },

  /* 10/11/2026 — pedido dele: consulta de pêndulo de 30 min, botão myPOS dado por ele. A de 50 min a seguir, mesmo dia. */
  {
    nome: "🔮 Consulta de Pêndulo – 30 Minutos com o Mestre Alberto",
    categoria: "Consultas",
    preco: "40 €",
    foto: "consulta-pendulo-loja.jpg",
    descricao: "Traga uma ou duas perguntas concretas e trabalhe-as com o Mestre Alberto, numa consulta de pêndulo de 30 minutos, online.",
    link: "https://mypos.com/vmp/btn/BNNCED4W9IU06",
  },
  {
    nome: "🔮 Consulta de Pêndulo – 50 Minutos com o Mestre Alberto",
    categoria: "Consultas",
    preco: "65 €",
    foto: "consulta-pendulo-loja.jpg",
    descricao: "Mais tempo para olhar a fundo para um tema com o Mestre Alberto, numa consulta de pêndulo de 50 minutos, online.",
    link: "https://mypos.com/vmp/btn/BVQ7RWY5ITA62",
  },

  /* ================= RITUAIS ================= */

  /* 13/11/2026 — O-392 (sim dele pelo botão Resolver): a hipnose, que só se vendia na página /hipnose, entra na loja.
     Mesmo preço da página (125 €); compra pelo WhatsApp (sem link de pagamento próprio). */
  {
    nome: "🌀 Sessão de Hipnose – Presencial em Fafe ou Online, com o Mestre Alberto",
    categoria: "Consultas",
    preco: "125 €",
    foto: "hipnose-loja.jpg",
    descricao: "Uma sessão de hipnose guiada pelo Mestre Alberto, presencial em Fafe ou online por videochamada, para trabalhar bloqueios, medos e hábitos com calma e em segurança. Mais informação em genialtarot.com/hipnose.",
    link: "",
  },

  {
    nome: "💰 Ritual de Prosperidade Financeira – Pelo Mestre Alberto ✨",
    categoria: "Rituais",
    preco: "",
    foto: "prosperidade-financeira-loja.jpg",
    descricao: "O grande ritual da abundância pessoal: um trabalho completo para desbloquear a sua vida financeira e atrair dinheiro e oportunidades, realizado com Buda dourado, velas e oferendas. Inclui registo do processo.",
    pedirInfo: true,   // 07/11/2026 (ele): sem preço à vista, «Pedir informações» pelo WhatsApp
    destaque: true,
  },

  {
    nome: "🛡️ Ritual de Proteção e Limpeza – Pelo Mestre Alberto ✨",
    categoria: "Rituais",
    preco: "",
    foto: "protecao-limpeza-loja.jpg",
    descricao: "Limpeza espiritual profunda seguida de selamento de proteção: remove energias pesadas, inveja e mau-olhado, e ergue um escudo à sua volta. O passo essencial antes de qualquer novo começo.",
    pedirInfo: true,   // 07/11/2026 (ele): sem preço à vista, «Pedir informações» pelo WhatsApp
    destaque: true,
  },

  {
    nome: "🕯️ Vela Guia, Oração e Proteção – Com o Mestre Alberto 🙏",
    categoria: "Rituais",
    preco: "",
    foto: "vela-guia.jpg",
    descricao: "Durante 5 dias, o Mestre Alberto acende uma vela consagrada e reza uma oração dedicada ao seu nome e à sua intenção — proteção, saúde ou gratidão. Receberá o registo do ritual realizado.",
    pedirInfo: true,   // 07/11/2026 (ele): sem preço à vista, «Pedir informações» pelo WhatsApp
  },

  {
    nome: "🌕 Ritual de Lua Cheia para Atrair Dinheiro – Feito pelo Mestre Alberto 💰",
    categoria: "Rituais",
    preco: "",
    foto: "ritual-lua-cheia.jpg",
    descricao: "Realizado na noite exata de Lua Cheia — o momento mais poderoso para a abundância: moedas, sal e velas trabalham a favor da sua prosperidade. Inclui relatório com fotografias do ritual.",
    pedirInfo: true,   // 07/11/2026 (ele): sem preço à vista, «Pedir informações» pelo WhatsApp
  },

  {
    nome: "🕯️ Incenso + Oração para Destino e Proteção – Pelo Mestre Alberto 🙏",
    categoria: "Rituais",
    preco: "",
    foto: "incenso-oracao.jpg",
    descricao: "Incensos consagrados e a Oração do Destino, queimados em seu nome para limpar bloqueios e proteger o seu caminho. Um trabalho silencioso que abre espaço ao que está destinado a chegar.",
    pedirInfo: true,   // 07/11/2026 (ele): sem preço à vista, «Pedir informações» pelo WhatsApp
  },

  {
    nome: "🚪 Ritual de Abertura de Caminhos – Pelo Mestre Alberto ✨",
    categoria: "Rituais",
    preco: "",
    foto: "abertura-caminhos-v3.jpg",
    descricao: "Quando tudo parece travado — trabalho, amor, dinheiro — este ritual profundo, apoiado na tradição de São Cipriano, destranca as portas e devolve o movimento à sua vida. Trabalho completo com registo do processo.",
    pedirInfo: true,   // 07/11/2026 (ele): sem preço à vista, «Pedir informações» pelo WhatsApp
  },

  {
    nome: "💖 Ritual de Atração Forte para o Amor – Pelo Mestre Alberto ❤️",
    categoria: "Rituais",
    preco: "",
    foto: "atracao-amor.jpg",
    descricao: "O trabalho mais poderoso do Mestre Alberto para o amor: um ritual intenso de atração, feito com dedicação absoluta ao seu caso, para aproximar quem está destinado a si. Acompanhamento pessoal durante todo o processo.",
    pedirInfo: true,   // 07/11/2026 (ele): sem preço à vista, «Pedir informações» pelo WhatsApp
  },

  {
    nome: "💼 Ritual de Prosperidade para Empresas e Negócios 💰",
    categoria: "Rituais",
    preco: "",
    foto: "ritual-prosperidade-empresas.jpg",
    descricao: "Para empresários e negócios: um trabalho energético dedicado à sua empresa, para atrair clientes, destravar vendas e sustentar o crescimento. Energia, discrição e acompanhamento do Mestre.",
    pedirInfo: true,   // 07/11/2026 (ele): sem preço à vista, «Pedir informações» pelo WhatsApp
  },

  /* ================= EMERGÊNCIAS ================= */

  {
    nome: "🚨 Consulta de Emergência com Mestre Alberto (Resposta em Máx. 1h) ⏰ – Duração: 40 Minutos",
    maisVendido: true,   // 11/12/2026 (ele): aparece também em «Mais Vendidos», no topo da loja
    categoria: "Emergências",
    preco: "110 €",
    foto: "consulta-emergencia.jpg",
    video: "/videos-loja/consulta-emergencia.mp4", videoBrasil: "/videos-loja/consulta-emergencia-brasil.mp4", videoSeg: 21,   // 26/12/2026: vídeo do Mestre, textos aprovados por ele
    descricao: "Para quando a alma não pode esperar: resposta garantida no máximo numa hora. 40 minutos inteiramente dedicados ao seu caso urgente, com prioridade absoluta na agenda do Mestre.",
    link: "https://mypos.com/vmp/btn/BKXKXFVMT7M49",
    etiqueta: "CONSULTA DE EMERGÊNCIA", cor: "vermelho", estrelas: 5,
  },

  /* ================= AMULETOS ================= */

  {
    nome: "✨ Amuleto Cruz da Boa Energia e Sucesso – Envio para Todo o Mundo, Feito pelo Mestre Alberto 🌍",
    categoria: "Amuletos",
    preco: "145 €",
    foto: "amuleto-cruz.jpg",
    descricao: "Uma cruz consagrada pelo Mestre Alberto para atrair boa energia e sucesso, preparada individualmente para quem a vai usar. Envio registado para qualquer parte do mundo.",
    link: "https://mypos.com/vmp/btn/B5588K5PTFM42",
  },

  {
    nome: "⭐ Amuleto Pentagrama de Equilíbrio com Ritual – Envio para Todo o Mundo, Pelo Mestre Alberto 🌍",
    categoria: "Amuletos",
    preco: "165 €",
    foto: "amuleto-pentagrama.jpg",
    descricao: "O símbolo do equilíbrio entre os quatro elementos e o espírito, consagrado em ritual dedicado a si. Proteção e harmonia para trazer ao peito ou guardar em casa. Envio para todo o mundo.",
    link: "https://mypos.com/vmp/btn/B2PA7QQ3QA346",
  },

  /* ================= MAPAS ASTRAIS ================= */

  /* 13/11/2026 — O-392 (sim dele pelo botão Resolver): a Revolução Solar, que só se vendia na página própria, entra na loja.
     Leva à /revolucao-solar (lá ficam os dados de nascimento e o pagamento): 10 € cartão/MB WAY · R$ 49,90 PIX. */
  {
    nome: "☀️ Revolução Solar – O Seu Ano de Aniversário a Aniversário",
    categoria: "Mapas Astrais",
    preco: "10 €",
    foto: "revolucao-solar-loja.jpg",
    video: "/videos-loja/revolucao-solar.mp4", videoBrasil: "/videos-loja/revolucao-solar-brasil.mp4", videoSeg: 23,   // 26/12/2026: vídeo do Mestre, textos aprovados por ele
    descricao: "O céu do momento exato em que o Sol volta ao lugar onde estava quando nasceu: os temas do seu ano pessoal, de aniversário a aniversário. Calculado a partir dos seus dados de nascimento.",
    link: "",
    pagina: "/revolucao-solar",
    pagamentos: "💳 Cartão · 📱 MB WAY · 🇧🇷 PIX R$ 49,90",
    cor: "azul",
  },

  {
    nome: "🔮 Análise ao Seu Signo e Personalidade – Escrita pelo Mestre Alberto ✨",
    categoria: "Mapas Astrais",
    preco: "145 €",
    foto: "analise-signo.jpg",
    descricao: "Muito além do horóscopo: uma análise escrita e personalizada do seu signo e personalidade — forças, sombras e a forma única como o céu se expressa em si.",
    link: "https://mypos.com/vmp/btn/BWEHSTP6TUV40",
  },

  /* ================= CURSOS (no final) ================= */

  /* 11/12/2026 (pedido dele): o livro que já está à venda na Amazon entra na loja com a marca «Também na Amazon».
     amazon → o link da Amazon: qualquer produto com este campo mostra o selo «📦 Também à venda na Amazon».
     soAmazon → true: não se paga aqui; o botão leva à Amazon (a página do livro tem o eBook e a capa dura). */
  {
    nome: "📖 O Derradeiro Curso de Tarot – Completo (Livro do Mestre Alberto)",
    categoria: "Também na Amazon",
    preco: "Kindle e capa dura",
    foto: "livro-derradeiro-curso-de-tarot.webp",
    descricao: "O curso completo em livro: dos 22 Arcanos Maiores aos 56 Menores, com o baralho Rider-Waite-Smith, 12 métodos de leitura e a ligação à astrologia. Para aprender sem decorar, com o baralho ao lado.",
    pagina: "/livro",
    amazon: "https://www.amazon.com/dp/B0H125T7TN",
    soAmazon: true,
  },
  /* 15/12/2026 (ele: «sim»): a edição da Amazon com os 12 signos. O PDF de um só signo, pago aqui, continua na entrada «O Signo do Seu Filho». */
  {
    nome: "👶 O Signo do Seu Filho – Os 12 Signos (Livro do Mestre Alberto)",
    categoria: "Também na Amazon",
    preco: "Kindle e capa mole",
    foto: "livro-o-signo-do-seu-filho-12-signos.webp",
    descricao: "O guia para pais com os doze signos num só livro: compreender, acompanhar e amar a criança que tem em casa. Para famílias com mais do que um filho, avós, padrinhos e educadores.",
    pagina: "/o-signo-do-seu-filho",
    amazon: "https://www.amazon.com/dp/B0HVR234BG",
    soAmazon: true,
  },

  {
    nome: "📚 Curso de Tarot Online 3 Meses com Mestre Alberto – Aprenda a Ler Cartas e Ganhar Confiança",
    categoria: "Cursos",
    preco: "2450 €",
    foto: "curso-tarot.jpg",
    descricao: "Três meses de formação direta com o Mestre Alberto para aprender a ler as cartas do zero: arcanos, métodos de tiragem, prática acompanhada e a confiança para fazer as suas próprias leituras. Vagas limitadas.",
    link: "https://mypos.com/vmp/btn/B8Q8NUM8CSD06",
  },

];


/* ============================================================
   ⏸️ PRODUTOS EM PAUSA — guardados, mas NÃO aparecem na loja
   ============================================================
   A loja só lê a lista PRODUTOS, lá em cima; o que está aqui fica
   escondido, com tudo guardado (fotos, links de pagamento, PIX).
   Para voltar a pôr à venda: mover o bloco inteiro para a lista
   PRODUTOS, na sua categoria, e apagar a linha "pausado".
   ============================================================ */

const PRODUTOS_EM_PAUSA = [


  /* 21/10/2026 — pedido dele: retirar da loja o Mapa Astral de 195 €
     (o Mapa Astral completo de 15 € fica nas promoções) */
  {
    nome: "✨ Mapa Astral Conheça Sua Personalidade – Feito pelo Mestre Alberto 🌟",
    categoria: "Mapas Astrais",
    preco: "195 €",
    foto: "mapa-astral.jpg",
    descricao: "O retrato mais profundo de si: o seu mapa astral completo, interpretado pelo Mestre Alberto — talentos, desafios, missão de vida e o que os astros desenharam para si desde o nascimento. Entregue por escrito, para guardar para sempre.",
    link: "https://mypos.com/vmp/btn/BF6O2I7O68M52",
    etiqueta: "MAPA ASTRAL",
    pausado: "21/10/2026 — retirado da loja a pedido dele",
  },

];
