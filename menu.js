/* menu.js — 27/11/2026, pedido dele: «o site está desorganizado, não consigo navegar por todo o site». Medido: 614 das 659
   páginas só tinham o «‹ genialtarot.com». Este é o MENU ÚNICO de todas as páginas (aprovado pela maquete no Telegram):
   barra no topo (logótipo, temas no computador, Consulta, pesquisa, ☰), gaveta com os temas no telemóvel, e a linha
   «Início › Tema › Página». Carregado pelo vivo.js — em todas, a página inicial incluída (27/11, ele: «deveriam aparecer na página principal»;
   lá substitui a barra antiga); fora do consultório, da app e do pagamento. Para mudar o menu: só a lista TEMAS aqui em baixo. Para o tirar: a linha do menu.js no vivo.js. */
(function () {
  if (window.__gtm) return; window.__gtm = 1;
  var P = location.pathname.replace(/\.html$/, "").replace(/\/$/, "") || "/";
  if (/^\/(consultorio|o-teu-ceu|pagar|30-dias|gerar-pix)(\/|-sala|-autorizacao|$)/.test(P)) return;

  var TEMAS = [
    ["🔮", "Horóscopo", "/horoscopo", [["Do dia", "/horoscopo-do-dia"], ["De amanhã", "/horoscopo-de-amanha"], ["Semanal", "/horoscopo-semanal"], ["Fim de semana", "/fimdesemana"],
      ["Horóscopo 2027", "/horoscopo-2027"], ["Os 12 signos", "/signos-do-zodiaco"], ["Compatibilidade", "/compatibilidade"], ["Horóscopo chinês", "/horoscopo-chines"]], /^\/(horoscopo|signo\/|fimdesemana|signos-|compat|melhores-signos)/],
    ["🃏", "Tarot", "/tarot", [["Tarot grátis", "/tarot-gratis"], ["A carta do dia", "/tiragem-carta-do-dia"], ["Os Arcanos Maiores", "/arcanos"], ["Os Arcanos Menores", "/arcanos-menores"],
      ["Tarot do amor", "/tarot-do-amor"], ["Tarot por tema", "/tarot-por-tema"], ["Tarot terapêutico", "/tarot-terapeutico"], ["Tarot cigano", "/tarot-cigano"]], /^\/(tarot|tiragem|arcano|carta-(?!da-semana)|amor-do-dia|leia-o-tarot)/],
    ["🪐", "Astrologia", "/astrologia", [["Mapa astral", "/mapa-astral"], ["Ascendente", "/ascendente"], ["Calendário lunar", "/lua"], ["Notícias do céu", "/noticias-do-ceu"],
      ["Efemérides", "/efemerides"], ["Retrógrados 2027", "/retrogrados-2027"], ["Eclipses 2027", "/eclipses-2027"], ["Famosos com o seu céu", "/famosos-ceu"]], /^\/(mapa-astral|ascendente|lua|noticias|efemerides|retrogrados|eclipses|mercurio|famosos|astrolog|alinhamento|decanatos)/],
    ["🔢", "Numerologia", "/numerologia", [["Os números da sua vida", "/numerologia"], ["Calculadora 2027", "/numerologia-2027"]].concat([1, 2, 3, 4, 5, 6, 7, 8, 9].map(function (n) { return ["Ano Pessoal " + n, "/ano-pessoal-" + n + "-2027"]; })), /^\/(numerolog|ano-pessoal)/],
    ["🙏", "Fé e tradição", "/fe-e-tradicao", [["Rezas e orações", "/rezas-e-oracoes"], ["Benzimentos", "/benzimentos"], ["Rezas de proteção", "/rezas-de-protecao"], ["Salmos", "/salmos"],
      ["Anjo da guarda", "/anjo-da-guarda"], ["Sonhos", "/sonhos"], ["Pêndulo", "/pendulo"], ["Quiromancia", "/quiromancia"]], /^\/(fe-e-tradicao|reza|benz|salmo|anjo|sonho|pendulo|quiromancia|oracao|responso|talhar|sao-|santa-|santo|linha|montes-da-mao|tipos-de-mao|como-ler-a-mao)/],
    ["📜", "Histórias", "/historias", [["Parábolas", "/parabolas"], ["Parábolas de Jesus", "/parabolas-de-jesus"], ["Fábulas", "/fabulas-de-esopo"], ["Contos tradicionais", "/contos-tradicionais"],
      ["Lendas", "/historias-e-lendas"], ["Lendas de Lisboa", "/lendas-de-lisboa"], ["Lendas brasileiras", "/lendas-brasileiras"], ["Lendas urbanas", "/lendas-urbanas"]], /^\/(historias|parabola|fabula|conto|lenda|historia-)/],
    ["📖", "Revista", "/revista", [["A revista do mês", "/revista"], ["✉️ A Carta da Semana", "/carta-da-semana"]], /^\/(revista|carta-da-semana)/]
  ];
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var meu = -1; TEMAS.forEach(function (t, i) { if (meu < 0 && (t[4].test(P) || t[3].some(function (x) { return x[1] === P; }))) meu = i; });

  var css = ".gtm-barra{position:relative;z-index:9989;display:flex;align-items:center;gap:.6rem;padding:.55rem .9rem;background:#160b2bf2;border-bottom:1px solid #f2c96b73;box-shadow:0 6px 20px #0008;font-family:Inter,system-ui,sans-serif}" +
    ".gtm-logo{display:flex;align-items:center;gap:.5rem;text-decoration:none;color:#ffe2a0;font-family:Cinzel,Georgia,serif;font-weight:700;font-size:1.05rem;white-space:nowrap}.gtm-logo img{width:2rem;height:2rem;border-radius:.35rem}" +
    ".gtm-links{display:none;gap:1.05rem;margin-left:.8rem}.gtm-links a{color:#e7dcf3;text-decoration:none;font-weight:600;font-size:.92rem;white-space:nowrap}.gtm-links a:hover,.gtm-links a.aqui{color:#f2c96b}" +
    ".gtm-esp{flex:1}.gtm-bt{display:grid;place-items:center;flex:none;width:2.5rem;height:2.5rem;padding:0;border-radius:50%;border:1.5px solid #f2c96b;background:transparent;color:#f2c96b;font-size:1.1rem;cursor:pointer;text-decoration:none}" +
    ".gtm-cons{display:none;text-decoration:none;font-weight:800;color:#2a1245;background:linear-gradient(135deg,#ffe2a0,#f2c96b 55%,#d9a441);border-radius:999px;padding:.5rem 1rem;font-size:.9rem;white-space:nowrap}" +
    "@media (min-width:1310px){.gtm-links{display:flex}.gtm-bt.ham{display:none}}@media (min-width:1460px){.gtm-cons{display:flex}}" +
    ".gtm-migalhas{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;position:relative;z-index:2;max-width:72rem;margin:.6rem auto 0;padding:0 1rem;font:500 .82rem/1.4 Inter,system-ui,sans-serif;color:#bfaed3}.gtm-migalhas a{color:#e7dcf3;text-decoration:none}.gtm-migalhas b{color:#f2c96b;font-weight:600}" +
    ".gtm-veu{position:fixed;inset:0;background:#0009;z-index:99998;display:none}.gtm-gaveta{position:fixed;top:0;bottom:0;right:0;width:min(23rem,88vw);z-index:99999;background:linear-gradient(170deg,#2a1245,#120722);border-left:1px solid #f2c96b88;box-shadow:-20px 0 50px #000c;overflow-y:auto;padding:1rem 1rem 2rem;transform:translateX(105%);transition:transform .3s ease;font-family:Inter,system-ui,sans-serif}" +
    "html.gtm-aberto .gtm-veu{display:block}html.gtm-aberto .gtm-gaveta{transform:none}html.gtm-aberto{overflow:hidden}" +
    ".gtm-g-topo{display:flex;align-items:center;justify-content:space-between;margin-bottom:.8rem}" +
    ".gtm-pesq{display:flex;gap:.5rem;align-items:center;background:#ffffff12;border:1px solid #f2c96b55;border-radius:999px;padding:.6rem .95rem;color:#e7dcf3;margin-bottom:1rem;font-size:.95rem;text-decoration:none}" +
    ".gtm-sec{border-bottom:1px solid #f2c96b33}.gtm-sec summary{list-style:none;display:flex;justify-content:space-between;align-items:center;padding:.85rem .2rem;font-family:Cinzel,Georgia,serif;font-weight:700;color:#ffe2a0;font-size:1.05rem;cursor:pointer}" +
    ".gtm-sec summary::-webkit-details-marker{display:none}.gtm-sec summary::after{content:'+';color:#f2c96b;font-size:1.3rem}.gtm-sec[open] summary::after{content:'−'}" +
    ".gtm-sec .itens{display:grid;grid-template-columns:1fr 1fr;gap:.4rem;padding:0 0 .9rem}.gtm-sec .itens a{color:#e7dcf3;text-decoration:none;font-size:.9rem;padding:.5rem .6rem;border-radius:.6rem;background:#ffffff0d;border:1px solid #ffffff14}" +
    ".gtm-sec .itens a.aqui{border-color:#f2c96b;color:#f2c96b}" +
    ".gtm-base{display:grid;gap:.6rem;margin-top:1.2rem}.gtm-base a{display:block;text-align:center;text-decoration:none;font-weight:800;border-radius:999px;padding:.75rem}" +
    ".gtm-base .c{color:#2a1245;background:linear-gradient(135deg,#ffe2a0,#f2c96b 55%,#d9a441)}.gtm-base .w{color:#d8ffe6;background:rgba(37,211,102,.16);border:1px solid rgba(37,211,102,.55)}" +
    /* o menu substitui o «‹ genialtarot.com» e a pesquisa do topo; o resto do topo (Entrar, som) fica onde estava */
    "html.gtm-on .topo .backlink,html.gtm-on .gtp-topo,html.gtm-on .voltar-barra .voltar,html.gtm-on a.voltar{display:none!important}html.gtm-on header.topo{min-height:0;padding:0}html.gtm-on body>header:has(>nav.container.nav){display:none}" +
    /* 28/11/2026 (o Portal, pedido dele): no telemóvel UMA faixa no topo (a da Black Friday, enquanto estiver ligada) e só a chamada
       «Tire as suas Dúvidas» a flutuar; a bolinha verde, a etiqueta da Loja e a bola −30% saem (a faixa já anuncia a promoção) */
    "@media (max-width:760px){body:has(.bf-faixa) #vip-faixa,html.gtm-on a.float-wa,html.gtm-on .dst-bola{display:none!important}}" +
    /* 28/11/2026 (pedido dele): «etiqueta reformulada e mais bonita a dizer Loja Online em todo o portal, para as pessoas entrarem rapidamente
       na loja». Substitui a etiqueta rosa vertical da margem (#loja-etq, vip-faixa.js), que tapava texto: um botão dourado na barra
       (verde-esmeralda, escolha dele 28/11 — contrasta com o roxo e o dourado) e, quando a barra sai do ecrã, a mesma pílula no canto de baixo à ESQUERDA (o direito é da chamada do WhatsApp). Fora da própria loja. */
    /* 16/12/2026 (ele: «deixa só um botão»): no telemóvel só flutua a Loja (na própria loja, o WhatsApp). «Entrar», o som e o
       «‹ genialtarot.com» ficam no topo e saem com a página; a etiqueta da notícia/prenda sai, e está no menu ☰. No computador não muda nada. */
    "@media (max-width:760px){#gtc-btn,body .som-fix,body .btn-som{position:absolute!important}html.gtm-on body .som-fix,html.gtm-on body .btn-som{top:6.6rem!important}html.gtm-on #gtc-btn{top:.42rem}html.gtm-on body .backlink{display:none!important}.dst-etq,.dst-flut{display:none!important}}" +
    /* 17/12/2026 (ele: «não está a aparecer o botão do WhatsApp em baixo nem a etiqueta lateral da loja»): voltam os dois. No telemóvel a etiqueta da margem substitui a pílula do canto; no computador fica tudo como estava (a etiqueta lateral é a do destaque.js) */
    "@media (max-width:760px){html.gtm-on #loja-etq{top:42%!important}}@media (min-width:761px){html.gtm-on #loja-etq{display:none!important}}" +
    ".gtm-loja,.gtm-lojaf{position:relative;overflow:hidden;display:inline-flex;align-items:center;gap:.4rem;flex:none;text-decoration:none;white-space:nowrap;font:800 .88rem/1 Inter,system-ui,sans-serif;color:#fff;text-shadow:0 1px 1px #0005;" +
    "background:linear-gradient(135deg,#5ef0b0,#13b47a 50%,#0a7a52);border:1px solid #c8ffe6;border-radius:999px;padding:.5rem .85rem .5rem .6rem;box-shadow:0 0 0 1px #0006,0 4px 16px #13b47a66,inset 0 1px 0 #fff6}" +
    ".gtm-loja b,.gtm-lojaf b{font-weight:800;color:#fff3b0}.gtm-loja .i,.gtm-lojaf .i{display:grid;place-items:center;width:1.55rem;height:1.55rem;border-radius:50%;background:#053a27;font-size:.85rem;box-shadow:0 0 8px #5ef0b0}" +
    ".gtm-loja::after,.gtm-lojaf::after{content:'';position:absolute;top:0;left:-60%;width:40%;height:100%;background:linear-gradient(100deg,transparent,#ffffffb0,transparent);transform:skewX(-20deg);animation:gtmBrilho 3.6s ease-in-out infinite}" +
    "@keyframes gtmBrilho{0%,62%{left:-60%}100%{left:140%}}" +
    ".gtm-loja:hover,.gtm-lojaf:hover{filter:brightness(1.07);transform:translateY(-1px)}.gtm-loja.aqui{outline:2px solid #c8ffe6;outline-offset:2px}" +
    ".gtm-lojaf{position:fixed;left:14px;bottom:18px;z-index:9989;font-size:.9rem;padding:.6rem 1rem .6rem .6rem;box-shadow:0 8px 24px #000a,0 0 0 1px #0a7a52,0 0 18px #13b47a88;opacity:0;transform:translateY(20px);pointer-events:none;transition:opacity .35s,transform .35s}" +
    ".gtm-lojaf.on{opacity:1;transform:none;pointer-events:auto}" +
    "@media (max-width:560px){.gtm-logo .gtm-nome{display:none}.gtm-barra .gtm-loja{font-size:.74rem;line-height:1.05;padding:.32rem .65rem .32rem .35rem;gap:.35rem}.gtm-barra .gtm-loja>span:last-child{display:flex;flex-direction:column}" +
    /* o «Entrar» (conta.js) é fixo e procura lugar à esquerda da 🔍: o botão da Loja deixa-lhe esse lugar livre */
    "body:has(#gtc-btn) .gtm-barra .gtm-radio{margin-right:3.05rem}html.gtm-on #gtc-btn{width:2.6rem;padding:0;gap:0;justify-content:center}html.gtm-on #gtc-btn span{display:none}html.gtm-on #gtc-btn svg{display:block}" +
    ".gtm-barra{gap:.38rem;padding:.55rem .55rem}.gtm-barra .gtm-radio{font-size:.74rem;line-height:1.05;padding:.32rem .6rem .32rem .35rem;gap:.35rem}.gtm-barra .gtm-radio>span:last-child{display:flex;flex-direction:column}}" +
    "@media (max-width:384px){.gtm-barra .gtm-loja .i{display:none}.gtm-barra .gtm-loja{padding-left:.6rem}}" +
    /* 17/12/2026 (ele: «ao lado do botão da loja, um botão para a página da Rádio Genial, bonito e ativo»): pulsa como um letreiro «no ar» */
    ".gtm-radio{position:relative;display:inline-flex;align-items:center;gap:.4rem;flex:none;text-decoration:none;white-space:nowrap;font:800 .88rem/1 Inter,system-ui,sans-serif;color:#fff;text-shadow:0 1px 1px #0006;background:linear-gradient(135deg,#ff6a7f,#d3163f 50%,#86092c);border:1px solid #ffd9a0;border-radius:999px;padding:.5rem .85rem .5rem .6rem;animation:gtmNoAr 1.9s ease-in-out infinite}" +
    ".gtm-radio b{font-weight:800;color:#ffe9a8}.gtm-radio .i{position:relative;display:grid;place-items:center;width:1.55rem;height:1.55rem;border-radius:50%;background:#3b0414;font-size:.85rem;box-shadow:0 0 8px #ff9aa8}.gtm-radio .i::after{content:'';position:absolute;right:-2px;top:-2px;width:.55rem;height:.55rem;border-radius:50%;background:#fff;box-shadow:0 0 0 2px #d3163f,0 0 8px #fff;animation:gtmLuz 1.2s steps(1) infinite}" +
    ".gtm-radio:hover{filter:brightness(1.1)}.gtm-radio.aqui{outline:2px solid #ffd9a0;outline-offset:2px}@keyframes gtmNoAr{0%,100%{box-shadow:0 0 0 1px #0006,0 0 5px 1px #ff4d6d66,inset 0 1px 0 #fff6}50%{box-shadow:0 0 0 1px #0006,0 0 18px 6px #ff4d6dcc,inset 0 1px 0 #fff6}}@keyframes gtmLuz{0%,55%{opacity:1}56%,100%{opacity:.25}}@media (prefers-reduced-motion:reduce){.gtm-radio,.gtm-radio .i::after{animation:none}}" +
    /* 17/12/2026 (ele): botão chamativo da Lista VIP ao lado da Rádio; no telemóvel a faixa está no fim da página desde 16/12 */
    /* 18/12/2026 (ele): «Revista Genial» ao lado do VIP, desenho do Fold, azul-turquesa (a cor que faltava nas duas faixas) */
    ".gtm-rev{display:inline-flex;align-items:center;gap:.35rem;flex:none;text-decoration:none;white-space:nowrap;font:800 .88rem/1 Inter,system-ui,sans-serif;color:#fff;text-shadow:0 1px 1px #0007;background:linear-gradient(135deg,#35c4d8,#087f9f 50%,#033f5c);border:1px solid #c4f6ff;border-radius:999px;padding:.2rem .85rem .2rem .5rem;box-shadow:0 0 0 1px #0006,0 0 9px 1px #35c4d877,inset 0 1px 0 #fff6}.gtm-rev b{font-weight:800;color:#ffe9a8}.gtm-rev img{display:block;flex:none;width:auto;height:1.95rem;filter:drop-shadow(0 1px 2px #0008)}.gtm-rev:hover{filter:brightness(1.1)}.gtm-rev.aqui{outline:2px solid #c4f6ff;outline-offset:2px}.gtm-links a[href='/revista']{display:none}" +   // a Revista já tem botão: sai do menu de texto e dá lugar ao «Entrar»
    "@media (max-width:560px){.gtm-barra .gtm-rev{font-size:.72rem;line-height:1.05;padding:.12rem .5rem .12rem .28rem;gap:.22rem;min-height:2.2rem;box-sizing:border-box}.gtm-barra .gtm-rev>span{display:flex;flex-direction:column}.gtm-barra .gtm-rev img{height:1.8rem}}@media (max-width:440px){.gtm-barra .gtm-esp{flex:1 1 0;min-width:0}.gtm-barra .gtm-radio .i{display:none}.gtm-barra .gtm-radio{padding-left:.5rem;padding-right:.5rem}}@media (max-width:400px){.gtm-barra .gtm-rev,.gtm-barra .gtm-vip,.gtm-barra .gtm-radio{font-size:.66rem}.gtm-barra .gtm-rev{padding:.1rem .36rem .1rem .2rem}.gtm-barra .gtm-rev img{height:1.5rem}.gtm-logo img{width:26px;height:26px}}" +
    ".gtm-vip{position:relative;overflow:hidden;display:inline-flex;align-items:center;gap:.35rem;flex:none;text-decoration:none;white-space:nowrap;font:900 .88rem/1 Inter,system-ui,sans-serif;color:#2a1245;background:linear-gradient(135deg,#fff6cf,#ffd257 45%,#e79a1c);border:1px solid #fff3c4;border-radius:999px;padding:.5rem .85rem .5rem .6rem;animation:gtmVip 1.7s ease-in-out infinite}.gtm-vip b{font-weight:900;color:#8a0f4e}.gtm-vip .i{font-size:1.15rem;animation:gtmCoroa 1.7s ease-in-out infinite}" +
    ".gtm-vip::after{content:'';position:absolute;top:0;left:-60%;width:40%;height:100%;background:linear-gradient(100deg,transparent,#ffffffd0,transparent);transform:skewX(-20deg);animation:gtmBrilho 3s ease-in-out infinite}.gtm-vip:hover{filter:brightness(1.07)}.gtm-vip.aqui{outline:2px solid #fff;outline-offset:2px}" +
    "@keyframes gtmVip{0%,100%{box-shadow:0 0 5px 1px #ffd25766}50%{box-shadow:0 0 18px 6px #ffd257cc}}@keyframes gtmCoroa{0%,100%{transform:rotate(-8deg)}50%{transform:rotate(8deg) scale(1.12)}}" +
    "@media (max-width:560px){.gtm-barra .gtm-vip{font-size:.72rem;line-height:1.05;padding:.32rem .5rem;gap:0;min-height:2.2rem}.gtm-barra .gtm-vip .i{display:none}.gtm-barra .gtm-vip>span:last-child{display:flex;flex-direction:column;align-items:center}}@media (max-width:440px){.gtm-barra{gap:.3rem;padding:.55rem .45rem}.gtm-barra .gtm-loja .i{display:none}.gtm-barra .gtm-loja{padding-left:.6rem}}@media (max-width:384px){.gtm-barra{gap:.22rem;padding:.55rem .3rem}.gtm-barra .gtm-bt{width:34px;min-width:0;height:34px;min-height:0;padding:0}html.gtm-on #gtc-btn{width:34px;min-width:0;height:34px;min-height:0;top:.66rem!important;right:80px!important}body:has(#gtc-btn) .gtm-barra .gtm-radio{margin-right:2.45rem}.gtm-barra .gtm-vip,.gtm-barra .gtm-radio,.gtm-barra .gtm-loja{padding-left:.42rem;padding-right:.42rem}}@media (max-width:400px){.gtm-barra .gtm-radio .i{width:.7rem;background:none;box-shadow:none;font-size:0}.gtm-barra .gtm-radio .i::after{position:static}}@media (prefers-reduced-motion:reduce){.gtm-vip,.gtm-vip .i,.gtm-vip::after{animation:none}}" +
    "@media (prefers-reduced-motion:reduce){.gtm-loja::after,.gtm-lojaf::after{animation:none;display:none}}";

  function monta() {
    if (document.querySelector(".gtm-barra")) return;
    var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
    var barra = document.createElement("header"); barra.className = "gtm-barra";
    barra.innerHTML = '<a class="gtm-logo" href="/" aria-label="Genial Tarot — início"><img src="/apple-touch-icon.png" alt="" width="32" height="32"><span class="gtm-nome">Genial Tarot</span></a>' +
      '<nav class="gtm-links" aria-label="Temas">' + TEMAS.map(function (t, i) { return '<a href="' + t[2] + '"' + (i === meu ? ' class="aqui"' : "") + ">" + (t[1] === "Revista" ? "📖 " : "") + esc(t[1]) + "</a>"; }).join("") + '</nav>' +
      '<span class="gtm-esp"></span><a class="gtm-vip' + (/^\/vip/.test(P) ? " aqui" : "") + '" href="/vip" aria-label="Entrar na Lista VIP, grátis"><span class="i">👑</span><span>VIP <b>Grátis</b></span></a><a class="gtm-rev' + (/^\/revista/.test(P) ? " aqui" : "") + '" href="/revista" aria-label="Revista Genial, a revista do mês"><img src="/revista-botao.webp" alt="" width="151" height="176"><span>Revista <b>Genial</b></span></a><a class="gtm-radio' + (/^\/radio/.test(P) ? " aqui" : "") + '" href="/radio" aria-label="Rádio Genial, no ar"><span class="i">🎙️</span><span>Rádio <b>Genial</b></span></a><a class="gtm-cons" href="/consulta-de-tarot-online">💬 Consulta</a>' +
      '<a class="gtm-bt" href="/pesquisa" aria-label="Pesquisar no site">🔍</a><a class="gtm-bt ham" href="#menu" role="button" aria-label="Abrir o menu" aria-expanded="false">☰</a>';
    // as faixas (Black Friday, Lista VIP) ficam POR CIMA do menu, como no resto do site: o menu entra antes do 1.º elemento da página
    var ref = document.body.firstElementChild;
    while (ref && ref.matches(".bf-faixa,#vip-faixa,script,style,noscript")) ref = ref.nextElementSibling;
    document.body.insertBefore(barra, ref);
    // «Início › Tema › Página» (o nome da página é o H1 dela)
    var h1 = document.querySelector("h1"), nome = h1 ? h1.textContent.replace(/\s+/g, " ").trim() : document.title.split(/[|·—:]/)[0].trim();
    var inicio = P === "/" || P === "/index";   // na página inicial não há «Início › …»
    var mig = document.createElement("nav"); mig.className = "gtm-migalhas"; mig.setAttribute("aria-label", "Onde está");
    mig.innerHTML = '<a href="/">Início</a> › ' + (meu >= 0 && TEMAS[meu][2] !== P ? '<a href="' + TEMAS[meu][2] + '">' + esc(TEMAS[meu][1]) + "</a> › " : "") + "<b>" + esc(nome.slice(0, 70)) + "</b>";
    if (!inicio) barra.parentNode.insertBefore(mig, barra.nextSibling);
    ["gtm-lugar", "gtm-lugar2"].forEach(function (i) { var l = document.getElementById(i); if (l) l.remove(); });   // 20/12/2026: o lugar que o worker.js guardou para a barra (sem saltos)
    // a gaveta
    var veu = document.createElement("div"); veu.className = "gtm-veu";
    var g = document.createElement("aside"); g.className = "gtm-gaveta"; g.setAttribute("aria-label", "Menu");
    g.innerHTML = '<div class="gtm-g-topo"><a class="gtm-logo" href="/"><img src="/apple-touch-icon.png" alt="" width="32" height="32">Genial Tarot</a><button class="gtm-bt fecha" type="button" aria-label="Fechar o menu">✕</button></div>' +
      '<a class="gtm-pesq" href="/pesquisa">🔍 Pesquisar no site…</a>' +
      TEMAS.map(function (t, i) {
        return '<details class="gtm-sec"' + (i === meu ? " open" : "") + "><summary>" + t[0] + " " + esc(t[1]) + '</summary><div class="itens">' +
          [["Ver tudo de " + t[1] + " ›", t[2]]].concat(t[3].filter(function (x) { return x[1] !== t[2]; })).map(function (x) { return '<a href="' + x[1] + '"' + (x[1] === P ? ' class="aqui"' : "") + ">" + esc(x[0]) + (x[1] === P ? " ✓" : "") + "</a>"; }).join("") + "</div></details>";
      }).join("") +
      '<div class="gtm-base"><a class="w" href="/noticias">📰 Notícia de hoje</a><a class="w" href="/vip">👑 Lista VIP grátis</a><a class="c" href="/loja">🛍️ Loja</a><a class="c" href="/consulta-de-tarot-online">💬 Marcar consulta</a><a class="w" href="https://wa.me/351914920427" target="_blank" rel="noopener">WhatsApp</a></div>';
    document.body.appendChild(veu); document.body.appendChild(g);
    var ham = barra.querySelector(".ham");
    function abre(s) { document.documentElement.classList.toggle("gtm-aberto", s); ham.setAttribute("aria-expanded", s ? "true" : "false"); }
    ham.addEventListener("click", function (e) { e.preventDefault(); abre(true); });
    g.querySelector(".fecha").addEventListener("click", function () { abre(false); });
    veu.addEventListener("click", function () { abre(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") abre(false); });
    document.documentElement.classList.add("gtm-on");
    if (!/^\/loja/.test(P) && matchMedia("(min-width:761px)").matches) {   // 17/12: no telemóvel a pílula deu lugar à etiqueta lateral (#loja-etq)
      var lf = document.createElement("a"); lf.className = "gtm-lojaf"; lf.href = "/loja"; lf.setAttribute("aria-label", "Loja Online");
      lf.innerHTML = '<span class="i">🛍️</span><span>Loja <b>Online</b></span>'; document.body.appendChild(lf);
      if ("IntersectionObserver" in window) new IntersectionObserver(function (e) { lf.classList.toggle("on", !e[0].isIntersecting); }).observe(barra);
    }
    // a etiqueta rosa «Loja Online» (vip-faixa.js, fixa à direita) desce para baixo da barra, senão tapa o 🔍 e o ☰
    function etiqueta() {
      var t = document.getElementById("loja-etq"); if (!t) return;
      var fundo = barra.getBoundingClientRect().bottom + (window.scrollY || 0) + 12;
      if (t.getBoundingClientRect().top < fundo) t.style.top = fundo + "px";
    }
    etiqueta(); setTimeout(etiqueta, 600); setTimeout(etiqueta, 2000);
    // o botão «Entrar» (conta.js) arruma-se de novo para não ficar por cima do 🔍 e do ☰
    setTimeout(function () { dispatchEvent(new Event("resize")); }, 50); setTimeout(function () { dispatchEvent(new Event("resize")); }, 1500);
  }
  if (document.body) monta(); else document.addEventListener("DOMContentLoaded", monta);
})();
/* 18/12/2026 (ele: «publica as duas faixas em todo o site»): faixa de baixo com Discos pedidos, Loja e WhatsApp, e esta barra presa no telemóvel (friso.js). Para tirar: apagar a linha seguinte. */
(function () { var f = document.createElement("script"); f.src = "/friso.js?v=4"; f.async = false; document.head.appendChild(f); })();
/* 18/12/2026 (ele): o botão «Loja Online» saiu da faixa de cima; está na de baixo (friso.js). */
