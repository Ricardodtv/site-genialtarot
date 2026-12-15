/* oferta-contexto.js — carregado pelo vivo.js em todas as páginas.
   11/12/2026 — R-158 ponto 1, pedido dele («implementa tudo»): «a oferta onde o cliente já está».
   Um cartão discreto no fim do texto, com o produto que combina com a página que a pessoa está a ler
   (carta → pergunta escrita, horóscopo → consulta, pêndulo → consulta de pêndulo, rezas → vela guia,
   aniversários/signo → revolução solar, compatibilidade → mapa do amor, sonhos → pergunta escrita).
   Sem promessas: só o convite. Não aparece em páginas de produto/loja/pagamento nem se a página já liga ao produto. */
(function () {
  if (window.__ofertaContexto) return; window.__ofertaContexto = 1;
  var p = location.pathname.replace(/\.html$/, "").replace(/\/$/, "") || "/";
  if (/^\/(loja|pagar|promo|consultorio|o-teu-ceu|vip|prenda-de-natal|o-seu-2027|o-signo-do-seu-filho|previsao-3-meses|mapa-amor|revolucao-solar|tarot-semestral|numerologia-2027|mapa-astral|leia-o-tarot-sem-decorar|tarot-a-mesa|novelas)(\/|$)/.test(p) || p === "/") return;
  var WA = "https://wa.me/351914920427?text=";
  var wa = function (t) { return WA + encodeURIComponent(t + " (vi a página genialtarot.com" + p + ")"); };
  var R = [
    [/^\/(arcano-|arcanos|carta-de-tarot|tarot-dos-gatos|[a-z]+-no-tarot$|baralho-cigano-)/, "🃏", "E para si, o que diz esta carta?",
      "Faça a sua pergunta e o Mestre Alberto tira as cartas só para si e responde por escrito.", "Pergunta por escrito · 25 €", wa("Olá Mestre Alberto, queria fazer uma pergunta por escrito")],
    [/^\/(sonho|sonhos|pesadelos)(\/|$)/, "🌙", "Este sonho não lhe sai da cabeça?",
      "Conte-o ao Mestre Alberto: ele tira as cartas sobre o que o sonho lhe está a mostrar e responde por escrito.", "Pergunta por escrito · 25 €", wa("Olá Mestre Alberto, tive um sonho e queria fazer uma pergunta por escrito")],
    [/^\/(horoscopo-de-amanha|horoscopo-do-dia|horoscopo-semanal|amor-do-dia)/, "🔮", "O horóscopo fala do signo. A sua vida é só sua.",
      "Para uma resposta só para si, fale com o Mestre Alberto numa consulta por videochamada.", "Consulta de 30 minutos · 65 €", wa("Olá Mestre Alberto, queria marcar uma consulta de 30 minutos")],
    [/(pendulo)/, "🪬", "Prefere que seja o Mestre a usar o pêndulo?",
      "Numa consulta de pêndulo, o Mestre Alberto responde às suas perguntas de sim ou não, em direto.", "Consulta de pêndulo · 40 €", wa("Olá Mestre Alberto, queria marcar uma consulta de pêndulo")],
    [/^\/(rezas|reza-|oracao|benzimentos|salmos|novena)/, "🕯️", "Quer que se reze também por si?",
      "O Mestre Alberto acende uma vela com o seu nome e faz a oração de proteção por si.", "Vela Guia, Oração e Proteção", wa("Olá Mestre Alberto, queria a Vela Guia, Oração e Proteção")],
    [/^\/(aniversarios|signo\/|decanatos-)/, "☀️", "O seu ano, de aniversário a aniversário",
      "A Revolução Solar mostra os temas do seu ano pessoal, a partir do céu do dia em que faz anos.", "Revolução Solar · 10 €", "/revolucao-solar"],
    [/^\/compatibilidade/, "💗", "E no seu caso, porque é que o amor se repete?",
      "O Mapa do Amor e da Sedução lê o seu mapa de nascimento: como ama, o que procura num par e onde se repete.", "Mapa do Amor · 10 €", "/mapa-amor"]
  ];
  var o = null;
  for (var i = 0; i < R.length; i++) if (R[i][0].test(p)) { o = R[i]; break; }
  if (!o) return;
  var poe = function () {
    if (document.getElementById("oferta-contexto")) return;
    if (o[5].charAt(0) === "/" && document.querySelector('main a[href="' + o[5] + '"], .caixa a[href="' + o[5] + '"]')) return;
    var antes = document.querySelector("aside.gt-casa") || document.querySelector("footer");
    if (!antes) return;
    var st = document.createElement("style");
    st.textContent = "#oferta-contexto{max-width:760px;margin:2rem auto;padding:1.2rem 1.4rem;border-radius:18px;text-align:center;position:relative;z-index:1;" +
      "background:linear-gradient(160deg,rgba(242,201,107,.14),rgba(142,90,216,.16));border:1px solid rgba(242,201,107,.55);color:#f7f0fb;font-family:inherit}" +
      "#oferta-contexto .oc-i{font-size:1.8rem;line-height:1}#oferta-contexto .oc-t{font-family:Cinzel,Georgia,serif;font-size:1.2rem;color:#ffe2a0;margin:.4rem 0 .3rem}" +
      "#oferta-contexto p{margin:0 auto .9rem;max-width:34rem;color:#e7dcf3;line-height:1.5}" +
      "#oferta-contexto a{display:inline-block;padding:.75rem 1.4rem;border-radius:999px;font-weight:800;text-decoration:none;color:#2a1245;background:linear-gradient(135deg,#fff1c7,#f2c96b 55%,#d9a441);box-shadow:0 8px 22px rgba(242,201,107,.35)}";
    var d = document.createElement("section");
    d.id = "oferta-contexto";
    var ext = o[5].charAt(0) !== "/";
    d.innerHTML = '<div class="oc-i" aria-hidden="true">' + o[1] + '</div><div class="oc-t"></div><p></p><a></a>';
    d.querySelector(".oc-t").textContent = o[2];
    d.querySelector("p").textContent = o[3];
    var a = d.querySelector("a"); a.textContent = o[4]; a.href = o[5];
    if (ext) { a.target = "_blank"; a.rel = "noopener"; }
    antes.parentNode.insertBefore(st, antes);
    antes.parentNode.insertBefore(d, antes);
  };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", poe); else poe();
})();
