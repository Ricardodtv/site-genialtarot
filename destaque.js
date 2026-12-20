/* destaque.js — 13/11/2026, pedido dele (com captura): «gosto do destaque a aparecer assim … deveria aparecer em todo o site e estar visível
   quando a pessoa abre a página por 8 segundos, e este estilo de destaque pode ser usado no futuro para outras coisas».
   Um só componente para TODOS os destaques do site. Carregado pelo vivo.js em todas as páginas.
   · ao abrir a página: o cartão entra, fica 8 s (barrinha dourada a contar) e sai; fica um botão redondo no canto para o reabrir
   · o × fecha-o até fechar o separador (fica só o botão redondo)
   · na página inicial há também a versão grande, logo a seguir ao topo
   Para acrescentar um destaque novo: uma entrada em DESTAQUES (o 1.º que estiver activo é o que aparece).
   Para ver um destaque fora do dia: ?destaque=<id>  (a sexta-feira 13 aceita também ?sexta13=hoje|amanha) */
(function () {
  if (window.__destaque) return; window.__destaque = 1;
  { var gnt = document.createElement("script"); gnt.src = "/natal.js?v=1"; gnt.async = true; document.head.appendChild(gnt); }   // 20/12/2026 (ele): toque de Natal até 31/12 à meia-noite (natal.js desliga-se sozinho)
  if (/^\/(consultorio|o-teu-ceu|pagar)(\/|\.html|-sala|$)/.test(location.pathname)) return;
  var SEGUNDOS = 8;
  var agora = new Date(new Date().toLocaleString("en-US", { timeZone: "Europe/Lisbon" }));
  var dia = function (d) { return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2); };
  var hoje = dia(agora), amanhaD = new Date(agora); amanhaD.setDate(agora.getDate() + 1);
  var q = new URLSearchParams(location.search);

  var GATO = '<svg viewBox="0 0 120 120" aria-hidden="true"><defs><radialGradient id="dsl" cx="45%" cy="40%" r="60%"><stop offset="0" stop-color="#fff6dc"/><stop offset=".7" stop-color="#f3d58e"/><stop offset="1" stop-color="#c99a3f"/></radialGradient></defs>'
    + '<circle cx="60" cy="52" r="42" fill="url(#dsl)"/><path d="M38 116c-3-22 2-40 16-50l-4-20 13 11c4-1 8-1 12 0l13-11-4 20c14 10 19 28 16 50z" fill="#0b0408"/>'
    + '<ellipse class="dso" cx="57" cy="86" rx="3.5" ry="4.5" fill="#ffd34d"/><ellipse class="dso" cx="73" cy="86" rx="3.5" ry="4.5" fill="#ffd34d"/></svg>';

  /* ── a lista dos destaques ── cada um: id, activo() → true/false, titulo, texto, botao, link, arte (svg), e opcional pagina (onde NÃO aparece) */
  /* 27/11/2026 (ele): Black Friday −30% em tudo até domingo 23:59 — só com a promoção ligada no black-friday.js (todos os botões novos) */
  var ETIQ = '<svg viewBox="0 0 120 120" aria-hidden="true"><g transform="rotate(-12 60 60)"><path d="M60 6l9 12 15-4 2 15 15 5-6 14 10 12-13 8 1 15-15 1-6 14-14-6-13 9-8-13-15 1 1-15-13-8 10-12-6-14 15-5 2-15 15 4z" fill="#d81f2a" stroke="#ffd978" stroke-width="3"/>'
    + '<text x="60" y="58" text-anchor="middle" font-family="Cinzel,Georgia,serif" font-weight="900" font-size="30" fill="#fff">−30%</text>'
    + '<text x="60" y="80" text-anchor="middle" font-family="Inter,Arial,sans-serif" font-weight="800" font-size="11" letter-spacing="1" fill="#ffd978">BLACK FRIDAY</text></g></svg>';
  var DESTAQUES = [
    { id: "blackfriday", etiqueta: "Black <b>Friday</b>|🏷️", classe: "dst-bf", antes: "section.hero form.gtp", pagina: /^\/(loja|promo)(\.html)?$/,   // 27/11: nem na página do pack (/promo)
      activo: function () { return !!(window.BF && window.BF.ativo); },
      titulo: "Black Friday: −30% em tudo",
      texto: "Consultas, mapas, amuletos e cursos com 30% de desconto. Só até domingo à meia-noite.",
      botao: "Ver as ofertas →",
      link: "/loja?de=site&c=destaque-black-friday",
      arte: ETIQ, imagem: "/black-friday-2026.webp", imagemMini: "/black-friday-2026-mini.webp", marca: "%",
      fim: function () { return window.BF && window.BF.fim; } },   // 27/11 (ele): contagem decrescente por cima da imagem   // a imagem é a dele (27/11)
    /* 11/12/2026 (R-153, «aplica» dele): a prenda de Natal (/prenda-de-natal, «O Seu 2027» com cartão de oferta) — até 23/12,
       SÓ nas páginas da loja, dos signos e do 2027 (nas outras continua a novela/notícia). Vende-se a emoção de oferecer, sem promessas. */
    { id: "prenda", etiqueta: "Prenda <b>de Natal</b>|🎁", pagina: /^\/prenda-de-natal/,
      activo: function () { return hoje <= "2026-12-23" && /^\/(loja|o-seu-2027|signo\/|signos-do-zodiaco)|2027/.test(location.pathname); },
      titulo: "Ofereça o 2027 a quem gosta",
      texto: "O ano do signo dessa pessoa, mês a mês, com um cartão de oferta com o nome dela e a sua mensagem. 7 €, chega por email.",
      botao: "Escolher a prenda →",
      link: "/prenda-de-natal?de=site&c=destaque-prenda",
      imagem: "/prenda-de-natal-mini.webp", imagemMini: "/prenda-de-natal-mini.webp", marca: "🎁" },
    /* 10/12/2026 (ele): «deve estar a novela em destaque na primeira página» — A Carta da Torre, novela do Tarot (estreia 10/12, ep. novo às 19h).
       Fica à frente da loja até ao fim da série (ep. 5); depois trocar a data. Não aparece na própria página da novela. */
    { id: "novela", etiqueta: "Novela <b>do Tarot</b>|🎭", pagina: /^\/novelas/,
      activo: function () { return false; },   // 16/12 (ele): «retira a novela do destaque e na etiqueta lateral coloca a loja online» · antes: 10/12 (ele): a 11/12 à frente da notícia da manhã; nos outros dias a notícia (manhã) ganha
      titulo: "A Carta da Torre · a novela do Tarot",
      texto: "Uma mensagem que não era para ela. Uma consulta urgente. Veja o episódio 1 e um novo todos os dias às 19h.",
      botao: "Ver a novela →",
      link: "/novelas/a-carta-da-torre?de=site&c=destaque-novela",
      imagem: "/novela-a-carta-da-torre-mini.webp", imagemMini: "/novela-a-carta-da-torre-mini.webp", marca: "🎭" },
    /* 10/12/2026 (ele): «quero que essa notícia da manhã apareça pela manhã apenas no destaque do site, onde está a aparecer
       agora o destaque da revista, em baixo do lado esquerdo». A notícia das 08:50 (~/noticias-site/gerar.py) fica no canto
       desde que sai até às 13:00 de Lisboa; depois volta o destaque que estiver por baixo. Os dados vêm de /noticias/lista.json
       (o 1.º é o mais recente) e só contam se forem a edição da manhã DE HOJE. Só o canto: não ocupa o topo da página inicial. */
    { id: "noticia", etiqueta: "Notícia <b>de hoje</b>|📰", pagina: /^\/noticias/, semGrande: true,
      activo: function () { return !!NOT; },
      titulo: function () { return NOT.evento ? "Hoje: " + NOT.evento : NOT.titulo; },
      texto: function () { var m = /\. ([^.]+) em alta\./.exec(NOT.desc || ""); return "A notícia da manhã: o céu de hoje e os 12 signos." + (m ? " Em alta: " + m[1] + "." : ""); },
      botao: "Ler a notícia →",
      link: function () { return "/noticias/" + NOT.slug + "?de=site&c=destaque-noticia"; },
      imagem: function () { return "/noticias/" + NOT.slug + ".jpg"; }, marca: "☀" },
    /* 27/11/2026 (ele): a Revista do mês (revista-gerar.py, sai sozinha no dia 1) — em destaque do dia 1 ao dia 10 de cada mês.
       Nunca na própria revista. Liga sozinho a 01/12/2026 (a Black Friday acaba a 29/11). */
    { id: "revista", etiqueta: "Revista <b>do mês</b>|📖", pagina: /^\/revista/,
      // 27/11 (ele): a edição do mês seguinte sai 3 dias antes do fim do mês → o canto mostra-a desde aí até ao dia 10
      alvo: function () { var a = new Date(agora); a.setDate(a.getDate() + 3); return a; },
      activo: function () { return false; /* 10/12 (ele): «em vez de ter a revista do mês na etiqueta coloca a loja online» */ var a = this.alvo(); return hoje >= "2026-11-30" && (a.getMonth() !== agora.getMonth() || agora.getDate() <= 10); },
      titulo: function () { return "Já saiu a Revista de " + ["Janeiro","Fevereiro","Março","Abril","Maio","Junho","Julho","Agosto","Setembro","Outubro","Novembro","Dezembro"][this.alvo().getMonth()]; },
      texto: "As luas, o céu do mês, os 12 signos, o seu Mês Pessoal e a carta do Mestre. Folheie como uma revista.",
      botao: "Abrir a revista →",
      link: function () { var a = this.alvo(); return "/revista-" + ["janeiro","fevereiro","marco","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"][a.getMonth()] + "-" + a.getFullYear() + "?de=site&c=destaque-revista"; },
      imagem: "/revista-capa-mini.webp", imagemMini: "/revista-capa-mini.webp", bola: "/revista-capa-bola.webp", marca: "N.º" },
    { id: "sexta13", etiqueta: "Sexta-feira <b>13</b>|🐈‍⬛", pagina: /^\/sexta-feira-13(\.html)?$/,
      activo: function () {
        var f = q.get("sexta13"); if (f === "hoje" || f === "amanha") { this.modo = f; return true; }
        if (agora.getDate() === 13 && agora.getDay() === 5) { this.modo = "hoje"; return true; }
        if (amanhaD.getDate() === 13 && amanhaD.getDay() === 5) { this.modo = "amanha"; return true; }
        return false;
      },
      titulo: function () { return this.modo === "hoje" ? "Hoje é Sexta-feira 13" : "Amanhã é Sexta-feira 13"; },
      texto: function () { return this.modo === "hoje" ? "O dia mais misterioso do calendário chegou. Descubra a origem do medo e como virar a sorte a seu favor."
                                                      : "Prepare-se para o dia mais misterioso do calendário: a origem, as lendas e como virar a sorte."; },
      botao: "Descobrir o mistério →",
      link: function () { return "/sexta-feira-13?de=site&c=destaque-" + this.modo; },
      arte: GATO, marca: "13" }
    /* 10/12/2026 (ele): «em vez de ter a revista do mês na etiqueta coloca a loja online». Fica sempre (menos na própria loja). */
    ,{ id: "loja", etiqueta: "Loja <b>Online</b>|🛍️", pagina: /^\/(loja|pagar)(\.html)?$/,
      activo: function () { return true; },
      titulo: "Loja Online do Mestre Alberto",
      texto: "Baralhos, mapas, estudos e consultas: tudo o que o Mestre preparou para si, num só lugar.",
      botao: "Entrar na loja →",
      link: "/loja?de=site&c=destaque-loja",
      imagem: "/loja-portal-mini.webp", imagemMini: "/loja-portal-mini.webp", marca: "🛍", semGrande: true }
    /* 30/11/2026 (ele): o círculo em baixo à esquerda tem de estar SEMPRE a destacar algo do site, com uma imagem vistosa do tema.
       Este é o de reserva: aparece só quando nenhum dos de cima está activo (é o último da lista). Trocar à vontade. */
    ,{ id: "mapas78", etiqueta: "78 <b>Mapas</b>|🃏", pagina: /^\/(leia-o-tarot-sem-decorar|loja)(\.html)?$/,
      activo: function () { return true; },
      titulo: "Leia o Tarot Sem Decorar",
      texto: "Os 78 mapas das cartas do Mestre Alberto: cada carta num mapa para ler e imprimir. PDF a 14,90 €.",
      botao: "Ver os 78 mapas →",
      link: "/leia-o-tarot-sem-decorar?de=site&c=destaque-mapas78",
      imagem: "/mapas-78-loja-mini.webp", imagemMini: "/mapas-78-loja-mini.webp", bola: "/mapas-78-bola.webp", marca: "78", semGrande: true }
    /* exemplo para o futuro:
    ,{ id: "natal", activo: function () { return hoje >= "2026-12-20" && hoje <= "2026-12-25"; }, titulo: "…", texto: "…", botao: "Ver →", link: "/…", arte: "<svg…>" } */
  ];
  var val = function (x, d) { return typeof x === "function" ? x.call(d) : x; };
  var D = null, NOT = null;
  function escolher() {
  for (var i = 0; i < DESTAQUES.length; i++) {
    var d = DESTAQUES[i];
    if (d.pagina && d.pagina.test(location.pathname)) continue;
    if (d.id === "noticia" && !NOT) continue;   // ?destaque=noticia sem notícia de hoje não tem o que mostrar
    if (q.get("destaque") === d.id || d.activo()) { if (q.get("destaque") === d.id && !d.modo) d.modo = "hoje"; D = d; break; }
  }
  if (!D) return;
  var inicio = location.pathname === "/" || /^\/index(\.html)?$/.test(location.pathname);
  /* 10/12/2026 (ele): «quero o botão pendurado do lado direito, como já tivemos, assim não fica nada sobreposto» — o cartão
     deixou de abrir sozinho (tapava os botões dos signos): fica só a etiqueta pendurada na borda direita; o cartão abre ao carregar. */
  var fechado = true;

  var css = ''
    + '.dst{font-family:Inter,system-ui,sans-serif;color:#f6eef4;text-decoration:none;display:flex;align-items:center;gap:1rem;box-sizing:border-box;'
    + 'background:radial-gradient(ellipse at 15% 0%,#5c1748 0%,#2a0a24 45%,#12050f 100%);border:1px solid rgba(255,217,120,.45);box-shadow:0 0 0 1px rgba(255,217,120,.15),0 18px 50px -10px rgba(160,40,110,.7)}'
    + '.dst svg{flex:none;filter:drop-shadow(0 0 14px rgba(255,215,120,.55))}'
    + '.dst .dt{font-family:Cinzel,"Cormorant Garamond",Georgia,serif;font-weight:900;color:#ffd978;letter-spacing:.02em;line-height:1.1;display:block}'
    + '.dst .dp{display:block;color:#e6d3e0;line-height:1.4}'
    + '.dst .db{display:inline-block;margin-top:.55rem;padding:.5rem 1.1rem;border-radius:999px;font-weight:800;color:#2a0c18;background:linear-gradient(135deg,#ffe9a6,#e2a93a);animation:dstp 1.8s ease-out infinite}'
    + '.dso{animation:dstpi 4.5s infinite;transform-box:fill-box;transform-origin:center}'
    + '@keyframes dstpi{0%,46%,50%,100%{transform:scaleY(1)}48%{transform:scaleY(.1)}}'
    + '@keyframes dstp{0%{box-shadow:0 0 0 0 rgba(255,215,120,.7)}80%,100%{box-shadow:0 0 0 12px rgba(255,215,120,0)}}'
    + '.dst-grande{position:relative;width:min(60rem,calc(100% - 2rem));margin:1.2rem auto 1.6rem;border-radius:1.5rem;padding:1.2rem 1.6rem;overflow:hidden}'
    + '.dst-grande svg{width:8.5rem;height:8.5rem}.dst-grande .dt{font-size:clamp(1.5rem,4.4vw,2.4rem)}.dst-grande .dp{font-size:1.02rem;margin-top:.35rem}'
    + '.dst-grande .dn{position:absolute;right:-.5rem;bottom:-2.6rem;font:900 9rem/1 Cinzel,serif;color:rgba(255,217,120,.09);pointer-events:none}'
    + '.dst-flut{position:fixed;right:3.3rem;top:36%;transform:translateY(-50%);z-index:9998;width:min(23rem,calc(100% - 2rem));border-radius:1.2rem;padding:.8rem 2.2rem 1rem .8rem;overflow:hidden;'
    + 'transition:transform .55s cubic-bezier(.5,0,.75,0),opacity .55s;animation:dste .6s ease-out}'
    + '.dst-flut.sai{transform:translate(140%,-50%);opacity:0;pointer-events:none}'
    + '.dst-flut svg{width:4.4rem;height:4.4rem}.dst-flut .dt{font-size:1.12rem}.dst-flut .dp{font-size:.84rem;margin-top:.2rem}.dst-flut .db{font-size:.85rem;padding:.4rem .9rem;margin-top:.4rem}'
    + '.dst-flut .dtempo{position:absolute;left:0;bottom:0;height:4px;width:100%;background:linear-gradient(90deg,#ffe9a6,#e2a93a);transform-origin:left;animation:dstt ' + SEGUNDOS + 's linear forwards}'
    + '.dst-flut:hover .dtempo{animation-play-state:paused}'
    + '@keyframes dstt{from{transform:scaleX(1)}to{transform:scaleX(0)}}'
    + '.dstx{position:absolute;right:.3rem;top:.3rem;width:28px;height:28px;border:0;border-radius:50%;background:transparent;color:#fff;opacity:.65;font-size:17px;cursor:pointer}'
    + '.dst-bola{position:fixed;left:1rem;bottom:1rem;z-index:9998;width:58px;height:58px;border-radius:50%;padding:0;cursor:pointer;display:grid;place-items:center;'
    + 'background:radial-gradient(circle at 30% 20%,#5c1748,#12050f);border:1.5px solid rgba(255,217,120,.7);box-shadow:0 8px 26px -6px rgba(160,40,110,.9);transform:scale(0);transition:transform .35s cubic-bezier(.3,1.6,.6,1)}'
    + '.dst-bola.ve{transform:scale(1);animation:dstp 2.4s ease-out infinite}'
    + '.dst-bola svg{width:46px;height:46px}'
    + '.dst-bola.dst-bola-img{width:74px;height:74px;border:2px solid #ffd978;box-shadow:0 0 0 3px rgba(255,217,120,.18),0 10px 30px -6px rgba(190,90,255,.9)}'
    + '.dst-bola.dst-bola-img img{width:100%;height:100%;border-radius:50%;object-fit:cover;display:block}'
    + '.dst-bola.dst-bola-img b{right:-2px;top:-2px}'
    + '.dst-bola b{position:absolute;right:-4px;top:-4px;min-width:22px;height:22px;border-radius:11px;background:linear-gradient(135deg,#ffe9a6,#e2a93a);color:#2a0c18;font:900 11px/22px Cinzel,serif;text-align:center}'
    + '@keyframes dste{from{transform:translate(120%,-50%);opacity:0}to{transform:translateY(-50%);opacity:1}}'
    /* 10/12/2026: a etiqueta pendurada na borda direita (no estilo da antiga «Loja Online» vertical) */
    + '.dst-etq{position:fixed;right:0;top:36%;z-index:9998;border:0;padding:0;background:none;cursor:pointer;transform:translate(110%,-50%);transition:transform .45s cubic-bezier(.3,1.4,.6,1)}'
    + '.dst-etq.ve{transform:translate(0,-50%)}'
    + '.dst-etq .ec{position:relative;display:flex;flex-direction:column;align-items:center;gap:.4rem;padding:1.6rem .45rem .8rem;border-radius:10px 0 0 10px;'
    + 'background:linear-gradient(180deg,#6d1f8f,#3b0f5c);border:1.5px solid #ffd978;border-right:0;box-shadow:0 0 0 1px rgba(255,217,120,.25),-6px 8px 24px -6px rgba(160,60,220,.8);'
    + 'color:#fff;font:800 13px/1.1 Inter,system-ui,sans-serif;letter-spacing:.04em;animation:dstbal 3.2s ease-in-out infinite;transform-origin:50% 0}'
    + '.dst-etq .ef{position:absolute;top:9px;left:50%;width:8px;height:8px;margin-left:-4px;border-radius:50%;background:#2a0b40;box-shadow:inset 0 0 0 1.5px #ffd978}'
    + '.dst-etq .efio{position:absolute;top:-14px;left:50%;width:2px;height:26px;margin-left:-1px;background:linear-gradient(0deg,#ffd978,transparent);border-radius:2px}'
    + '.dst-etq .et{writing-mode:vertical-rl;text-orientation:mixed;white-space:nowrap}'
    + '.dst-etq .ei{font-size:17px;filter:drop-shadow(0 0 4px rgba(255,220,140,.8))}'
    + '.dst-etq b{color:#ffe28c}'
    + '@keyframes dstbal{0%,100%{transform:rotate(0)}50%{transform:rotate(-2.5deg)}}'
    + '@media (max-width:560px){.dst-grande{flex-direction:column;text-align:center}.dst-grande svg{width:6.5rem;height:6.5rem}}'
    + '.dst.dst-bf,.dst-bola.dst-bf{background:radial-gradient(ellipse at 15% 0%,#4a1470 0%,#1c0630 45%,#07010d 100%);box-shadow:0 0 0 1px rgba(255,217,120,.2),0 18px 50px -10px rgba(170,60,255,.7)}'
    + '.dst .dst-img{flex:none;display:block;border-radius:.9rem;border:1px solid rgba(255,217,120,.5);box-shadow:0 0 18px rgba(190,90,255,.55)}'
    + '.dst-grande .dst-img{width:min(24rem,42%);height:auto}.dst-flut .dst-img{width:6.5rem;height:auto;border-radius:.6rem}'
    + '@media (max-width:560px){.dst-grande .dst-img{width:100%}}'
    + '.dst-grande.dst-bf{animation:dstbf 1.7s ease-in-out infinite;border:2px solid #ffd978;text-align:left}'
    + '@keyframes dstbf{0%,100%{transform:scale(1);box-shadow:0 0 0 0 rgba(216,31,42,.75),0 18px 50px -10px rgba(216,31,42,.7)}50%{transform:scale(1.015);box-shadow:0 0 0 14px rgba(216,31,42,0),0 18px 60px -6px rgba(255,120,60,.85)}}'
    + '.dst-cxi{position:relative;flex:none;display:block;line-height:0}.dst-grande .dst-cxi{width:min(24rem,42%)}.dst-grande .dst-cxi .dst-img{width:100%}'
    + '.dst-cd{position:absolute;left:50%;top:.6rem;transform:translateX(-50%);white-space:nowrap;line-height:1.15;text-align:center;padding:.35rem .9rem;border-radius:.8rem;'
    + 'background:rgba(10,2,16,.82);border:1.5px solid #ffd978;box-shadow:0 0 18px rgba(216,31,42,.75);color:#ffe9a6;font:700 1rem/1.15 Inter,system-ui,sans-serif;font-variant-numeric:tabular-nums}'
    + '.dst-cd small{display:block;font-size:.62rem;letter-spacing:.14em;text-transform:uppercase;color:#ff8a8a;font-weight:800}'
    + '.dst-cd b{font-family:Cinzel,Georgia,serif;font-size:1.35em;font-weight:900;color:#fff}'
    + '.dst-flut .dst-cd{top:auto;bottom:.25rem;padding:.1rem .35rem;font-size:.6rem;border-width:1px;border-radius:.4rem}'
    + '@media (max-width:560px){.dst-grande .dst-cxi{width:100%}}'
    /* 10/12: no telemóvel a etiqueta aparece (pedido dele); mais estreita e o cartão cabe no ecrã */
    + '@media (max-width:760px){.dst-etq .ec{padding:1.3rem .3rem .65rem;font-size:.78rem}.dst-etq .ei{font-size:14px}.dst-flut{right:2.6rem;width:calc(100% - 3.4rem);max-width:23rem}}'
    + '@media (prefers-reduced-motion:reduce){.dst *,.dst,.dst-bola,.dst-etq .ec{animation:none!important;transition:none!important}}';

  function conteudo(grande) {
    var arte = D.imagem ? '<img class="dst-img" alt="" src="' + (grande ? val(D.imagem, D) : val(D.imagemMini || D.imagem, D)) + '">' : D.arte;
    if (D.imagem && D.fim && val(D.fim, D)) arte = '<span class="dst-cxi">' + arte + '<span class="dst-cd" aria-label="Tempo até ao fim">'
      + (grande ? '<small>Termina em</small>' : '') + '<span class="dst-cdt">' + contagem() + '</span></span></span>';
    return arte + '<span><span class="dt">' + val(D.titulo, D) + '</span><span class="dp">' + val(D.texto, D) + '</span><span class="db">' + D.botao + '</span></span>';
  }
  function contagem() {
    var s = Math.max(0, Math.floor((val(D.fim, D) - Date.now()) / 1000)), d = Math.floor(s / 86400), h = Math.floor(s % 86400 / 3600), m = Math.floor(s % 3600 / 60), x = s % 60;
    var z = function (n) { return ("0" + n).slice(-2); };
    return (d ? '<b>' + d + '</b>d ' : '') + '<b>' + z(h) + '</b>h <b>' + z(m) + '</b>m <b>' + z(x) + '</b>s';
  }
  function montar() {
    if (document.querySelector(".dst-flut,.dst-bola")) return;
    if (D.fim && val(D.fim, D)) setInterval(function () {
      var c = contagem(); Array.prototype.forEach.call(document.querySelectorAll(".dst-cdt"), function (e) { e.innerHTML = c; });
    }, 1000);
    var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
    var link = val(D.link, D);
    if (inicio && !D.semGrande) {   // 30/11: o de reserva não ocupa o topo da página inicial
      var g = document.createElement("a"); g.href = link; g.className = "dst dst-grande" + (D.classe ? " " + D.classe : "");
      g.innerHTML = conteudo(true) + (D.marca ? '<span class="dn" aria-hidden="true">' + D.marca + '</span>' : "");
      var heroi = document.querySelector("section.hero"), ant = D.antes && document.querySelector(D.antes);
      if (ant && ant.parentNode) ant.parentNode.insertBefore(g, ant);   // 27/11: a Black Friday vai acima da pesquisa, à vista logo ao abrir
      else if (heroi && heroi.parentNode) heroi.parentNode.insertBefore(g, heroi.nextSibling); else document.body.insertBefore(g, document.body.firstChild);
    }
    var f = document.createElement("a"); f.href = link; f.className = "dst dst-flut" + (D.classe ? " " + D.classe : "") + (fechado ? " sai" : "");
    f.innerHTML = conteudo() + '<button class="dstx" aria-label="Fechar">×</button><span class="dtempo"></span>';
    // 10/12/2026 (ele): em vez da bola no canto de baixo à esquerda, uma etiqueta pendurada na borda direita
    var b = document.createElement("button"); b.className = "dst-etq"; b.setAttribute("aria-label", val(D.titulo, D));
    var et = (D.etiqueta || "Destaque").split("|");
    b.innerHTML = '<span class="ec"><span class="efio"></span><span class="ef"></span><span class="ei">' + (et[1] || "✦") + '</span><span class="et">' + et[0] + '</span></span>';
    document.body.appendChild(f); document.body.appendChild(b);
    // 11/12/2026 (ele: «põe também na página inicial»): enquanto a novela do Tarot estiver no ar, a página inicial leva
    // SEMPRE o cartão grande dela por baixo dos três botões, mesmo quando o destaque do momento é outro (a notícia da manhã).
    var NV = null; for (var k = 0; k < DESTAQUES.length; k++) if (DESTAQUES[k] && DESTAQUES[k].id === "novela") NV = DESTAQUES[k];
    var mdv = document.getElementById("meudia");
    if (inicio && NV && D === NV && mdv && mdv.parentNode) { var gx = document.querySelector("a.dst-grande"); if (gx) { gx.classList.add("dst-novela-casa"); mdv.parentNode.insertBefore(gx, mdv); } }
    if (false /* 16/12 (ele): novela fora do destaque */ && inicio && NV && D !== NV && !document.querySelector(".dst-novela-casa")) {
      var D0 = D; D = NV; var gn = document.createElement("a"); gn.href = val(NV.link, NV).replace("destaque-novela", "casa-novela");
      gn.className = "dst dst-grande dst-novela-casa"; gn.innerHTML = conteudo(true) + '<span class="dn" aria-hidden="true">🎭</span>'; D = D0;
      var md = document.getElementById("meudia");
      if (md && md.parentNode) md.parentNode.insertBefore(gn, md); else { var hr = document.querySelector("section.hero"); if (hr && hr.parentNode) hr.parentNode.insertBefore(gn, hr.nextSibling); }
    }
    // 11/12/2026 (ele: «por baixo do destaque da novela coloca a revista também em destaque»): cartão grande da revista do mês
    var RV = null; for (var k2 = 0; k2 < DESTAQUES.length; k2++) if (DESTAQUES[k2] && DESTAQUES[k2].id === "revista") RV = DESTAQUES[k2];
    var nvc = document.querySelector(".dst-novela-casa");
    var anc = nvc || document.querySelector(".gtc") || document.getElementById("portal") || document.getElementById("meudia");   // 18/12: a revista fica antes da Rádio e do portal
      // 16/12: sem a novela, a revista fica no lugar dela
    if (inicio && RV && anc && anc.parentNode && !document.querySelector(".dst-revista-casa")) {
      var R2 = Object.create(RV); R2.titulo = function () { return "Revista Genial de " + ["Janeiro","Fevereiro","Março","Abril","Maio","Junho","Julho","Agosto","Setembro","Outubro","Novembro","Dezembro"][agora.getMonth()]; };
      R2.alvo = function () { return agora; }; R2.imagem = "/revista-casa.webp"; R2.fim = null;
      R2.texto = "As luas, o céu do mês, os 12 signos e o seu Mês Pessoal. Folheie como uma revista, é grátis.";
      var D1 = D; D = R2; var gr = document.createElement("a"); gr.href = val(R2.link, R2).replace("destaque-revista", "casa-revista");
      gr.className = "dst dst-grande dst-revista-casa"; gr.innerHTML = conteudo(true) + '<span class="dn" aria-hidden="true">📖</span>'; D = D1;
      var fundo = document.getElementById("revista-fundo");   // 18/12 (ele): a revista no fundo da página
      if (fundo) fundo.appendChild(gr); else anc.parentNode.insertBefore(gr, nvc ? nvc.nextSibling : anc);
    }
    var temp = null;
    function esconde() { clearTimeout(temp); f.classList.add("sai"); setTimeout(function () { b.classList.add("ve"); }, 350); }
    function mostra() {
      b.classList.remove("ve"); f.classList.remove("sai");
      var t = f.querySelector(".dtempo"); t.style.animation = "none"; void t.offsetWidth; t.style.animation = "";
      clearTimeout(temp); temp = setTimeout(esconde, SEGUNDOS * 1000);
    }
    var pausado = 0;
    f.addEventListener("mouseenter", function () { clearTimeout(temp); pausado = 1; });
    f.addEventListener("mouseleave", function () { if (pausado) { pausado = 0; temp = setTimeout(esconde, 2500); } });
    f.querySelector(".dstx").addEventListener("click", function (e) {
      e.preventDefault(); e.stopPropagation(); esconde(); try { sessionStorage.setItem("dst-fechado-" + D.id, "1"); } catch (er) {}
    });
    b.addEventListener("click", mostra);
    if (fechado) b.classList.add("ve"); else temp = setTimeout(esconde, SEGUNDOS * 1000);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", montar); else montar();
  }
  // 10/12/2026: de manhã (até às 13:00 de Lisboa) vai-se ver se já saiu a notícia de hoje; se não, segue como antes
  var manha = agora.getHours() < 13 || q.get("destaque") === "noticia";
  if (!manha || /^\/noticias/.test(location.pathname) || !window.fetch) { escolher(); return; }
  var feito = 0, seguir = function () { if (!feito) { feito = 1; escolher(); } };
  setTimeout(seguir, 2500);
  fetch("/noticias/lista.json", { cache: "no-cache" }).then(function (r) { return r.json(); }).then(function (l) {
    var n = l && l[0];
    if (n && (n.slug === hoje + "-manha" || (q.get("destaque") === "noticia" && /-manha$/.test(n.slug)))) NOT = n;
  }).catch(function () {}).then(seguir);
})();
